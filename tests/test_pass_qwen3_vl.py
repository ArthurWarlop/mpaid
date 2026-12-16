"""The Qwen3-VL pass without the model: answer rule, prompt, size cap and contract."""

from __future__ import annotations

import io
from collections.abc import Mapping
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import qwen3_vl, registry
from mpaid.passes.base import Family, Pass

VOCAB = 151_936


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _logprobs(yes: float, no: float, other: float = -30.0) -> NDArray[np.float32]:
    values = np.full(VOCAB, other, dtype=np.float64)
    values[list(qwen3_vl.YES)] = yes
    values[list(qwen3_vl.NO)] = no
    values -= np.logaddexp.reduce(values)
    return values.astype(np.float32)


class _Processor:
    """Stands in for transformers' Qwen3VLProcessor: records what the pass sends."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def apply_chat_template(
        self, messages: list[dict[str, Any]], *, add_generation_prompt: bool, tokenize: bool
    ) -> str:
        assert add_generation_prompt
        assert not tokenize
        text = messages[0]["content"][1]["text"]
        return f"<|im_start|>user\n<|image_pad|>{text}<|im_end|>\n<|im_start|>assistant\n"

    def __call__(self, **kwargs: Any) -> dict[str, NDArray[Any]]:
        self.calls.append(kwargs)
        return {"input_ids": np.zeros((1, 86), dtype=np.int64)}


def test_answer_probability_compares_yes_with_no() -> None:
    probability, mass = qwen3_vl.answer_probability(_logprobs(yes=2.0, no=0.0))
    assert probability == pytest.approx(1 / (1 + np.exp(-2.0)), abs=1e-5)
    assert mass == pytest.approx(1.0, abs=1e-4)
    even, _ = qwen3_vl.answer_probability(_logprobs(yes=0.0, no=0.0))
    assert even == pytest.approx(0.5, abs=1e-6)
    _, low_mass = qwen3_vl.answer_probability(_logprobs(yes=-30.0, no=-30.0, other=0.0))
    assert low_mass < 1e-6


def test_answer_tokens_are_distinct() -> None:
    assert not set(qwen3_vl.YES) & set(qwen3_vl.NO)
    assert {text.lower() for text in qwen3_vl.YES.values()} == {"yes"}
    assert {text.lower() for text in qwen3_vl.NO.values()} == {"no"}


def test_messages_put_the_image_before_the_question() -> None:
    content: Any = qwen3_vl.messages()[0]["content"]
    assert [part["type"] for part in content] == ["image", "text"]
    assert content[1]["text"] == qwen3_vl.PROMPT


def test_size_cap_bounds_the_visual_tokens() -> None:
    transformers = pytest.importorskip("transformers")
    processor = transformers.Qwen2VLImageProcessor(
        patch_size=16,
        temporal_patch_size=2,
        merge_size=2,
        image_mean=[0.5, 0.5, 0.5],
        image_std=[0.5, 0.5, 0.5],
    )
    size = {"shortest_edge": qwen3_vl.MIN_PIXELS, "longest_edge": qwen3_vl.MAX_PIXELS}
    for width, height in [(3000, 2000), (1024, 1024), (128, 96), (256, 256)]:
        image = Image.fromarray(np.zeros((height, width, 3), dtype=np.uint8))
        grid = processor(images=[image], size=size, return_tensors="np")["image_grid_thw"][0]
        area = int(grid[1]) * int(grid[2]) * 16 * 16
        assert qwen3_vl.MIN_PIXELS <= area <= qwen3_vl.MAX_PIXELS
        assert area // (32 * 32) <= 1024


def test_pass_contract_and_registration() -> None:
    assert "qwen3_vl" in registry.PASSES
    assert "qwen3_vl" in registry.DEFAULT
    assert registry.weights_of("qwen3_vl") == qwen3_vl.WEIGHTS
    assert {w.model_id for w in qwen3_vl.WEIGHTS} == {qwen3_vl.MODEL_ID}
    assert qwen3_vl.Qwen3VL.meta.family is Family.MLLM

    seen: list[Mapping[str, NDArray[Any]]] = []

    def scorer(inputs: Mapping[str, NDArray[Any]]) -> NDArray[np.float32]:
        seen.append(inputs)
        return _logprobs(yes=1.0, no=-1.0)

    processor = _Processor()
    detector = qwen3_vl.Qwen3VL(processor=processor, scorer=scorer)
    assert isinstance(detector, Pass)
    result = detector.run(_image(120, 90))
    assert result.pass_id == "qwen3_vl"
    assert result.score == pytest.approx(1 / (1 + np.exp(-2.0)), abs=1e-5)
    assert result.evidence == {"answer": "yes", "answer_mass": 1.0, "tokens": 86}
    call = processor.calls[0]
    assert qwen3_vl.PROMPT in call["text"][0]
    assert call["text"][0].endswith("<|im_start|>assistant\n")
    assert call["images"][0].size == (120, 90)
    assert call["images_kwargs"]["size"]["longest_edge"] == qwen3_vl.MAX_PIXELS
    assert len(seen) == 1

    small = detector.run(_image(20, 200))
    assert small.score is None
    assert small.abstain_reason is not None


def test_pass_abstains_without_mlx(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(qwen3_vl, "mlx_available", lambda: False)
    result = qwen3_vl.Qwen3VL().run(_image(64, 64))
    assert result.score is None
    assert result.abstain_reason is not None
    assert "MLX" in result.abstain_reason
