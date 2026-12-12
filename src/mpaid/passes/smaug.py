"""Smaug AI Image Detector (Abacus.AI, 2026), run as published.

The image encoder of Google's EmbeddingGemma 2 (a vision tower, then a 24-layer text transformer
that reads its 121 image tokens), fully fine-tuned with a linear classifier on the mean embedding.
One logit per crop; the mean over the crops goes through a sigmoid, which is P(AI). Checklist rank
10, issue #16.

Upstream: Hugging Face ``abacusai/Smaug-AI-Image-Detector`` (Apache-2.0, revision c7c9595), two
safetensors files. There is no paper, and the training data is not disclosed: the registry flags
its numbers as possibly contaminated. The code below is my own; the model class is transformers'
``EmbeddingGemma2Model``, so no code is fetched.

Preprocessing is upstream's: an image whose short side is above 576 px is reduced to 576 (Lanczos),
one below 528 px is enlarged to 528 (bicubic), and 528 x 528 crops are taken at the start, centre
and end of the long side. They coincide on a square image of up to 528 px, which is scored once.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "smaug-ai-image-detector"
_REPO: Final = "abacusai/Smaug-AI-Image-Detector"
_REVISION: Final = "c7c95951e04a87b884a4ad479401b1128c3903bd"
ENCODER: Final = WeightFile.hugging_face(
    MODEL_ID,
    _REPO,
    _REVISION,
    "model.safetensors",
    sha256="c5ae3fac7470126f25d2dca2386d8728f7c828fae53e8ac9eb006937821ea006",
    size=877_599_816,
)
HEAD: Final = WeightFile(
    MODEL_ID,
    f"https://huggingface.co/{_REPO}/resolve/{_REVISION}/3_Dense/model.safetensors",
    "head.safetensors",
    sha256="b09918c3838ef3b9dbd7057b0a8d382eced8fa06363ed62a5f60abe65cc65809",
    size=1_690,
)
WEIGHTS: Final = (ENCODER, HEAD)

CROP: Final = 528
SIDE: Final = 576
PATCH: Final = 16
GRID: Final = CROP // PATCH
TOKENS: Final = (GRID // 3) ** 2
"""Image tokens per crop: the vision tower pools 3 x 3 patches into one."""
WIDTH: Final = 768
MIN_SIDE: Final = 32
BEGIN: Final = (2, 255_999)
"""The tokenizer's begin-of-sequence and begin-of-image tokens."""
IMAGE: Final = 258_880
END: Final = (258_882, 1)
"""End-of-image and end-of-sequence."""


def crops(rgb: NDArray[np.uint8]) -> list[NDArray[np.uint8]]:
    """Upstream's 528 px crops at the start, centre and end of the long side; one if they coincide."""
    from PIL import Image

    image = Image.fromarray(rgb)
    width, height = image.size
    short = min(width, height)
    if short > SIDE:
        scale = SIDE / short
        size = (round(width * scale), round(height * scale))
        image = image.resize(size, Image.Resampling.LANCZOS)
    elif short < CROP:
        scale = CROP / short
        size = (math.ceil(width * scale), math.ceil(height * scale))
        image = image.resize(size, Image.Resampling.BICUBIC)
    pixels = np.asarray(image)
    height, width = pixels.shape[:2]
    left, top = (width - CROP) // 2, (height - CROP) // 2
    if width >= height:
        corners = [(top, x) for x in (0, left, width - CROP)]
    else:
        corners = [(y, left) for y in (0, top, height - CROP)]
    if len(set(corners)) == 1:
        corners = corners[:1]
    return [pixels[y : y + CROP, x : x + CROP] for y, x in corners]


def patches(crop: NDArray[np.uint8]) -> NDArray[np.float32]:
    """A crop as the vision tower reads it: 1,089 rows of 16 x 16 x 3 values in [0, 1]."""
    grid = crop.reshape(GRID, PATCH, GRID, PATCH, 3).transpose(0, 2, 1, 3, 4)
    return grid.reshape(GRID * GRID, PATCH * PATCH * 3).astype(np.float32) / 255.0


def build_encoder(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """EmbeddingGemma 2 without its audio tower, in fp32 (upstream: unstable in fp16)."""
    import torch
    from transformers import EmbeddingGemma2Config, EmbeddingGemma2Model

    # Every other value of upstream's config.json is the library's default.
    config = EmbeddingGemma2Config(audio_config=None, vision_config={"model_type": "gemma4_vision"})
    model: torch.nn.Module = EmbeddingGemma2Model(config)
    model.load_state_dict({k: v.to(torch.float32) for k, v in state.items()}, strict=True)
    return model.eval()


def build_head(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """The linear classifier on the normalized mean embedding."""
    import torch

    head = torch.nn.Linear(WIDTH, 1)
    renamed = {k.removeprefix("linear."): v.to(torch.float32) for k, v in state.items()}
    head.load_state_dict(renamed, strict=True)
    return head.eval()


def logits(
    encoder: torch.nn.Module, head: torch.nn.Module, batch: NDArray[np.float32]
) -> torch.Tensor:
    """One logit per crop of ``batch``, ``(crops, 1,089, 768)``."""
    import torch

    device = next(head.parameters()).device
    n = batch.shape[0]
    rows, columns = np.divmod(np.arange(GRID * GRID), GRID)
    positions = torch.from_numpy(np.stack([columns, rows], axis=1)).to(device)  # pyright: ignore[reportUnknownMemberType]
    ids = torch.tensor([*BEGIN, *[IMAGE] * TOKENS, *END], device=device)
    pixels = torch.from_numpy(batch).to(device)  # pyright: ignore[reportUnknownMemberType]
    with torch.inference_mode():
        hidden: torch.Tensor = encoder(
            input_ids=ids.expand(n, -1),
            attention_mask=torch.ones((n, ids.numel()), dtype=torch.long, device=device),
            pixel_values=pixels,
            image_position_ids=positions.expand(n, -1, -1),
        ).last_hidden_state
        embedding = torch.nn.functional.normalize(hidden.mean(1), dim=1)
        return head(embedding)[:, 0]


class Smaug:
    """P(AI) from the Smaug detector (a fine-tuned EmbeddingGemma 2 image encoder)."""

    meta: Final = PassMeta(
        id="smaug",
        version="1",
        family=Family.VFM,
        license="Apache-2.0",
        min_memory_gb=4.0,
    )

    def __init__(self, *, device: str | None = None) -> None:
        self._device = device
        self._model: Any = None

    def _loaded(self) -> tuple[torch.nn.Module, torch.nn.Module]:
        if self._model is None:
            device = get_device(self._device)
            encoder = build_encoder(load_safetensors(ENCODER)).to(device)
            self._model = (encoder, build_head(load_safetensors(HEAD)).to(device))
        model: tuple[torch.nn.Module, torch.nn.Module] = self._model
        return model

    def crop_logits(self, image: LoadedImage) -> list[float]:
        """The logits of :func:`crops`, in order."""
        encoder, head = self._loaded()
        views = [patches(crop) for crop in crops(image.rgb)]
        batch = np.concatenate(views).reshape(len(views), GRID * GRID, -1)  # pyright: ignore[reportUnknownMemberType]
        out = logits(encoder, head, batch).cpu()
        return [float(out[i]) for i in range(out.numel())]

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        values = self.crop_logits(image)
        mean = sum(values) / len(values)
        score = 1.0 / (1.0 + math.exp(-min(max(mean, -60.0), 60.0)))
        evidence = {"logit": round(mean, 4), "crop_logits": [round(v, 4) for v in values]}
        return self.meta.result(score, evidence=evidence)
