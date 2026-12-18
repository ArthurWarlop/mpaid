"""FiSeR (Zhang, He et al., ICML 2026): a kNN vote among DINOv3 source embeddings.

FiSeR fine-tunes DINOv3 ViT-L/16 with two supervised contrastive losses, one between real and
generated images and one between individual generators, so that an image's embedding lies near
images from the same source. It releases the encoder only, with no head: an image is judged by
its nearest neighbours among embeddings of labelled training images. Checklist rank 17, issue #28.

Upstream: github.com/heyongxin233/FiSeR (commit ad2637c, MIT). Weights: the Hugging Face repo
``heyongxin233/FiSeR-DINOv3-ViT-L16`` (DINOv3 License, not gated). The network is transformers'
``DINOv3ViTModel``, as upstream runs it; nothing is vendored.

Run as upstream's evaluation and ``infer.py`` defaults:

- the image is resized to 224 x 224 px (bilinear, antialiased, in float) and ImageNet-normalized,
  as the repo's ``preprocessor_config.json`` makes transformers' processor do;
- the embedding is the CLS token of hidden state 18 (the output of the 18th of 24 blocks, before
  the final norm), L2-normalized. The last six blocks are not run: they do not change it;
- the score is upstream's "legacy" kNN rule with ``k = 25`` and temperature 0.05: the sigmoid of
  0.05 times the summed cosine similarities of the AI neighbours minus those of the real ones.

The paper's neighbours are WildFake's training images, which MPAID does not hold. Here they are
MPAID's own ``train`` split, clean track (every image compressed once as JPEG, so a file format
cannot tell the classes apart), from the datasets whose terms allow sharing derived data
(:data:`BANK_DATASETS`): ``scripts/build_fiser_bank.py`` embeds them. That bank is the one thing
fitted (CLAUDE.md rule 12, this checklist item); ``val`` and ``test_sealed`` never enter it.
Rebuilding it on other images is a new pass version.

The bank is published (open question 15 in ``STATUS.md``), so the pass needs no dataset: ``mpaid
fetch`` downloads it with the encoder, pinned to a revision and checked by SHA-256 (:data:`BANK`).
Version 1's bank also held RAISE-1k, Treasure and GenImage SD v1.4 images, whose terms do not
allow sharing it.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from pathlib import Path
from typing import TYPE_CHECKING, Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid import paths
from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors, verified_path

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "fiser-dinov3-vitl16"
ENCODER: Final = WeightFile.hugging_face(
    MODEL_ID,
    "heyongxin233/FiSeR-DINOv3-ViT-L16",
    "0c7bac7680d29bc2e1c5f338caa0ea949703a567",
    "model.safetensors",
    sha256="3bfda6c3040fe22f8fe82588bd4c8506572a6844a04c15bb5c8feebbbd9e11a5",
    size=606_300_792,
)
CONFIG: Final[Mapping[str, Any]] = {
    "hidden_size": 1024,
    "intermediate_size": 4096,
    "num_hidden_layers": 24,
    "num_attention_heads": 16,
    "num_register_tokens": 4,
    "patch_size": 16,
    "image_size": 224,
    "layer_norm_eps": 1e-5,
    "layerscale_value": 1.0,
    "rope_theta": 100.0,
    "pos_embed_rescale": 2.0,
    "query_bias": True,
    "key_bias": False,
    "value_bias": True,
    "proj_bias": True,
    "mlp_bias": True,
    "use_gated_mlp": False,
    "hidden_act": "gelu",
}
"""The repo's ``config.json``, without its training-only fields."""
SIZE: Final = 224
LAYER: Final = 18
"""Hidden state used, counting the patch embeddings as 0: upstream's ``--layer 18``."""
K: Final = 25
TEMPERATURE: Final = 0.05
MIN_SIDE: Final = 32
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = (0.485, 0.456, 0.406)
STD: Final = (0.229, 0.224, 0.225)

BANK_SPLIT: Final = "train"
BANK_TRACK: Final = "clean"
BANK_BENCHMARK: Final = "2.0.0"
"""The benchmark whose ``train`` split the bank holds. A new one needs a new pass version."""
BANK_DATASETS: Final = (
    "community-forensics-eval",
    "evalgen",
    "openfake-core-v2",
    "so-fake-ood-v3",
    "synthbuster",
)
"""The ``train`` datasets the bank holds: those whose terms allow sharing derived data."""
BANK_FILE: Final = f"fiser-bank-{BANK_SPLIT}-{BANK_TRACK}-{BANK_BENCHMARK}.npz"
BANK_REPO: Final = "WarlopA/mpaid-fiser-bank"
BANK_REVISION: Final = "0688a32c0e8161209be88fca8920a97975cf31c7"
BANK: Final = WeightFile(
    "mpaid-fiser-bank",
    f"https://huggingface.co/datasets/{BANK_REPO}/resolve/{BANK_REVISION}/{BANK_FILE}",
    BANK_FILE,
    "5f7ebea7c5a71f73b017eca226686154347585aab8f8e54666c7685c09ef48eb",
    31_691_975,
)
"""The published bank, fetched by ``mpaid fetch`` like the encoder's weights."""
WEIGHTS: Final = (ENCODER, BANK)
"""What ``mpaid fetch fiser`` downloads: the encoder and the bank."""


def bank_path() -> Path:
    """Where ``scripts/build_fiser_bank.py`` writes a newly built bank, before it is published."""
    return paths.data_root() / "derived" / "fiser-bank" / BANK_FILE


def preprocess(rgb: NDArray[np.uint8]) -> torch.Tensor:
    """The repo's image processor: a normalized ``(1, 3, 224, 224)`` tensor."""
    import torch
    from torchvision.transforms.v2 import (  # pyright: ignore[reportMissingTypeStubs]
        InterpolationMode,
        functional,
    )

    pixels = torch.from_numpy(rgb.copy()).permute(2, 0, 1).float() / 255.0  # pyright: ignore[reportUnknownMemberType]
    # In float, not on the 8-bit image: transformers' processor resizes so, in 4.x and 5.x alike.
    scaled: torch.Tensor = functional.resize(
        pixels, [SIZE, SIZE], interpolation=InterpolationMode.BILINEAR, antialias=True
    )
    mean = torch.tensor(MEAN).view(3, 1, 1)
    std = torch.tensor(STD).view(3, 1, 1)
    return ((scaled - mean) / std).unsqueeze(0)


def model_state(source: Mapping[str, torch.Tensor]) -> dict[str, torch.Tensor]:
    """The checkpoint under transformers' current names (its blocks moved under ``model.``)."""
    return {("model." + k if k.startswith("layer.") else k): v for k, v in source.items()}


def build_model(state: Mapping[str, torch.Tensor], config: Mapping[str, Any] = CONFIG) -> Any:
    """transformers' DINOv3 ViT loaded strictly in float32, cut after block ``LAYER``."""
    import torch
    from transformers import DINOv3ViTConfig, DINOv3ViTModel

    model: Any = DINOv3ViTModel(DINOv3ViTConfig(**config))
    model.load_state_dict({k: v.to(torch.float32) for k, v in state.items()}, strict=True)
    model.model.layer = model.model.layer[:LAYER]
    return model.float().eval()


def embed(model: Any, pixels: torch.Tensor) -> torch.Tensor:
    """The L2-normalized CLS token of hidden state ``LAYER``, one row per image."""
    import torch

    with torch.inference_mode():
        tokens = model.embeddings(pixels)
        rope = model.rotary_emb(pixels)
        hidden: torch.Tensor = model.model(tokens, position_embeddings=rope).last_hidden_state
        return torch.nn.functional.normalize(hidden[:, 0].float(), dim=-1)


def knn_probability(
    similarities: NDArray[np.float32], labels: NDArray[np.int8], temperature: float = TEMPERATURE
) -> float:
    """Upstream's legacy rule: sigmoid of ``temperature`` x (AI similarities - real ones)."""
    weighted = similarities.astype(np.float64) * temperature
    delta = float(weighted[labels == 0].sum() - weighted[labels == 1].sum())
    return 1.0 / (1.0 + math.exp(min(max(delta, -80.0), 80.0)))


def nearest(similarities: NDArray[np.float32], k: int) -> NDArray[np.intp]:
    """Indices of the ``k`` highest similarities, highest first."""
    distances = -similarities
    top = distances.argpartition(k - 1)[:k]
    return top[distances[top].argsort(kind="stable")]


class Bank:
    """The embeddings of the labelled ``train`` images, read from the data root."""

    def __init__(self, embeddings: NDArray[np.float32], labels: NDArray[np.int8]) -> None:
        if embeddings.ndim != 2 or len(embeddings) != len(labels) or len(labels) < K:
            raise ValueError("fiser: the bank needs at least K labelled rows of one width")
        if set(labels.tolist()) != {0, 1}:
            raise ValueError("fiser: the bank needs both real and AI images")
        self.embeddings = embeddings
        self.labels = labels

    @classmethod
    def load(cls, path: Path | None = None) -> Bank:
        """The bank at ``path``, or else the published one (checked against its SHA-256)."""
        if path is None:
            source = verified_path(BANK)
        else:
            source = path
            if not source.is_file():
                raise FileNotFoundError(
                    f"fiser: {source} is missing; fetch it with `mpaid fetch fiser`"
                )
        with np.load(source, allow_pickle=False) as data:
            recipe = str(data["recipe"])
            if recipe != recipe_id():
                raise ValueError(f"fiser: {source} was built as {recipe!r}, not {recipe_id()!r}")
            return cls(data["embeddings"].astype(np.float32), data["labels"].astype(np.int8))

    def neighbours(
        self, query: NDArray[np.float32]
    ) -> tuple[NDArray[np.float32], NDArray[np.int8]]:
        """Cosine similarities and labels of the ``K`` nearest rows, nearest first."""
        similarities: NDArray[np.float32] = self.embeddings @ query
        top = nearest(similarities, K)
        return similarities[top], self.labels[top]


def recipe_id() -> str:
    """What a bank holds, stored in it and checked when it is read."""
    sources = "+".join(BANK_DATASETS)
    return f"{MODEL_ID}:layer{LAYER}:{BANK_SPLIT}-{BANK_TRACK}@{BANK_BENCHMARK}:{sources}"


class FiSeR:
    """P(AI) from FiSeR's embedding of an image and its nearest ``train`` images."""

    meta: Final = PassMeta(
        id="fiser",
        version="2",
        family=Family.VFM,
        license="MIT (code); DINOv3 License (weights); CC-BY-NC-SA-4.0 (bank)",
        min_memory_gb=2.0,
    )

    def __init__(
        self,
        *,
        device: str | None = None,
        weights: WeightFile = ENCODER,
        bank: Bank | None = None,
    ) -> None:
        self._device = device
        self._weights = weights
        self._model: Any = None
        self._bank = bank

    def _loaded(self) -> Any:
        if self._model is None:
            device = get_device(self._device)
            self._model = build_model(model_state(load_safetensors(self._weights))).to(device)
        return self._model

    def embedding(self, image: LoadedImage) -> NDArray[np.float32]:
        """The image's normalized layer-18 embedding, as a ``(1024,)`` array."""
        model = self._loaded()
        device = next(model.parameters()).device
        row = embed(model, preprocess(image.rgb).to(device))[0]
        return row.cpu().numpy().astype(np.float32)

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        if self._bank is None:
            self._bank = Bank.load()
        similarities, labels = self._bank.neighbours(self.embedding(image))
        score = knn_probability(similarities, labels)
        return self.meta.result(
            score,
            evidence={
                "ai_neighbours": int(labels.sum()),
                "k": K,
                "nearest_similarity": round(float(similarities[0]), 4),
            },
        )
