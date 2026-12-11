"""B-Free (Guillaro et al., CVPR 2025), run as published.

A ViT-B/14 with four registers, initialized from DINOv2 and fully fine-tuned, with one logit whose
sigmoid is P(AI). It is trained on real COCO images and fakes made from them by Stable Diffusion
2.1 (self-conditioned reconstruction and inpainting), with heavy augmentation. Upstream:
github.com/grip-unina/B-Free (commit c6a9f89). Code and weights are under GRIP-UNINA's custom
license, for informational and non-profit use only, so nothing of theirs is copied here: the
weights are fetched at install time from GRIP's server (``BFREE_dino2reg4.zip``, pinned by its
SHA-256), and the checkpoint inside, a pickle, is read from the archive with
``weights_only=True``. Checklist rank 9, issue #15.

Inference follows upstream's test code, at the image's own resolution with no resize:

- pixels are scaled to [0, 1] and normalized with the ImageNet mean and standard deviation;
- the image is cut to whole 14-pixel patches (the bottom and right remainders dropped, as the
  patch embedding's stride does), and five 504 x 504 crops (36 x 36 patches) are scored: the
  centre one and the four corners; the logit is their mean;
- an image with fewer than 36 patches on a side is tiled until it has them, then cut to the
  top-left 504 x 504, so the five crops are the same and one is scored.

Upstream applies the patch embedding to the whole image and crops its token grid. Cropping the
pixels at the same patch boundaries first gives the same tokens, since the embedding is a
14-pixel convolution with stride 14, and it bounds the memory on large images. The model is
timm's ``vit_base_patch14_reg4_dinov2`` at 504 px, upstream's architecture; no code is fetched.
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
from mpaid.weights import WeightFile, load_pickle_member

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "bfree-dinov2-vitb14-reg4"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://www.grip.unina.it/download/prog/B-Free/weights/BFREE_dino2reg4.zip",
        "BFREE_dino2reg4.zip",
        sha256="8230fd3f0f3a64a6403acb692ce1663718ed16f36a5a4de4a68c0d273781769f",
        size=321_653_488,
    ),
)
CHECKPOINT: Final = "BFREE_dino2reg4/model_epoch_best.pth"
"""The checkpoint's path inside the archive."""
ARCHITECTURE: Final = "vit_base_patch14_reg4_dinov2"
PATCH: Final = 14
GRID: Final = 36
CROP: Final = GRID * PATCH
MIN_SIDE: Final = 32
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def crops(rgb: NDArray[np.uint8]) -> tuple[NDArray[np.float32], bool]:
    """The normalized ``(n, 3, 504, 504)`` crops upstream scores, and whether it tiled the image.

    ``n`` is 5 (centre, top-left, bottom-left, bottom-right, top-right) for an image of at least
    36 x 36 whole patches, and 1 for a smaller one, whose five crops would be the same.
    """
    rows, cols = int(rgb.shape[0]) // PATCH, int(rgb.shape[1]) // PATCH
    if rows == 0 or cols == 0:
        raise ValueError(f"{MODEL_ID}: image smaller than one {PATCH} px patch")
    whole: NDArray[np.uint8] = rgb[: rows * PATCH, : cols * PATCH]
    tiled = rows < GRID or cols < GRID
    if tiled:
        # Repeat the image from its top-left corner, as upstream tiles the token grid.
        down = np.arange(max(CROP, rows * PATCH)) % (rows * PATCH)
        across = np.arange(max(CROP, cols * PATCH)) % (cols * PATCH)
        whole = whole[down][:, across]
        corners = [(0, 0)]
    else:
        top, left = (rows - GRID) // 2 * PATCH, (cols - GRID) // 2 * PATCH
        bottom, right = (rows - GRID) * PATCH, (cols - GRID) * PATCH
        corners = [(top, left), (0, 0), (bottom, 0), (bottom, right), (0, right)]
    batch = np.empty((len(corners), CROP, CROP, 3), dtype=np.float32)
    for i, (y, x) in enumerate(corners):
        batch[i] = whole[y : y + CROP, x : x + CROP]
    batch = (batch / 255.0 - MEAN) / STD
    return batch.transpose(0, 3, 1, 2).copy(), tiled


def state_dict(checkpoint: Mapping[str, object]) -> dict[str, torch.Tensor]:
    """The checkpoint's ``model`` state dict, checked to hold only tensors."""
    import torch

    model = checkpoint.get("model")
    if not isinstance(model, Mapping):
        raise ValueError(f"{MODEL_ID}: the checkpoint has no 'model' state dict")
    state: dict[str, torch.Tensor] = {}
    for key, value in model.items():  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(value, torch.Tensor):
            raise ValueError(f"{MODEL_ID}: {key!r} is not a tensor")
        state[str(key)] = value  # pyright: ignore[reportUnknownArgumentType]
    return state


def build_model(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """timm's DINOv2 ViT-B/14 with four registers at 504 px and a one-logit head."""
    import timm

    model: torch.nn.Module = timm.create_model(
        ARCHITECTURE, pretrained=False, img_size=CROP, num_classes=1
    )
    model.load_state_dict(state, strict=True)
    return model.eval()


class BFree:
    """P(AI) from B-Free (DINOv2-initialized ViT-B/14 with registers, five native crops)."""

    meta: Final = PassMeta(
        id="bfree",
        version="1",
        family=Family.VFM,
        license="GRIP-UNINA custom license (non-profit use only)",
        min_memory_gb=2.0,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._model: torch.nn.Module | None = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            checkpoint = load_pickle_member(self._weights, CHECKPOINT)
            self._model = build_model(state_dict(checkpoint)).to(device)
        return self._model

    def logit(self, image: LoadedImage) -> tuple[float, int, bool]:
        """The mean logit over the crops, the number of crops scored, and whether it tiled."""
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        pixels, tiled = crops(image.rgb)
        batch = torch.from_numpy(pixels).to(device)  # pyright: ignore[reportUnknownMemberType]
        with torch.inference_mode():
            logits = model(batch).float().cpu()
        return float(logits.mean().item()), int(pixels.shape[0]), tiled

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logit, n_crops, tiled = self.logit(image)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        return self.meta.result(
            score, evidence={"logit": round(logit, 4), "crops": n_crops, "tiled": tiled}
        )
