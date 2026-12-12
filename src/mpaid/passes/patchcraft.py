"""PatchCraft (Zhong et al., 2023; first titled "Rich and Poor Texture Contrast"), run as published.

A small CNN (about 0.1M parameters) that reads the contrast between an image's richest and
poorest textures. It is trained on ProGAN fakes and LSUN reals (the CNNSpot training set).
Upstream: the ``PatchCraft/`` folder of the ModelScope dataset
``aemilia/AIGCDetectionBenchmark`` (companion of github.com/Ekko-zn/AIGCDetectBenchmark). No
license is stated for that code or its weights, so nothing of theirs is copied here: the
checkpoint (``RPTC.pth``, a pickle) is fetched at install time from ModelScope, pinned by its
SHA-256, and read with ``weights_only=True``; the code below is my own reimplementation of
upstream's test path (``data/process.py:processing_RPTC`` and ``networks/RPTC.py``). Checklist
rank 25, issue #87.

Inference, at the image's own resolution with no resize:

- pixels are scaled to [0, 1], with no normalization;
- 192 random 32 x 32 crops are drawn (torchvision's ``RandomCrop`` draws, from a generator
  seeded with :data:`SEED` for every image, so a score is reproducible; upstream seeds once per
  run). Each crop's texture is the sum of absolute differences between neighbouring pixels,
  horizontally, vertically and along both diagonals, over the three channels;
- the 64 crops with the least texture, in ascending order, fill an 8 x 8 mosaic of 256 x 256
  pixels row by row ("poor"); the 64 with the most, in descending order, fill another ("rich");
- each colour channel of each mosaic goes through 30 fixed SRM high-pass filters (stored in the
  checkpoint), the 90 maps through a convolution, and the CNN reads the difference poor - rich;
  its one logit's sigmoid is P(AI).

Upstream resizes an image whose short side is below 32 px to 32 x 32; this pass abstains
instead.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Final

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "patchcraft-rptc-progan"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://modelscope.cn/api/v1/datasets/aemilia/AIGCDetectionBenchmark/repo"
        "?Revision=master&FilePath=PatchCraft/weights/RPTC.pth",
        "RPTC.pth",
        sha256="c1c9612cc47215d7c4cbdc5ddff52a4312519d697fd0830ce478f63f58e733fd",
        size=512_674,
    ),
)
LOAD: Final = 256
"""The side of each mosaic."""
BLOCKS: Final = 8
"""Crops per side of a mosaic."""
PATCH: Final = LOAD // BLOCKS
CROPS: Final = 3 * BLOCKS * BLOCKS
"""Crops drawn per image: three mosaics' worth, of which the two extremes are kept."""
SEED: Final = 42
"""Upstream's seed (``util.set_random_seed``), here set again for every image."""
MIN_SIDE: Final = PATCH
FILTERS: Final = 30


def texture(crop: torch.Tensor) -> float:
    """The sum of absolute differences between neighbouring pixels of a ``(3, h, w)`` crop."""
    import torch

    total = 0.0
    for a, b in (
        (crop[:, :-1, :], crop[:, 1:, :]),
        (crop[:, :, :-1], crop[:, :, 1:]),
        (crop[:, :-1, :-1], crop[:, 1:, 1:]),
        (crop[:, :-1, 1:], crop[:, 1:, :-1]),
    ):
        total += float(torch.sum(torch.abs(a - b)).item())
    return total


def mosaics(rgb: NDArray[np.uint8], seed: int = SEED) -> torch.Tensor:
    """The ``(2, 3, 256, 256)`` poor- and rich-texture mosaics of an image of at least 32 px."""
    import torch

    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    if min(height, width) < PATCH:
        raise ValueError(f"{MODEL_ID}: image smaller than one {PATCH} px crop")
    pixels = torch.from_numpy(np.ascontiguousarray(rgb.transpose(2, 0, 1))).float() / 255.0  # pyright: ignore[reportUnknownMemberType]
    generator = torch.Generator().manual_seed(seed)
    crops: list[tuple[torch.Tensor, float]] = []
    for _ in range(CROPS):
        if height == PATCH and width == PATCH:  # RandomCrop draws nothing then
            top, left = 0, 0
        else:
            top = int(torch.randint(0, height - PATCH + 1, (1,), generator=generator).item())
            left = int(torch.randint(0, width - PATCH + 1, (1,), generator=generator).item())
        crop = pixels[:, top : top + PATCH, left : left + PATCH]
        crops.append((crop, texture(crop)))
    crops.sort(key=lambda item: item[1])  # stable, as upstream's sorted()
    out = torch.zeros(2, 3, LOAD, LOAD)
    for k in range(BLOCKS * BLOCKS):
        row, col = divmod(k, BLOCKS)
        cell = (
            slice(None),
            slice(row * PATCH, (row + 1) * PATCH),
            slice(col * PATCH, (col + 1) * PATCH),
        )
        out[0][cell] = crops[k][0]
        out[1][cell] = crops[-1 - k][0]
    return out


def state_dict(checkpoint: Mapping[str, object]) -> dict[str, torch.Tensor]:
    """The checkpoint's ``netC`` state dict, without ``DataParallel``'s ``module.`` prefix."""
    import torch

    net = checkpoint.get("netC")
    if not isinstance(net, Mapping):
        raise ValueError(f"{MODEL_ID}: the checkpoint has no 'netC' state dict")
    state: dict[str, torch.Tensor] = {}
    for key, value in net.items():  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(value, torch.Tensor):
            raise ValueError(f"{MODEL_ID}: {key!r} is not a tensor")
        name = str(key)  # pyright: ignore[reportUnknownArgumentType]
        state[name.removeprefix("module.")] = value
    return state


def build_model(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """The texture-contrast CNN with upstream's layer names, loaded from ``state``."""
    from torch import nn

    def convs(n: int, *, pool: bool) -> nn.Sequential:
        layers: list[nn.Module] = []
        for _ in range(n):
            layers += [nn.Conv2d(32, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU()]
        if pool:
            layers.append(nn.AvgPool2d(kernel_size=3, padding=1, stride=2))
        return nn.Sequential(*layers)

    class Filters(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.hpf = nn.Conv2d(1, FILTERS, kernel_size=5, padding=2, bias=False)

    class TextureContrast(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.group1 = Filters()
            self.group1_b = nn.Sequential(
                nn.Conv2d(3 * FILTERS, 32, 3, padding=1),
                nn.BatchNorm2d(32),
                nn.Hardtanh(-5.0, 5.0),
            )
            self.group2 = convs(4, pool=True)
            self.group3 = convs(2, pool=True)
            self.group4 = convs(2, pool=True)
            self.group5 = convs(2, pool=False)
            self.pool = nn.AdaptiveAvgPool2d((1, 1))
            self.fc2 = nn.Linear(32, 1)

        def features(self, mosaic: torch.Tensor) -> torch.Tensor:
            n, _channels, height, width = mosaic.shape
            maps = self.group1.hpf(mosaic.reshape(-1, 1, height, width))
            return self.group1_b(maps.reshape(n, 3 * FILTERS, height, width))

        def forward(self, pair: torch.Tensor) -> torch.Tensor:
            diff = self.features(pair[:, 0]) - self.features(pair[:, 1])
            x = self.group5(self.group4(self.group3(self.group2(diff))))
            return self.fc2(self.pool(x).flatten(1))

    model = TextureContrast()
    model.load_state_dict(state, strict=True)
    return model.eval()


class PatchCraft:
    """P(AI) from PatchCraft (rich- and poor-texture mosaics, SRM filters, a small CNN)."""

    meta: Final = PassMeta(
        id="patchcraft",
        version="1",
        family=Family.ARTIFACT,
        license="unknown (no license stated by the authors)",
        min_memory_gb=0.5,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._model: torch.nn.Module | None = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            self._model = build_model(state_dict(load_pickle(self._weights))).to(device)
        return self._model

    def logit(self, image: LoadedImage) -> float:
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        pair = mosaics(image.rgb).unsqueeze(0).to(device)
        with torch.inference_mode():
            return float(model(pair).float().cpu().item())

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logit = self.logit(image)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        return self.meta.result(score, evidence={"logit": round(logit, 4)})
