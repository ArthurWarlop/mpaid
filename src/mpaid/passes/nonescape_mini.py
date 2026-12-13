"""nonescape mini (Aedilic, 2025): an EfficientNetV2-S distilled from a larger detector.

Trained by Aedilic on an undisclosed set of images; a 2-way softmax, whose second class is P(AI).
Upstream: github.com/e3ntity/nonescape (Apache-2.0, commit 52619d5); weights: the project's CDN,
at a URL without a version, so the SHA-256 is the pin. Checklist rank 12, issue #18.

Preprocessing is upstream's ``preprocess_image``: resize the short side to 256 px (bilinear with
antialiasing, on the tensor), centre-crop 224 px, JPEG at quality 100, ImageNet normalization. The
JPEG step goes through Pillow at 4:2:0, which gives the same pixels as torchvision's deprecated
codec.
"""

from __future__ import annotations

import io
import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "nonescape-mini-v0"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://nonescape.sfo2.cdn.digitaloceanspaces.com/nonescape-mini-v0.safetensors",
        "nonescape-mini-v0.safetensors",
        "7a0d0740c813ce199bc32ed16a5f4f4915895c4c9fdee0a98bdbeedd4f3631fd",
        86_666_672,
    ),
)
RESIZE: Final = 256
CROP: Final = 224
JPEG_QUALITY: Final = 100
EMBEDDING: Final = 1024
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def preprocess(rgb: NDArray[np.uint8]) -> torch.Tensor:
    """Upstream's transform: a ``(3, 224, 224)`` normalized tensor on the CPU."""
    import torch
    from torchvision.transforms.v2 import functional  # pyright: ignore[reportMissingTypeStubs]

    ops: Any = functional
    pixels: Any = torch.from_numpy(rgb.transpose(2, 0, 1).copy())  # pyright: ignore[reportUnknownMemberType]
    pixels = ops.center_crop(ops.resize(pixels, [RESIZE], antialias=True), [CROP, CROP])
    buffer = io.BytesIO()
    Image.fromarray(pixels.numpy().transpose(1, 2, 0)).save(
        buffer, "JPEG", quality=JPEG_QUALITY, subsampling="4:2:0"
    )
    recompressed = np.asarray(Image.open(buffer), dtype=np.float32) / 255.0
    normalized = (recompressed - MEAN) / STD
    return torch.from_numpy(normalized.transpose(2, 0, 1).copy())  # pyright: ignore[reportUnknownMemberType]


def build_model(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """torchvision's EfficientNetV2-S with a 1024-d output, then a linear layer of 2 logits."""
    import torch
    from torchvision.models import efficientnet_v2_s  # pyright: ignore[reportMissingTypeStubs]

    backbone: torch.nn.Module = efficientnet_v2_s(weights=None, num_classes=EMBEDDING)
    model = torch.nn.Sequential()
    model.add_module("backbone", backbone)
    model.add_module("head", torch.nn.Linear(EMBEDDING, 2))
    model.load_state_dict(dict(state), strict=True)
    return model.eval()


class NonescapeMini:
    """P(AI) from the nonescape mini detector."""

    meta: Final = PassMeta(
        id="nonescape_mini",
        version="1",
        family=Family.ARTIFACT,
        license="Apache-2.0",
        min_memory_gb=0.5,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._model: torch.nn.Module | None = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            self._model = build_model(load_safetensors(self._weights)).to(device)
        return self._model

    def logit(self, image: LoadedImage) -> float:
        """The AI logit minus the real one: its sigmoid is upstream's softmax probability."""
        import torch

        model = self._loaded()
        batch = preprocess(image.rgb)[None].to(next(model.parameters()).device)
        with torch.inference_mode():
            real, fake = model(batch)[0].float().cpu().unbind()
        return float(fake) - float(real)

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logit = self.logit(image)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        return self.meta.result(score, evidence={"logit": round(logit, 4)})
