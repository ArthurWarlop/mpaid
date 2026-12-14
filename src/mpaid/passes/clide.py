"""CLIDE (Betser et al., WACV 2026): how likely an image's CLIP embedding is among real photos.

Zero-shot: no detector was trained. The image's CLIP ViT-L/14 embedding is compared with its 500
nearest neighbours (cosine) among 5,000 real COCO photos. The neighbours give a local Gaussian
model on their 400 main directions, and the score is the embedding's squared distance to it, in
units of the neighbours' own spread. The paper's claim is that generated images lie further from
the real photos around them. Checklist rank 14, issue #20.

Upstream: github.com/FujitsuResearch/domain-adaptive-image-detection (commit 9ce640e, **CC BY-NC
4.0, patent rights reserved**: non-commercial use only). Nothing is copied: this is my own code for
the published formula, with the paper's defaults, and the authors' embeddings of their COCO photos
are fetched from upstream at install time. The backbone is OpenAI's CLIP, frozen.

The reference set stays upstream's. Real photos of ``calib`` in its place raise the ROC-AUC there
from 0.30 to 0.82 (robust track), but only by recognizing their own dataset: photos of a real source
that is not in the reference score as further than generated images. ``EXPERIMENTS.md``, issue #20.

P(AI) is ``d / (d + 400)``, with ``d`` the squared distance: upstream ranks images by ``-d / 2``
plus a constant and publishes no probability, so this one only keeps the order.
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle_tensor, load_safetensors

if TYPE_CHECKING:
    import torch

BACKBONE: Final = WeightFile.hugging_face(
    "clip-vitl14",
    "openai/clip-vit-large-patch14",
    "32bd64288804d66eefd0ccbe215aa642df71cc41",
    "model.safetensors",
    sha256="a2bf730a0c7debf160f7a6b50b3aaf3703e7e88ac73de7a314903141db026dcb",
    size=1_710_540_580,
)
REFERENCE: Final = WeightFile(
    "clide-coco-reference",
    "https://raw.githubusercontent.com/FujitsuResearch/domain-adaptive-image-detection/"
    "9ce640e57233374aa4e3f82a23d5c7d31b9f278d/rep_matrix_general.pt",
    "rep_matrix_general.pt",
    sha256="ca2c57deaefa436d8b2af0cd969b672dbffa2592ff215c401c5e5c07a4120d5d",
    size=15_361_220,
)
WEIGHTS: Final = (BACKBONE, REFERENCE)

NEIGHBOURS: Final = 500
DIRECTIONS: Final = 400
"""The paper's k and m: the neighbours of the local model, and the main directions it keeps."""
CROP: Final = 224
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.48145466, 0.4578275, 0.40821073], dtype=np.float32)
STD: Final = np.array([0.26862954, 0.26130258, 0.27577711], dtype=np.float32)


def preprocess(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """CLIP's input: short side resized to 224 px (bicubic), centre crop, CLIP's normalization."""
    from PIL import Image

    image = Image.fromarray(rgb)
    width, height = image.size
    short = min(width, height)
    size = (int(CROP * width / short), int(CROP * height / short))
    image = image.resize(size, Image.Resampling.BICUBIC)
    left, top = round((size[0] - CROP) / 2), round((size[1] - CROP) / 2)
    image = image.crop((left, top, left + CROP, top + CROP))
    pixels = (np.asarray(image, dtype=np.float32) / 255.0 - MEAN) / STD
    return pixels.transpose(2, 0, 1).copy()


def local_distance(
    embedding: NDArray[np.float64],
    reference: NDArray[np.float64],
    *,
    neighbours: int = NEIGHBOURS,
    directions: int = DIRECTIONS,
) -> float:
    """The squared Mahalanobis distance of ``embedding`` to its nearest references.

    Equal to whitening the neighbours by their main principal components and taking the squared
    norm, but read from their ``k x k`` Gram matrix, which is smaller than the covariance.
    """
    norms = np.linalg.norm(reference, axis=1) * np.linalg.norm(embedding)
    cosine = reference @ embedding / norms
    nearest = reference[np.argpartition(-cosine, neighbours - 1)[:neighbours]]
    centre = nearest.mean(axis=0)
    spread = nearest - centre
    values, vectors = np.linalg.eigh(spread @ spread.T)  # ascending; value = (k - 1) * variance
    values, vectors = values[-directions:], vectors[:, -directions:]
    along = vectors.T @ (spread @ (embedding - centre))
    return float(np.sum((along / values) ** 2) * (neighbours - 1))


def build_backbone(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """CLIP ViT-L/14's image encoder and projection; the text encoder's weights are ignored."""
    from transformers import CLIPVisionConfig, CLIPVisionModelWithProjection

    config = CLIPVisionConfig(
        hidden_size=1024,
        intermediate_size=4096,
        projection_dim=768,
        num_hidden_layers=24,
        num_attention_heads=16,
        image_size=CROP,
        patch_size=14,
        hidden_act="quick_gelu",
    )
    model: torch.nn.Module = CLIPVisionModelWithProjection(config)
    wanted = ("vision_model.", "visual_projection.")
    image_side = {
        k: v for k, v in state.items() if k.startswith(wanted) and not k.endswith("position_ids")
    }
    model.load_state_dict(image_side, strict=True)
    return model.eval()


class Clide:
    """How far the image's CLIP embedding lies from those of the real photos nearest to it."""

    meta: Final = PassMeta(
        id="clide",
        version="1",
        family=Family.ZERO_SHOT,
        license="CC BY-NC 4.0, patent rights reserved; OpenAI CLIP backbone",
        min_memory_gb=2.5,
    )

    def __init__(self, *, device: str | None = None) -> None:
        self._device = device
        self._model: Any = None
        self._reference: NDArray[np.float64] | None = None

    def _loaded(self) -> tuple[torch.nn.Module, NDArray[np.float64]]:
        if self._model is None or self._reference is None:
            self._reference = load_pickle_tensor(REFERENCE).double().numpy()
            self._model = build_backbone(load_safetensors(BACKBONE)).to(get_device(self._device))
        return cast("torch.nn.Module", self._model), self._reference

    def embedding(self, image: LoadedImage) -> NDArray[np.float64]:
        """The image's CLIP embedding, 768 values."""
        import torch

        model, _ = self._loaded()
        device = next(model.parameters()).device
        batch = torch.from_numpy(preprocess(image.rgb)[None]).to(device)
        with torch.inference_mode():
            out: torch.Tensor = model(pixel_values=batch).image_embeds[0]
        return out.float().cpu().double().numpy()

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        _, reference = self._loaded()
        distance = local_distance(self.embedding(image), reference)
        return self.meta.result(
            distance / (distance + DIRECTIONS), evidence={"squared_distance": round(distance, 3)}
        )
