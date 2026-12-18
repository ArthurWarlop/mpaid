"""Veritas++: Qwen3-VL-8B trained to detect AI-generated images, read without its reasoning.

Veritas++ (Tan et al., arXiv 2607.27113) is Qwen3-VL-8B-Instruct trained for AI-image detection
with perception rewards and on-policy distillation. Upstream it reasons first, then gives its
verdict as ``<answer>real</answer>`` or ``<answer>fake</answer>``, which takes 20 to 90 s per image.
This pass prefills the assistant turn with ``<answer>`` and reads the next token instead: P(AI) is
the probability of "fake" against "real" (``fake``, ``Fake``, `` fake`` against ``real``, ``Real``,
`` real``) from that token's logits, so nothing is generated. What skipping the reasoning costs was
measured on calib before val (``EXPERIMENTS.md``, 2026-12-18).

Weights: ``EricTan7/VeritasPP`` (Apache-2.0, bf16, 17.5 GB) at a pinned revision. On first use they
are converted to 8-bit MLX (mlx-vlm's ``convert``, affine, groups of 64) into
``<data root>/derived/veritaspp-mlx-8bit``; the converted files are checked against their pinned
SHA-256, so a different conversion is an error, never a silent change. The model runs with
float32 activations through ``mlx-vlm``, the optional ``mllm`` extra (Apple silicon only;
elsewhere the pass abstains), with the prompt built and the image preprocessed by transformers'
``Qwen3VLProcessor``, the size cap and the minimum side of the ``qwen3_vl`` pass. Checklist rank
18 (variant of #21), issue #141.
"""

from __future__ import annotations

import importlib
import json
import shutil
import tempfile
from collections.abc import Mapping
from pathlib import Path
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid import paths
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.passes.qwen3_vl import (
    MAX_PIXELS,
    MIN_PIXELS,
    MIN_SIDE,
    Scorer,
    logsumexp,
    mlx_available,
    mlx_scorer,
)
from mpaid.weights import WeightFile, WeightsError, sha256_of, verified_path

MODEL_ID: Final = "veritaspp-qwen3-vl-8b"
REPO: Final = "EricTan7/VeritasPP"
REVISION: Final = "22ba6c6b9f623755c1a68a9816b83a0540039829"
_FILES: Final = (
    (
        "chat_template.jinja",
        "3636d0f0bd6bef02654cdffdc447b79cb2cef8ab02cc75267345946291a489e4",
        5292,
    ),
    ("config.json", "e8477179c609ee668474f1c96ca4dfe9e39767de2f52e653ca41f561c1edf825", 1606),
    (
        "generation_config.json",
        "6dc1a77ae6a62183c362e9cca4712de11a5278ef730f2be47da55662732a67ce",
        241,
    ),
    (
        "model-00001-of-00004.safetensors",
        "feb87c14d9273e8bdb3fd11d71a894a99981855b09b07b4e5fa551e5b9d3140f",
        4_905_357_176,
    ),
    (
        "model-00002-of-00004.safetensors",
        "da60fa35305645f1fa54a51583242a944fb90fdda93acfd0dbb3c3797b807ba2",
        4_915_962_456,
    ),
    (
        "model-00003-of-00004.safetensors",
        "bb53328a8f5b818d461f410ff0b216fc4cbec848ad32ed8390219d296acf96fa",
        4_974_674_312,
    ),
    (
        "model-00004-of-00004.safetensors",
        "147105c147c61eca86b68fe77ed0a0ff9c20db1b63ffa2e7f630249efd8fb2d2",
        2_738_345_504,
    ),
    (
        "model.safetensors.index.json",
        "dd08ff0fbf2bed6ef1827ef909e3e9057d6d75c4be0fac1273abb880d456b9ab",
        67_795,
    ),
    (
        "preprocessor_config.json",
        "27225450ac9c6529872ee1924fcb0962ff5634834f817040f444118116f4e516",
        390,
    ),
    (
        "processor_config.json",
        "14932921ca485d458a04dafd8069fbb0a4505622a48208d19ed247115801385b",
        1300,
    ),
    (
        "tokenizer.json",
        "be75606093db2094d7cd20f3c2f385c212750648bd6ea4fb2bf507a6a4c55506",
        11_422_650,
    ),
    (
        "tokenizer_config.json",
        "fd42a0b35a8d13cd473e88e310b50cbf1bccaa9eb60ed0fd873af5f8f0c59307",
        705,
    ),
)
WEIGHTS: Final = tuple(
    WeightFile.hugging_face(MODEL_ID, REPO, REVISION, name, sha256=sha, size=size)
    for name, sha, size in _FILES
)

CONVERTED: Final[Mapping[str, str]] = {
    "chat_template.jinja": "3636d0f0bd6bef02654cdffdc447b79cb2cef8ab02cc75267345946291a489e4",
    "config.json": "f430c43ae09b92fcfafae079877964bb038287898f2de66fd28670ee3cfe161c",
    "generation_config.json": "6dc1a77ae6a62183c362e9cca4712de11a5278ef730f2be47da55662732a67ce",
    "model-00001-of-00002.safetensors": "07084e117f41f35344c77fdc09026a004cca1c9f22e742ed1e77f37ec35c364a",
    "model-00002-of-00002.safetensors": "45d9209b5d759483019e01a073de4650372dc9a486871744ee4e3833719d2442",
    "model.safetensors.index.json": "f0c7d58aedf357517d51965dd1456d77b7abb30c100409a24a9d891aa463e94a",
    "preprocessor_config.json": "27225450ac9c6529872ee1924fcb0962ff5634834f817040f444118116f4e516",
    "processor_config.json": "361048fbb4d3ef01e74b60884904599bcc5224fc57f867fcb2f7141d48bf76c3",
    "tokenizer.json": "be75606093db2094d7cd20f3c2f385c212750648bd6ea4fb2bf507a6a4c55506",
    "tokenizer_config.json": "7ce86d685d3fb775073b9b1c0f576dd89b7943194c771dd2573cc10e5cae4a48",
}
"""SHA-256 of every converted file, by name: the conversion is deterministic and checked."""

SYSTEM_PROMPT: Final = (
    "You are an expert visual analyst.\n"
    "Please think about the question as if you were a human pondering deeply. It\u2019s encouraged"
    " to include self-reflection or verification in the reasoning process. Then, give a final"
    " verdict within <answer> </answer> tags."
)
"""Upstream's system prompt, verbatim (``self_scripts/infer/infer_vllm_single.py``)."""
QUESTION: Final = "Is this image real or fake?"
PREFILL: Final = "<answer>"
"""The start of the assistant turn: the next token is the verdict."""
FAKE: Final = {30570: "fake", 52317: "Fake", 12418: " fake"}
"""Token ids of the verdict token that mean AI (checked against the tokenizer on load)."""
REAL: Final = {7951: "real", 12768: "Real", 1931: " real"}


def converted_dir() -> Path:
    """Where the 8-bit MLX conversion lives: ``<data root>/derived/veritaspp-mlx-8bit``."""
    return paths.data_root() / "derived" / "veritaspp-mlx-8bit"


def messages() -> list[dict[str, object]]:
    """Upstream's chat: the system prompt, then one user turn with the image and the question."""
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": [{"type": "image"}, {"type": "text", "text": QUESTION}]},
    ]


def verdict_probability(logprobs: NDArray[np.floating[Any]]) -> tuple[float, float]:
    """P("fake") among the verdict tokens, and the probability mass of those tokens."""
    values = logprobs.astype(np.float64)
    fake = logsumexp(values[list(FAKE)])
    real = logsumexp(values[list(REAL)])
    probability = 1.0 / (1.0 + float(np.exp(real - fake)))
    return probability, float(np.exp(fake) + np.exp(real))


def legacy_config(config: dict[str, Any]) -> dict[str, Any]:
    """The config in the layout mlx-vlm reads, with the same values.

    The upstream config was written by transformers 5, which nests the text model's ``rope_theta``
    and multimodal RoPE settings under ``rope_parameters``; mlx-vlm reads them as ``rope_theta`` and
    ``rope_scaling``, as in the zero-shot Qwen3-VL's config.
    """
    out = json.loads(json.dumps(config))
    text = out["text_config"]
    rope = text.pop("rope_parameters", None)
    if rope is not None:
        text["rope_theta"] = rope.pop("rope_theta")
        text["rope_scaling"] = rope
    return out


def staged(staging: Path) -> Path:
    """The verified upstream files, linked, with the config in mlx-vlm's layout."""
    for weight in WEIGHTS:
        if weight.filename == "config.json":
            config = json.loads(weight.path.read_text(encoding="utf-8"))
            (staging / "config.json").write_text(json.dumps(legacy_config(config), indent=2))
        else:
            (staging / weight.filename).symlink_to(weight.path)
    return staging


def convert(directory: Path | None = None) -> Path:
    """The verified 8-bit conversion, made from the verified bf16 weights if missing."""
    out = directory or converted_dir()
    if not (out / "config.json").is_file():
        for weight in WEIGHTS:
            verified_path(weight)
        mlx_vlm: Any = importlib.import_module("mlx_vlm")
        partial = out.with_name(out.name + ".partial")
        shutil.rmtree(partial, ignore_errors=True)
        with tempfile.TemporaryDirectory() as staging:
            source = staged(Path(staging))
            mlx_vlm.convert(str(source), str(partial), quantize=True, q_bits=8, q_group_size=64)
        partial.rename(out)
    for name, expected in CONVERTED.items():
        path = out / name
        if not path.is_file() or sha256_of(path) != expected:
            raise WeightsError(
                f"{MODEL_ID}: {path} does not match the pinned 8-bit conversion; delete {out} and"
                " convert again with the mlx-vlm version of uv.lock"
            )
    return out


def processor_dir() -> Path:
    """The upstream folder, for the processor, after checking its files other than the weights.

    mlx-vlm rewrites the processor config of its conversion with an image processor name that
    transformers does not know; the upstream files are the original ones.
    """
    for weight in WEIGHTS:
        if not weight.filename.endswith(".safetensors"):
            verified_path(weight)
    return WEIGHTS[0].path.parent


def load_processor(directory: str) -> Any:
    """transformers' processor for the model directory, with the token ids checked."""
    transformers: Any = importlib.import_module("transformers")
    processor: Any = transformers.Qwen3VLProcessor.from_pretrained(directory)
    for token, text in {**FAKE, **REAL}.items():
        if processor.tokenizer.decode([token]) != text:
            raise ValueError(f"{MODEL_ID}: token {token} is not {text!r} in this tokenizer")
    return processor


class VeritasPP:
    """P(AI) from Veritas++'s verdict token, read after a prefilled ``<answer>``."""

    meta: Final = PassMeta(
        id="veritaspp",
        version="1",
        family=Family.MLLM,
        license="Apache-2.0 (weights, converted to 8-bit MLX locally); MIT (mlx-vlm)",
        min_memory_gb=11.0,
    )

    def __init__(self, *, processor: Any = None, scorer: Scorer | None = None) -> None:
        self._processor = processor
        self._scorer = scorer
        self._prompt: str | None = None

    def _loaded(self) -> tuple[Any, Scorer]:
        if self._processor is None or self._scorer is None:
            directory = convert()
            if self._processor is None:
                self._processor = load_processor(str(processor_dir()))
            if self._scorer is None:
                mlx_vlm: Any = importlib.import_module("mlx_vlm.utils")
                mx: Any = importlib.import_module("mlx.core")
                model = mlx_vlm.load_model(directory)
                model.set_dtype(mx.float32)  # float32 activations, as the qwen3_vl pass
                self._scorer = mlx_scorer(model)
        return self._processor, self._scorer

    def prompt(self, processor: Any) -> str:
        """The chat as text, ending with the prefilled ``<answer>``."""
        if self._prompt is None:
            chat = processor.apply_chat_template(
                messages(), add_generation_prompt=True, tokenize=False
            )
            self._prompt = str(chat) + PREFILL
        return self._prompt

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        if self._scorer is None and not mlx_available():
            return self.meta.abstain("MLX is not available (the mllm extra, Apple silicon only)")
        processor, scorer = self._loaded()
        inputs = processor(
            text=[self.prompt(processor)],
            images=[Image.fromarray(image.rgb)],
            return_tensors="np",
            images_kwargs={"size": {"shortest_edge": MIN_PIXELS, "longest_edge": MAX_PIXELS}},
        )
        probability, mass = verdict_probability(scorer(inputs))
        return self.meta.result(
            probability,
            evidence={
                "verdict": "fake" if probability >= 0.5 else "real",
                "verdict_mass": round(mass, 4),
                "tokens": int(inputs["input_ids"].shape[1]),
            },
        )
