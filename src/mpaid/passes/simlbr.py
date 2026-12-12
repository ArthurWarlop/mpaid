"""SimLBR, Latent Blending Regularization (Dhakal et al., CVPR 2026), run as published.

A frozen DINOv3 ViT-L/16 and a three-layer MLP (1024-512-256-1, ReLU) on its normalized CLS token;
one logit, whose sigmoid is P(AI). The head was trained on embeddings of generated images blended
towards those of real ones, so that it fits the real images closely instead of learning one
generator's traces. Checklist rank 5, issue #11.

Upstream: github.com/mvrl/SimLBR (commit ac90f86) has no license, so nothing of it is copied: the
code below is my own. Weights, all safetensors:

- the heads of Hugging Face ``MVRL/SimLBR`` (MIT, revision d92b9a5): ``aigc``, trained on ProGAN
  images, and ``genimage``, trained on GenImage SD v1.4;
- the backbone ``facebook/dinov3-vitl16-pretrain-lvd1689m`` (DINOv3 License: custom and gated,
  revision ea8dc28). Fetching it needs a Hugging Face login that Meta has granted access to.

Preprocessing is the upstream transform: the whole image squashed to 256 x 256 (bilinear,
antialiased), scaled to [0, 1] and normalized with DINOv3's *satellite* mean and standard
deviation. They don't match this backbone, which was trained on web images, but the heads were
trained that way.

Upstream loads DINOv3 through ``torch.hub``. Here Meta's weights run on timm's
``vit_large_patch16_dinov3``: no code is fetched.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final, Literal

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_safetensors

if TYPE_CHECKING:
    import torch

Head = Literal["aigc", "genimage"]

HEADS_ID: Final = "simlbr-heads"
BACKBONE_ID: Final = "dinov3-vitl16-lvd1689m"
_HEADS_URL: Final = (
    "https://huggingface.co/MVRL/SimLBR/resolve/d92b9a5c34c39ed2ea05ce164f85716bf7fa82c9/"
)
HEADS: Final[Mapping[Head, WeightFile]] = {
    "aigc": WeightFile(
        HEADS_ID,
        _HEADS_URL + "aigc/model.safetensors",
        "aigc.safetensors",
        sha256="0fc5cf6d30cb324ef651bdea4461ddd567569a16a89fca038b8ec839d8f21494",
        size=2_625_988,
    ),
    "genimage": WeightFile(
        HEADS_ID,
        _HEADS_URL + "genimage/model.safetensors",
        "genimage.safetensors",
        sha256="d829f60e91a8c8b7d1acbb99c59bb8271001401705d8cf73ce229fd91f46226b",
        size=2_625_988,
    ),
}
BACKBONE: Final = WeightFile.hugging_face(
    BACKBONE_ID,
    "facebook/dinov3-vitl16-pretrain-lvd1689m",
    "ea8dc2863c51be0a264bab82070e3e8836b02d51",
    "model.safetensors",
    sha256="dcb2e45127cccbf1601e5f42fef165eea275c8e5213197e8dcf3f48822718179",
    size=1_212_559_808,
)
HEAD: Final[Head] = "genimage"
"""Chosen on ``calib``'s robust track, by a rule fixed before scoring: macro TPR at 1% FPR of 40.7%
against 16.8% for ``aigc``."""
WEIGHTS: Final = (HEADS[HEAD], BACKBONE)

ARCHITECTURE: Final = "vit_large_patch16_dinov3"
SIZE: Final = 256
WIDTH: Final = 1024
MIN_SIDE: Final = 32
MEAN: Final = np.array([0.430, 0.411, 0.296], dtype=np.float32)
STD: Final = np.array([0.213, 0.156, 0.143], dtype=np.float32)

_EMBEDDINGS: Final = {
    "embeddings.cls_token": "cls_token",
    "embeddings.register_tokens": "reg_token",
    "embeddings.patch_embeddings.weight": "patch_embed.proj.weight",
    "embeddings.patch_embeddings.bias": "patch_embed.proj.bias",
    "norm.weight": "norm.weight",
    "norm.bias": "norm.bias",
}
_LAYER: Final = {
    "attention.o_proj": "attn.proj",
    "layer_scale1.lambda1": "gamma_1",
    "layer_scale2.lambda1": "gamma_2",
    "mlp.up_proj": "mlp.fc1",
    "mlp.down_proj": "mlp.fc2",
    "norm1": "norm1",
    "norm2": "norm2",
}


def preprocess(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """The upstream test transform: a ``(3, 256, 256)`` normalized array."""
    from PIL import Image

    resized = Image.fromarray(rgb).resize((SIZE, SIZE), Image.Resampling.BILINEAR)
    pixels = np.asarray(resized, dtype=np.float32) / 255.0
    return ((pixels - MEAN) / STD).transpose(2, 0, 1).copy()


def convert_backbone(source: Mapping[str, torch.Tensor]) -> dict[str, torch.Tensor]:
    """Meta's Hugging Face state dict under timm's names, with one ``qkv`` matrix per block."""
    import torch

    state: dict[str, torch.Tensor] = {}
    for key, value in source.items():
        if key == "embeddings.mask_token":
            continue  # for training only
        if key in _EMBEDDINGS:
            state[_EMBEDDINGS[key]] = value
            continue
        prefix, _, rest = key.partition(".")
        index, _, name = rest.partition(".")
        if prefix != "layer" or not index.isdigit():
            raise ValueError(f"{BACKBONE_ID}: unexpected key {key!r}")
        block = f"blocks.{index}."
        if name == "attention.q_proj.weight":
            parts = [source[f"layer.{index}.attention.{p}_proj.weight"] for p in "qkv"]
            state[block + "attn.qkv.weight"] = torch.cat(parts)
        elif name in ("attention.q_proj.bias", "attention.v_proj.bias"):
            # timm's model has no such bias: DINOv3 masks the keys' and the others are zero.
            if bool(value.any()):
                raise ValueError(f"{BACKBONE_ID}: {key!r} is not zero")
        elif name not in ("attention.k_proj.weight", "attention.v_proj.weight"):
            known = next((k for k in _LAYER if name == k or name.startswith(k + ".")), None)
            if known is None:
                raise ValueError(f"{BACKBONE_ID}: unexpected key {key!r}")
            state[block + _LAYER[known] + name[len(known) :]] = value
    return state


def build_head(state: Mapping[str, torch.Tensor]) -> torch.nn.Module:
    """The MLP on the CLS token; its dropouts do nothing at inference."""
    from torch import nn

    head = nn.Sequential(
        nn.Linear(WIDTH, WIDTH // 2),
        nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(WIDTH // 2, WIDTH // 4),
        nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(WIDTH // 4, 1),
    )
    head.load_state_dict(dict(state), strict=True)
    return head.eval()


def build_backbone(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """timm's DINOv3 ViT-L/16, returning the normalized CLS token."""
    import timm

    model: torch.nn.Module = timm.create_model(
        ARCHITECTURE, pretrained=False, img_size=SIZE, num_classes=0, global_pool="token"
    )
    model.load_state_dict(state, strict=True)
    return model.eval()


class SimLBR:
    """P(AI) from the SimLBR detector (an MLP on DINOv3 ViT-L/16's CLS token)."""

    meta: Final = PassMeta(
        id="simlbr",
        version="1",
        family=Family.VFM,
        license="MIT heads; DINOv3 License backbone",
        min_memory_gb=3.0,
    )

    def __init__(self, *, device: str | None = None, head: Head = HEAD) -> None:
        self._device = device
        self._head: Head = head
        self._model: Any = None

    def _loaded(self) -> torch.nn.Module:
        from torch import nn

        if self._model is None:
            device = get_device(self._device)
            backbone = build_backbone(convert_backbone(load_safetensors(BACKBONE)))
            head = build_head(load_safetensors(HEADS[self._head]))
            self._model = nn.Sequential(backbone, head).eval().to(device)
        model: torch.nn.Module = self._model
        return model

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
