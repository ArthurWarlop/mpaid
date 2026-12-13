"""RIGID (He, Chen and Ho, TMLR 2026): how far tiny noise moves a DINOv2 embedding.

Zero-shot: no detector was trained. The image and a copy with faint Gaussian noise each go through
Meta's frozen DINOv2 ViT-L/14, and the score is the cosine distance between the two CLS
embeddings. The paper's claim is that generated images move more than real ones. Checklist rank
11, issue #17.

The authors released no code. This is my own implementation, checked against the one in Deja VAE
(``iamsaugatpandey/deja-vae`` at 6cf130e, ``code/rigid.py``, MIT): short side resized to 256 px
(bicubic), centre crop of 224 px, ImageNet normalization. The noise is seeded with :data:`SEED` for
every image, so a score is reproducible.

The noise level was chosen on ``calib`` among five levels, added to the pixels or after the
normalization, with the score's direction left open: 0.01 on the pixels, instead of the paper's
0.05. The paper's direction had a ROC-AUC above 0.5 at every level. ``EXPERIMENTS.md``, issue #17,
has the table.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING, Any, Final, Literal

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors

if TYPE_CHECKING:
    import torch

Space = Literal["pixel", "norm"]

BACKBONE: Final = WeightFile.hugging_face(
    "dinov2-vitl14",
    "facebook/dinov2-large",
    "47b73eefe95e8d44ec3623f8890bd894b6ea2d6c",
    "model.safetensors",
    sha256="399fba97a95f22c36834418bc69373364a99af3a1153da1c0fb31db567c92e23",
    size=1_217_522_888,
)
WEIGHTS: Final = (BACKBONE,)

RESIZE: Final = 256
CROP: Final = 224
SEED: Final = 0
MIN_SIDE: Final = 32
MEAN: Final = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD: Final = np.array([0.229, 0.224, 0.225], dtype=np.float32)

NOISE: Final = 0.01
"""Standard deviation of the noise, chosen on ``calib``."""
SPACE: Final[Space] = "pixel"
"""Where the noise is added: to the pixels in [0, 1], or after the normalization."""

_RENAMED: Final = {
    ".attention.attention.query.": ".attention.q_proj.",
    ".attention.attention.key.": ".attention.k_proj.",
    ".attention.attention.value.": ".attention.v_proj.",
    ".attention.output.dense.": ".attention.o_proj.",
}
"""The checkpoint's names for the attention layers, and transformers' names since version 5."""


def crop(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """The centre of the image as ``(3, 224, 224)`` values in [0, 1]."""
    from PIL import Image

    image = Image.fromarray(rgb)
    width, height = image.size
    scale = RESIZE / min(width, height)
    width, height = max(RESIZE, round(width * scale)), max(RESIZE, round(height * scale))
    image = image.resize((width, height), Image.Resampling.BICUBIC)
    left, top = (width - CROP) // 2, (height - CROP) // 2
    image = image.crop((left, top, left + CROP, top + CROP))
    return (np.asarray(image, dtype=np.float32) / 255.0).transpose(2, 0, 1).copy()


def normalize(pixels: NDArray[np.float32]) -> NDArray[np.float32]:
    """ImageNet normalization."""
    return (pixels - MEAN[:, None, None]) / STD[:, None, None]


def noisy(pixels: NDArray[np.float32], sigma: float, space: Space) -> NDArray[np.float32]:
    """The normalized noisy copy; the same seeded noise pattern for every image."""
    noise: NDArray[np.float32] = sigma * np.random.default_rng(SEED).standard_normal(
        pixels.shape, dtype=np.float32
    )
    if space == "norm":
        return normalize(pixels) + noise
    moved: NDArray[np.float32] = np.minimum(np.maximum(pixels + noise, 0.0), 1.0)
    return normalize(moved)


def renamed(key: str) -> str:
    """A checkpoint key under the name transformers now gives it."""
    for old, new in _RENAMED.items():
        key = key.replace(old, new)
    return key


def build_backbone(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """DINOv2 ViT-L/14 on transformers; its defaults are upstream's config but for the size."""
    from transformers import Dinov2Config, Dinov2Model

    config = Dinov2Config(
        hidden_size=1024,
        num_hidden_layers=24,
        num_attention_heads=16,
        image_size=518,
        patch_size=14,
    )
    model: torch.nn.Module = Dinov2Model(config)
    model.load_state_dict({renamed(k): v for k, v in state.items()}, strict=True)
    return model.eval()


class Rigid:
    """How far faint noise moves the image's DINOv2 embedding."""

    meta: Final = PassMeta(
        id="rigid",
        version="1",
        family=Family.ZERO_SHOT,
        license="Apache-2.0 backbone",
        min_memory_gb=2.5,
    )

    def __init__(self, *, device: str | None = None) -> None:
        self._device = device
        self._model: Any = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            self._model = build_backbone(load_safetensors(BACKBONE)).to(device)
        model: torch.nn.Module = self._model
        return model

    def distances(
        self, image: LoadedImage, settings: Sequence[tuple[Space, float]] = ((SPACE, NOISE),)
    ) -> list[float]:
        """The cosine distance of the image's embedding to each noisy copy's, per setting."""
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        pixels = crop(image.rgb)
        views = [normalize(pixels), *(noisy(pixels, sigma, space) for space, sigma in settings)]
        batch = torch.from_numpy(np.stack(views)).to(device)  # pyright: ignore[reportUnknownMemberType]
        with torch.inference_mode():
            tokens: torch.Tensor = model(pixel_values=batch).last_hidden_state[:, 0]
            cosine = torch.nn.functional.cosine_similarity(tokens[:1], tokens[1:], dim=1)
        out = (1.0 - cosine.double()).cpu() if device.type != "mps" else 1.0 - cosine.cpu().double()
        return [float(out[i]) for i in range(out.numel())]

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        distance = self.distances(image)[0]
        score = min(max(distance, 0.0), 1.0)
        return self.meta.result(score, evidence={"cosine_distance": round(distance, 6)})
