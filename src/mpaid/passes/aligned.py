"""Aligned Datasets with Stay-Positive (Rajan et al., ICLR 2025 and ICML 2025), run as published.

A ResNet-50 without downsampling in its stem (Corvi et al.'s "res50nodown") trained on real COCO
and LSUN images against the same images passed through the Stable Diffusion autoencoder, so that
the two classes differ only by the decoder's traces. The "+" checkpoint keeps that backbone and
retrains the last layer with its weights clamped at zero or above, so that only features of fakes
can raise the score (Stay-Positive). The network sees the whole image at its native resolution and
returns one logit; the sigmoid is P(AI).

Upstream: github.com/AniSundar18/AlignedForensics (commit e4cc011, Apache-2.0 for the code). The
network here is torchvision's ResNet-50 with the stem's two strides set to 1, which has upstream's
layer names; upstream's last layer (a ``ChannelLinear`` after global average pooling) is a plain
linear layer on the pooled features. Weights: "Rajan/Ours +" on Google Drive, linked from the
README, with no license stated (a pickle). Checklist rank 15, issue #19.

Preprocessing is upstream's evaluation (``patch_size: null``): no resizing or cropping, ImageNet
normalization. A stride-1 stem makes the activations 16 times larger than a standard ResNet-50's,
so a large image is bounded: it is first centre-cropped to at most ``MAX_SIDE`` px on each side,
then cut into the fewest tiles of at most ``TILE`` px a side, of near-equal sizes (at most four).
Because the last layer is linear after a global average, the mean of the tiles' logits weighted by
their areas is the whole crop's logit except near the tiles' borders. An image of at most ``TILE`` px
a side is one tile, exactly as upstream runs it.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "aligned-stay-positive"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://drive.usercontent.google.com/download?id=14k9qakoIh36Z6U-fVHHjhvs667aywzfz"
        "&export=download&confirm=t",
        "rajan-ours-plus.pth",
        sha256="ecd4dee1bd532ca1b5d7e57f6551ec1125e53f4c9fac4c732e27564cc3dfeca5",
        size=94_378_941,
    ),
)
TILE: Final = 512
"""Largest tile side the network sees at once: about 2 GB on MPS (768 px: 4.3 GB)."""
MAX_SIDE: Final = 1024
"""Larger images are centre-cropped to this side first."""
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def centre_crop(rgb: NDArray[np.uint8], side: int = MAX_SIDE) -> NDArray[np.uint8]:
    """The image cut to at most ``side`` px on each side, around its centre."""
    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    top, left = max(0, (height - side) // 2), max(0, (width - side) // 2)
    return rgb[top : top + min(height, side), left : left + min(width, side)]


def _bounds(length: int, tile: int) -> list[tuple[int, int]]:
    parts = math.ceil(length / tile)
    edges = [round(i * length / parts) for i in range(parts + 1)]
    return list(itertools.pairwise(edges))


def tiles(rgb: NDArray[np.uint8], tile: int = TILE) -> list[NDArray[np.uint8]]:
    """The fewest tiles of at most ``tile`` px a side that cover the image, row by row."""
    rows = _bounds(int(rgb.shape[0]), tile)
    columns = _bounds(int(rgb.shape[1]), tile)
    return [rgb[top:bottom, left:right] for top, bottom in rows for left, right in columns]


def normalize(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """One image as a normalized ``(1, 3, height, width)`` array."""
    pixels = (rgb.astype(np.float32) / 255.0 - MEAN) / STD
    return pixels.transpose(2, 0, 1)[None].copy()


def build_model(checkpoint: Mapping[str, object]) -> torch.nn.Module:
    """ResNet-50 with a stride-1 stem and one logit, loaded from upstream's checkpoint."""
    from torchvision.models import resnet50  # pyright: ignore[reportMissingTypeStubs]

    state = cast("Mapping[str, Any]", checkpoint["model"])
    model: torch.nn.Module = resnet50(weights=None, num_classes=1)
    model.conv1.stride = (1, 1)
    model.maxpool.stride = 1
    model.load_state_dict(dict(state), strict=True)
    return model.eval()


class Aligned:
    """P(AI) from the Stay-Positive ResNet-50 at native resolution."""

    meta: Final = PassMeta(
        id="aligned",
        version="1",
        family=Family.ARTIFACT,
        license="Apache-2.0 (code); unlicensed (weights)",
        min_memory_gb=4.0,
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

    def logits(self, image: LoadedImage) -> list[tuple[float, int]]:
        """One ``(logit, area)`` pair per tile of the centre crop."""
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        out: list[tuple[float, int]] = []
        with torch.inference_mode():
            for part in tiles(centre_crop(image.rgb)):
                batch = torch.from_numpy(normalize(part))  # pyright: ignore[reportUnknownMemberType]
                value: torch.Tensor = model(batch.to(device))[0, 0].float().cpu()
                out.append((float(value), int(part.shape[0]) * int(part.shape[1])))
        if device.type == "mps":
            # Every image has its own tile shapes, and MPS keeps memory for each shape it has
            # seen: without this, the process grew past 47 GB over 30,000 images.
            torch.mps.empty_cache()
        return out

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        parts = self.logits(image)
        area = sum(size for _, size in parts)
        logit = sum(value * size for value, size in parts) / area
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        cropped = max(image.width, image.height) > MAX_SIDE
        return self.meta.result(
            score,
            evidence={"logit": round(logit, 4), "tiles": len(parts), "cropped": cropped},
        )
