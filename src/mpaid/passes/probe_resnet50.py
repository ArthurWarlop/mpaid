"""PROBE's ResNet-50 (Cao et al., ICML 2026), run as published.

A ResNet-50 trained on GenImage's Stable Diffusion v1.4 images, then refined on samples that the
authors steer the generator to make hard for the detector. One logit per tile; the image's logit is
the mean over its tiles, and the sigmoid is P(AI). Upstream:
github.com/Amamiya-C/PROBE-AIGI-Detection (commit b145f71, **no license**, so nothing is copied:
this is my own code for the published procedure, on torchvision's architecture); weights: ModelScope
``shuinishaojiu/PROBE-AIGI-Detection`` (no license stated, a pickle). Checklist rank 13, issue #24.

Preprocessing is upstream's evaluation: no resizing; the image is cut from its top left corner into
224 px tiles without overlap, leaving out what does not fill a tile. An image with a side below 224
px is first centred on a black 224 px square. ImageNet normalization.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final, cast

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "probe-resnet50"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://modelscope.cn/api/v1/models/shuinishaojiu/PROBE-AIGI-Detection/repo"
        "?Revision=6e524e23a4dccc39e63f5df1c7b311783c5dd16d"
        "&FilePath=ResNet50_best_model_step_19343.pth",
        "ResNet50_best_model_step_19343.pth",
        sha256="71ef257eb288ae17c6ad3348085f2ca1ce1a2cfa4273d69ef47b5d3420f0507c",
        size=94_362_899,
    ),
)
TILE: Final = 224
BATCH: Final = 64
"""Tiles per forward pass."""
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def tiles(rgb: NDArray[np.uint8]) -> NDArray[np.uint8]:
    """The image's tiles as ``(n, 224, 224, 3)``, row by row."""
    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    if height < TILE or width < TILE:
        square = Image.new("RGB", (TILE, TILE))
        square.paste(Image.fromarray(rgb), ((TILE - width) // 2, (TILE - height) // 2))
        return np.asarray(square, dtype=np.uint8)[None]
    rows, columns = height // TILE, width // TILE
    grid = rgb[: rows * TILE, : columns * TILE].reshape(rows, TILE, columns, TILE, 3)
    return grid.transpose(0, 2, 1, 3, 4).reshape(-1, TILE, TILE, 3)


def normalize(batch: NDArray[np.uint8]) -> NDArray[np.float32]:
    """Tiles as a normalized ``(n, 3, 224, 224)`` array."""
    pixels = (batch.astype(np.float32) / 255.0 - MEAN) / STD
    return pixels.transpose(0, 3, 1, 2).copy()


def build_model(checkpoint: Mapping[str, object]) -> torch.nn.Module:
    """torchvision's ResNet-50 with one logit, loaded from upstream's checkpoint."""
    from torchvision.models import resnet50  # pyright: ignore[reportMissingTypeStubs]

    state = cast("Mapping[str, Any]", checkpoint["model_state_dict"])
    model: torch.nn.Module = resnet50(weights=None, num_classes=1)
    model.load_state_dict(dict(state), strict=True)
    return model.eval()


class ProbeResNet50:
    """P(AI) from PROBE's ResNet-50, averaged over the image's tiles."""

    meta: Final = PassMeta(
        id="probe_resnet50",
        version="1",
        family=Family.ARTIFACT,
        license="unlicensed (code and weights)",
        min_memory_gb=1.0,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._model: torch.nn.Module | None = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            self._model = build_model(load_pickle(self._weights)).to(device)
        return self._model

    def logits(self, image: LoadedImage) -> list[float]:
        """One logit per tile."""
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        cut = tiles(image.rgb)
        out: list[float] = []
        with torch.inference_mode():
            for start in range(0, len(cut), BATCH):
                batch = torch.from_numpy(normalize(cut[start : start + BATCH]))  # pyright: ignore[reportUnknownMemberType]
                values: torch.Tensor = model(batch.to(device))[:, 0].float().cpu()
                out += [float(value) for value in values.unbind()]
        return out

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logits = self.logits(image)
        logit = sum(logits) / len(logits)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        return self.meta.result(score, evidence={"logit": round(logit, 4), "tiles": len(logits)})
