"""DDA, Dual Data Alignment (Chen et al., NeurIPS 2025), run as published.

DINOv2 ViT-L/14 with rank-8 LoRA on every attention and MLP projection and a linear head on the
normalized CLS token; one logit, whose sigmoid is P(AI). Trained on COCO train2017 photos and
their VAE reconstructions, aligned in pixels and frequency content. Upstream:
github.com/roy-ch/Dual-Data-Alignment (Apache-2.0, commit 08d6b41); weights: Hugging Face
``Junwei-Xi/Dual-Data-Alignment`` (Apache-2.0, revision 4390d90, ``DDA_ckpt.pth``, a pickle
loaded with ``weights_only=True`` after its SHA-256 check). Checklist rank 8, issue #14.

Preprocessing follows the upstream test transform, centre-crop 336 x 336 with no resize, scale to
[0, 1] and normalize with the CLIP mean and standard deviation, with one change (version 2,
issue #57): an image whose short side is below 336 px is not padded with black, as torchvision's
``CenterCrop`` would do, but centre-cropped to the largest square whose side is a multiple of the
14 px patch (252 x 252 for a 256 px image), and the model runs on that smaller patch grid. Every
image of the clean and robust tracks is 256 x 256, so version 1 saw each inside a 40 px black
frame it never met in training. An image of at least 336 x 336 is scored as in version 1.

The upstream model loads DINOv2 through ``torch.hub`` and wraps its linear layers with LoRA.
Here the LoRA is merged into the linear weights (``W + (alpha / rank) B A``, exact up to
rounding), DINOv2's 37 x 37 positional embedding is resized to the input's patch grid with
DINOv2's own bicubic call, and the result runs on timm's ``vit_large_patch14_dinov2``: no code is
fetched.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from typing import TYPE_CHECKING, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "dda-dinov2-vitl14"
WEIGHTS: Final = (
    WeightFile.hugging_face(
        MODEL_ID,
        "Junwei-Xi/Dual-Data-Alignment",
        "4390d9023899196b437480bb6a441915ef5d816c",
        "DDA_ckpt.pth",
        sha256="b27a31d39374803ddeff02bfabb2be76e190b04300490cddfafb24f683f37e3e",
        size=1_255_621_296,
    ),
)
ARCHITECTURE: Final = "vit_large_patch14_dinov2"
CROP: Final = 336
PATCH: Final = 14
LORA_RANK: Final = 8
LORA_ALPHA: Final = 1.0
POS_INTERPOLATE_OFFSET: Final = 0.1
"""DINOv2's ``interpolate_offset``: its positional embedding is resized by (n + 0.1) / M."""
MIN_SIDE: Final = 32
MEAN: Final = np.array([0.48145466, 0.4578275, 0.40821073], dtype=np.float32)
STD: Final = np.array([0.26862954, 0.26130258, 0.27577711], dtype=np.float32)

_BACKBONE: Final = "base_model.model."
_HEAD: Final = "base_model.fc."
_LORA_TARGETS: Final = ("attn.qkv", "attn.proj", "mlp.fc1", "mlp.fc2")


def crop_side(width: int, height: int) -> int:
    """The side of the square crop: 336, or the largest multiple of 14 that fits a smaller image."""
    short = min(width, height)
    return CROP if short >= CROP else PATCH * (short // PATCH)


def preprocess(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """A ``(3, side, side)`` normalized centre crop, ``side`` from :func:`crop_side`."""
    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    side = crop_side(width, height)
    top = round((height - side) / 2.0)  # torchvision's CenterCrop offsets
    left = round((width - side) / 2.0)
    pixels = rgb[top : top + side, left : left + side].astype(np.float32) / 255.0
    return ((pixels - MEAN) / STD).transpose(2, 0, 1).copy()


def resize_pos_embed(pos_embed: torch.Tensor, grid: int) -> torch.Tensor:
    """DINOv2's ``interpolate_pos_encoding`` for a square ``grid`` x ``grid`` input."""
    import torch
    from torch.nn import functional as F

    tokens = pos_embed.shape[1] - 1
    side = math.isqrt(tokens)
    if side * side != tokens:
        raise ValueError(f"{MODEL_ID}: positional embedding of {tokens} tokens is not square")
    dim = pos_embed.shape[-1]
    scale = float(grid + POS_INTERPOLATE_OFFSET) / side
    patches = F.interpolate(
        pos_embed[:, 1:].float().reshape(1, side, side, dim).permute(0, 3, 1, 2),
        scale_factor=(scale, scale),
        mode="bicubic",
        antialias=False,
    )
    if tuple(patches.shape[-2:]) != (grid, grid):
        raise ValueError(f"{MODEL_ID}: resized positional embedding is {patches.shape}")
    patches = patches.permute(0, 2, 3, 1).reshape(1, grid * grid, dim)
    return torch.cat((pos_embed[:, :1].float(), patches), dim=1)


def merge_state(checkpoint: Mapping[str, object]) -> dict[str, torch.Tensor]:
    """The upstream checkpoint as a timm DINOv2 ViT-L/14 state dict, LoRA merged.

    The positional embedding keeps its trained 37 x 37 grid; :func:`build_model` and
    :meth:`DDA.logit` resize it to the input's grid.
    """
    import torch

    model = checkpoint.get("model")
    if not isinstance(model, Mapping):
        raise ValueError(f"{MODEL_ID}: the checkpoint has no 'model' state dict")
    source: dict[str, torch.Tensor] = {}
    for key, value in model.items():  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(value, torch.Tensor):
            raise ValueError(f"{MODEL_ID}: {key!r} is not a tensor")
        source[str(key)] = value  # pyright: ignore[reportUnknownArgumentType]

    state: dict[str, torch.Tensor] = {}
    scale = LORA_ALPHA / LORA_RANK
    for key, value in source.items():
        if key.startswith(_HEAD):
            state["head." + key[len(_HEAD) :]] = value
            continue
        if not key.startswith(_BACKBONE):
            raise ValueError(f"{MODEL_ID}: unexpected key {key!r}")
        name = key[len(_BACKBONE) :]
        if name == "mask_token" or ".lora." in name:
            continue  # the mask token is for training; LoRA is merged below
        if ".original_layer." in name:
            layer, _, param = name.partition(".original_layer.")
            if not layer.endswith(_LORA_TARGETS):
                raise ValueError(f"{MODEL_ID}: LoRA on an unexpected layer {layer!r}")
            if param == "weight":
                a = source[f"{_BACKBONE}{layer}.lora.lora_A"].float()
                b = source[f"{_BACKBONE}{layer}.lora.lora_B"].float()
                if a.shape[0] != LORA_RANK:
                    raise ValueError(f"{MODEL_ID}: LoRA rank {a.shape[0]}, expected {LORA_RANK}")
                value = value.float() + scale * (b @ a)
            state[f"{layer}.{param}"] = value
            continue
        state[name] = value
    return state


def build_model(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """timm's DINOv2 ViT-L/14 at 336 px with a one-logit head on the normalized CLS token."""
    import timm

    model: torch.nn.Module = timm.create_model(
        ARCHITECTURE, pretrained=False, img_size=CROP, num_classes=1, global_pool="token"
    )
    model.load_state_dict(
        {**state, "pos_embed": resize_pos_embed(state["pos_embed"], CROP // PATCH)}, strict=True
    )
    return model.eval()


def forward(model: torch.nn.Module, batch: torch.Tensor, pos_embed: torch.Tensor) -> torch.Tensor:
    """The model's logit on ``batch`` with ``pos_embed`` resized to the batch's patch grid.

    timm's ``VisionTransformer.forward`` without the patch embedding's fixed-size check and timm's
    own position resampling: for a 336 px batch and the model's own positional embedding it is
    ``model(batch)``.
    """
    import torch

    def part(name: str) -> Callable[[torch.Tensor], torch.Tensor]:
        return cast("Callable[[torch.Tensor], torch.Tensor]", getattr(model, name))

    tokens = model.get_submodule("patch_embed.proj")(batch).flatten(2).transpose(1, 2)
    cls = cast("torch.Tensor", model.cls_token).expand(tokens.shape[0], -1, -1)
    x = torch.cat((cls, tokens), dim=1) + pos_embed
    for name in ("patch_drop", "norm_pre", "blocks", "norm", "forward_head"):
        x = part(name)(x)
    return x


class DDA:
    """P(AI) from the DDA detector (DINOv2 ViT-L/14 with merged LoRA)."""

    meta: Final = PassMeta(
        id="dda",
        version="2",
        family=Family.VFM,
        license="Apache-2.0",
        min_memory_gb=3.0,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._model: tuple[torch.nn.Module, torch.Tensor] | None = None
        self._pos: dict[int, torch.Tensor] = {}

    def _loaded(self) -> tuple[torch.nn.Module, torch.Tensor]:
        """The model, and its positional embedding at the trained 37 x 37 grid."""
        if self._model is None:
            state = merge_state(load_pickle(self._weights))
            self._model = build_model(state).to(get_device(self._device)), state["pos_embed"]
        return self._model

    def _pos_embed(self, grid: int, device: torch.device) -> torch.Tensor:
        if grid not in self._pos:
            self._pos[grid] = resize_pos_embed(self._loaded()[1], grid).to(device)
        return self._pos[grid]

    def logit(self, image: LoadedImage) -> float:
        import torch

        model = self._loaded()[0]
        device = next(model.parameters()).device
        pixels = preprocess(image.rgb)
        batch = torch.from_numpy(pixels).unsqueeze(0).to(device)  # pyright: ignore[reportUnknownMemberType]
        with torch.inference_mode():
            logits = forward(model, batch, self._pos_embed(pixels.shape[-1] // PATCH, device))
            return float(logits.float().cpu().item())

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        logit = self.logit(image)
        score = 1.0 / (1.0 + math.exp(-min(max(logit, -60.0), 60.0)))
        side = crop_side(image.width, image.height)
        return self.meta.result(score, evidence={"logit": round(logit, 4), "side": side})
