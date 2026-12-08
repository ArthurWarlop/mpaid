"""Community Forensics ViT-S/16 at 384 px (Park and Owens, CVPR 2025), run as published.

A ViT-S/16 fine-tuned end to end on about 2.7 million images from about 4,800 generators, paired
with real photos; one logit, whose sigmoid is P(AI). Upstream: github.com/JeongsooP/Community-
Forensics (MIT, commit ee5b71d); weights: Hugging Face ``OwensLab/commfor-model-384`` (MIT,
revision 6076002, safetensors). Checklist rank 3, issue #9.

Preprocessing is the upstream test transform: resize the short side to 440 px (bilinear, as
torchvision's ``Resize`` on a PIL image), centre-crop 384 x 384, scale to [0, 1], normalize with
the ImageNet mean and standard deviation. The architecture is timm's
``vit_small_patch16_384`` with a one-logit head, built without downloading timm's own weights.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "commfor-model-384"
WEIGHTS: Final = (
    WeightFile.hugging_face(
        MODEL_ID,
        "OwensLab/commfor-model-384",
        "6076002bf0d9dd37537f965ee2f06f826c333b61",
        "model.safetensors",
        sha256="b89f36275f3bf5e2b040eee36597a8f19db051bff9a473a9cf7b2466284fb387",
        size=87_262_324,
    ),
)
ARCHITECTURE: Final = "vit_small_patch16_384"
RESIZE: Final = 440
CROP: Final = 384
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def preprocess(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """The upstream test transform: a ``(3, 384, 384)`` normalized array."""
    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    # torchvision's Resize(int): the short side becomes RESIZE, the long side is truncated.
    if width <= height:
        size = (RESIZE, int(RESIZE * height / width))
    else:
        size = (int(RESIZE * width / height), RESIZE)
    resized = Image.fromarray(rgb).resize(size, Image.Resampling.BILINEAR)
    # torchvision's CenterCrop rounds the offsets.
    left = round((size[0] - CROP) / 2.0)
    top = round((size[1] - CROP) / 2.0)
    cropped = resized.crop((left, top, left + CROP, top + CROP))
    pixels = np.asarray(cropped, dtype=np.float32) / 255.0
    return ((pixels - MEAN) / STD).transpose(2, 0, 1).copy()


def build_model(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """timm's ViT-S/16-384 with a one-logit head, loaded from the upstream state dict."""
    import timm

    model: torch.nn.Module = timm.create_model(ARCHITECTURE, pretrained=False, num_classes=1)
    prefix = "vit."
    if not all(key.startswith(prefix) for key in state):
        raise ValueError(f"{MODEL_ID}: expected every key to start with {prefix!r}")
    model.load_state_dict({key[len(prefix) :]: value for key, value in state.items()}, strict=True)
    return model.eval()


class CommunityForensics:
    """P(AI) from the Community Forensics ViT-S/16-384 detector."""

    meta: Final = PassMeta(
        id="community_forensics",
        version="1",
        family=Family.ARTIFACT,
        license="MIT",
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
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        pixels = preprocess(image.rgb)
        batch = torch.from_numpy(pixels).unsqueeze(0).to(device)  # pyright: ignore[reportUnknownMemberType]
        with torch.inference_mode():
            return float(model(batch).float().cpu().item())

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logit = self.logit(image)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        return self.meta.result(score, evidence={"logit": round(logit, 4)})
