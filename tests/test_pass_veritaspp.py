"""The Veritas++ pass without the model: verdict rule, prompt, conversion check and contract."""

from __future__ import annotations

import io
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray
from PIL import Image

from mpaid import paths
from mpaid.image import LoadedImage, load_image
from mpaid.passes import qwen3_vl, registry, veritaspp
from mpaid.passes.base import Family, Pass
from mpaid.weights import WeightsError

VOCAB = 151_936


def _image(width: int, height: int) -> LoadedImage:
    rgb = np.random.default_rng(0).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _logprobs(fake: float, real: float, other: float = -30.0) -> NDArray[np.float32]:
    values = np.full(VOCAB, other, dtype=np.float64)
    values[list(veritaspp.FAKE)] = fake
    values[list(veritaspp.REAL)] = real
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
        system, user = messages
        return (
            f"<|im_start|>system\n{system['content']}<|im_end|>\n<|im_start|>user\n"
            f"<|image_pad|>{user['content'][1]['text']}<|im_end|>\n<|im_start|>assistant\n"
        )

    def __call__(self, **kwargs: Any) -> dict[str, NDArray[Any]]:
        self.calls.append(kwargs)
        return {"input_ids": np.zeros((1, 120), dtype=np.int64)}


def test_verdict_probability_compares_fake_with_real() -> None:
    probability, mass = veritaspp.verdict_probability(_logprobs(fake=1.0, real=-1.0))
    assert probability == pytest.approx(1 / (1 + np.exp(-2.0)), abs=1e-5)
    assert mass == pytest.approx(1.0, abs=1e-4)
    _, low_mass = veritaspp.verdict_probability(_logprobs(fake=-30.0, real=-30.0, other=0.0))
    assert low_mass < 1e-6


def test_verdict_tokens_are_distinct_and_mean_fake_or_real() -> None:
    assert not set(veritaspp.FAKE) & set(veritaspp.REAL)
    assert {t.strip().lower() for t in veritaspp.FAKE.values()} == {"fake"}
    assert {t.strip().lower() for t in veritaspp.REAL.values()} == {"real"}


def test_the_chat_is_upstreams_with_the_image_before_the_question() -> None:
    system, user = veritaspp.messages()
    assert system == {"role": "system", "content": veritaspp.SYSTEM_PROMPT}
    content: Any = user["content"]
    assert [part["type"] for part in content] == ["image", "text"]
    assert content[1]["text"] == "Is this image real or fake?"
    assert veritaspp.SYSTEM_PROMPT.endswith("give a final verdict within <answer> </answer> tags.")


def test_pass_contract_registration_and_prefill() -> None:
    assert "veritaspp" in registry.PASSES
    assert "veritaspp" in registry.DEFAULT
    assert registry.weights_of("veritaspp") == veritaspp.WEIGHTS
    assert {w.model_id for w in veritaspp.WEIGHTS} == {veritaspp.MODEL_ID}
    assert veritaspp.VeritasPP.meta.family is Family.MLLM

    seen: list[Mapping[str, NDArray[Any]]] = []

    def scorer(inputs: Mapping[str, NDArray[Any]]) -> NDArray[np.float32]:
        seen.append(inputs)
        return _logprobs(fake=2.0, real=0.0)

    processor = _Processor()
    detector = veritaspp.VeritasPP(processor=processor, scorer=scorer)
    assert isinstance(detector, Pass)
    result = detector.run(_image(120, 90))
    assert result.pass_id == "veritaspp"
    assert result.score == pytest.approx(1 / (1 + np.exp(-2.0)), abs=1e-5)
    assert result.evidence == {"verdict": "fake", "verdict_mass": 1.0, "tokens": 120}
    text = processor.calls[0]["text"][0]
    assert text.endswith("<|im_start|>assistant\n<answer>")
    assert veritaspp.SYSTEM_PROMPT in text
    assert processor.calls[0]["images_kwargs"]["size"]["longest_edge"] == qwen3_vl.MAX_PIXELS
    assert len(seen) == 1

    small = detector.run(_image(20, 200))
    assert small.score is None
    assert small.abstain_reason is not None


def test_pass_abstains_without_mlx(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(veritaspp, "mlx_available", lambda: False)
    result = veritaspp.VeritasPP().run(_image(64, 64))
    assert result.score is None
    assert result.abstain_reason is not None
    assert "MLX" in result.abstain_reason


def test_a_conversion_that_differs_from_the_pinned_one_is_refused(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path))
    out = veritaspp.converted_dir()
    assert out == tmp_path / "derived" / "veritaspp-mlx-8bit"
    out.mkdir(parents=True)
    (out / "config.json").write_text("{}")
    for name in veritaspp.CONVERTED:
        (out / name).write_bytes(b"not the pinned conversion")
    with pytest.raises(WeightsError, match="pinned 8-bit conversion"):
        veritaspp.convert()


def test_the_config_is_rewritten_to_mlx_vlms_layout_with_the_same_values() -> None:
    rope = {"mrope_interleaved": True, "mrope_section": [24, 20, 20], "rope_type": "default"}
    upstream = {
        "text_config": {"hidden_size": 4096, "rope_parameters": {**rope, "rope_theta": 5e6}}
    }
    legacy = veritaspp.legacy_config(upstream)
    assert legacy["text_config"] == {"hidden_size": 4096, "rope_theta": 5e6, "rope_scaling": rope}
    assert "rope_parameters" in upstream["text_config"]
    assert veritaspp.legacy_config(legacy) == legacy
    assert {"config.json", "model-00001-of-00002.safetensors"} <= set(veritaspp.CONVERTED)
