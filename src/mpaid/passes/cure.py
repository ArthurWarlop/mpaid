"""CuRe, Continuous Source Responses (Cui et al., arXiv 2609.14316), run as published.

A frozen Perception Encoder PE-Core L/14 at 336 px with rank-64 LoRA on the query and value
projections, trained to regress the mixing ratio of blended real and generated images; the mean
of its patch tokens is centred, projected onto a 128-dimensional "source-response" subspace and
classified by a linear head with two logits. P(AI) is the softmax of the second. Trained on
GenImage SD v1.4 only. Checklist rank 4, issue #10.

Upstream: github.com/manic-cui/CuRe (Apache-2.0, commit 5d87c92), whose model and preprocessing
are vendored in ``third_party/cure/`` for the equivalence check. Weights, both pickles loaded with
``weights_only=True`` after their SHA-256 check:

- the adapter ``weights/cure_adapter.pt`` of Hugging Face ``mannicui0/CuRe`` (Apache-2.0,
  revision 4a60341): LoRA, subspace and head;
- the backbone ``PE-Core-L14-336.pt`` of ``facebook/PE-Core-L14-336`` (Apache-2.0, revision
  bafb0f7), of which only the visual tower is used.

Preprocessing is upstream's albumentations 2.0.8 pipeline, reproduced step by step with the same
OpenCV and Pillow calls (checked against albumentations itself, ``EXPERIMENTS.md``):

1. a PNG file is re-encoded as JPEG q96 with Pillow (upstream decides from the file suffix, the
   pass from the container format);
2. the short side is resized to 390 px (bicubic), then a centre crop of 390 x 390 is resized to
   336 x 336 (bicubic);
3. the crop goes through JPEG q70 with OpenCV, which takes the RGB array as BGR, as upstream does;
4. pixels are scaled to [-1, 1].

The LoRA is merged into the query and value rows of each block's input projection
(``W + 2 B A``, exact up to rounding), so the model is a plain PE-Core vision tower.
"""

from __future__ import annotations

import io
import math
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, Input, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

ADAPTER_ID: Final = "cure-adapter-pe-core-l14"
BACKBONE_ID: Final = "pe-core-l14-336"
WEIGHTS: Final = (
    WeightFile(
        ADAPTER_ID,
        "https://huggingface.co/mannicui0/CuRe/resolve/4a6034187ef3fa643fc179eb894dc82a62710f4a/"
        "weights/cure_adapter.pt",
        "cure_adapter.pt",
        sha256="17cabb334563c15abc8827db87dc272a4aef10f4279025faee1ef8d32c444ae1",
        size=25_728_649,
    ),
    WeightFile.hugging_face(
        BACKBONE_ID,
        "facebook/PE-Core-L14-336",
        "bafb0f76541d399057e980a25947f67acec76575",
        "PE-Core-L14-336.pt",
        sha256="0cdab5b338cbaa1e7a5dcd1b2fb4c9f4d5df1abd289564658edbab64a650e7e8",
        size=2_684_747_432,
    ),
)

SIZE: Final = 336
RESIZE: Final = 390
PATCH: Final = 14
WIDTH: Final = 1024
LAYERS: Final = 24
HEADS: Final = 16
SUBSPACE: Final = 128
LORA_SCALE: Final = 2.0
PNG_JPEG_QUALITY: Final = 96
JPEG_QUALITY: Final = 70
MIN_SIDE: Final = 32

_VISUAL: Final = "visual."
_UNUSED: Final = ("visual.proj", "visual.attn_pool.")
"""PE-Core's attention pooling and projection: CuRe averages the patch tokens instead."""
_LORA: Final = ("lora_A_q", "lora_B_q", "lora_A_v", "lora_B_v")


def preprocess(rgb: NDArray[np.uint8], *, png: bool) -> NDArray[np.float32]:
    """Upstream's test transform: a ``(3, 336, 336)`` array in [-1, 1]."""
    import cv2
    from PIL import Image

    if png:
        buffer = io.BytesIO()
        Image.fromarray(rgb).save(buffer, format="JPEG", quality=PNG_JPEG_QUALITY)
        buffer.seek(0)
        with Image.open(buffer) as decoded:
            rgb = np.asarray(decoded.convert("RGB"))
    height, width = int(rgb.shape[0]), int(rgb.shape[1])
    scale = RESIZE / min(height, width)
    new_h, new_w = max(1, round(height * scale)), max(1, round(width * scale))
    if (new_h, new_w) != (height, width):
        rgb = np.asarray(cv2.resize(rgb, (new_w, new_h), interpolation=cv2.INTER_CUBIC), np.uint8)
    top, left = (new_h - RESIZE) // 2, (new_w - RESIZE) // 2
    crop = np.ascontiguousarray(rgb[top : top + RESIZE, left : left + RESIZE])
    crop = np.asarray(cv2.resize(crop, (SIZE, SIZE), interpolation=cv2.INTER_CUBIC))
    ok, encoded = cv2.imencode(".jpg", crop, (int(cv2.IMWRITE_JPEG_QUALITY), JPEG_QUALITY))
    if not ok:
        raise ValueError("JPEG encoding failed")
    crop = np.asarray(cv2.imdecode(encoded, cv2.IMREAD_UNCHANGED))
    pixels = (crop.astype(np.float32) / 255.0 - 0.5) / 0.5
    return pixels.transpose(2, 0, 1).copy()


def _tensors(mapping: Mapping[str, object], name: str) -> dict[str, torch.Tensor]:
    import torch

    out: dict[str, torch.Tensor] = {}
    for key, value in mapping.items():
        if not isinstance(value, torch.Tensor):
            raise ValueError(f"{name}: {key!r} is not a tensor")
        out[key] = value
    return out


def merge_state(
    adapter: Mapping[str, object], backbone: Mapping[str, object]
) -> dict[str, torch.Tensor]:
    """The state dict of :class:`CuReModel`: PE-Core's visual tower with the LoRA merged in."""
    base = _tensors(backbone, BACKBONE_ID)
    extra = _tensors(adapter, ADAPTER_ID)
    state = {
        "backbone." + k[len(_VISUAL) :]: v.float()
        for k, v in base.items()
        if k.startswith(_VISUAL) and not k.startswith(_UNUSED)
    }
    overlap = sorted(set(state) & set(extra))
    if overlap:
        raise ValueError(f"{ADAPTER_ID}: the adapter overrides backbone weights {overlap[:3]}")
    for key, value in extra.items():
        if ".lora_" in key:
            continue
        state[key] = value.float()
    prefixes = sorted(k.removesuffix("lora_A_q") for k in extra if k.endswith(".attn.lora_A_q"))
    for prefix in prefixes:
        weight = state[prefix + "in_proj_weight"].clone()
        width = weight.shape[1]
        for part, rows in (("q", slice(0, width)), ("v", slice(2 * width, 3 * width))):
            a = extra[f"{prefix}lora_A_{part}"].float()
            b = extra[f"{prefix}lora_B_{part}"].float()
            weight[rows] += LORA_SCALE * (b @ a)
        state[prefix + "in_proj_weight"] = weight
    merged = {k.removesuffix(suffix) for k in extra for suffix in _LORA if k.endswith(suffix)}
    if merged != set(prefixes):
        raise ValueError(f"{ADAPTER_ID}: incomplete LoRA in {sorted(merged ^ set(prefixes))[:3]}")
    return state


def _build(state: dict[str, torch.Tensor]) -> torch.nn.Module:
    """PE-Core L/14 at 336 px with CuRe's subspace head; LoRA already merged."""
    from collections import OrderedDict

    import torch
    from torch import nn
    from torch.nn import functional as F

    grid = SIZE // PATCH
    head_dim = WIDTH // HEADS

    def rope_angles() -> torch.Tensor:
        # 2D rotary embedding of upstream's Rotary2D: 16 frequencies per axis, positions from 1,
        # the class token unrotated.
        freqs = 1.0 / (10000 ** (torch.arange(0, head_dim // 2, 2).float() / (head_dim // 2)))
        axis = torch.einsum("p,f->pf", torch.arange(grid).float() + 1, freqs)
        axis = axis.repeat_interleave(2, dim=-1)
        vertical = axis[:, None].expand(grid, grid, -1)
        horizontal = axis[None, :].expand(grid, grid, -1)
        angles = torch.cat([horizontal, vertical], dim=-1).reshape(grid * grid, head_dim)
        return torch.cat([torch.zeros(1, head_dim), angles], dim=0)[None, None]

    class Attention(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.in_proj_weight = nn.Parameter(torch.empty(3 * WIDTH, WIDTH))
            self.in_proj_bias = nn.Parameter(torch.empty(3 * WIDTH))
            self.out_proj = nn.Linear(WIDTH, WIDTH)

        def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
            batch, tokens, _ = x.shape
            qkv = F.linear(x, self.in_proj_weight, self.in_proj_bias)
            q, k, v = (
                t.reshape(batch, tokens, HEADS, head_dim).transpose(1, 2) for t in qkv.chunk(3, -1)
            )

            def rotate(t: torch.Tensor) -> torch.Tensor:
                first, second = t.reshape(*t.shape[:-1], -1, 2).unbind(-1)
                return t * cos + torch.stack([-second, first], dim=-1).flatten(-2) * sin

            out = F.scaled_dot_product_attention(rotate(q), rotate(k), v, scale=head_dim**-0.5)
            return self.out_proj(out.transpose(1, 2).reshape(batch, tokens, WIDTH))

    class Block(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.attn = Attention()
            self.ln_1 = nn.LayerNorm(WIDTH, eps=1e-5)
            self.ln_2 = nn.LayerNorm(WIDTH, eps=1e-5)
            self.mlp = nn.Sequential(
                OrderedDict(
                    [
                        ("c_fc", nn.Linear(WIDTH, 4 * WIDTH)),
                        ("gelu", nn.GELU()),
                        ("c_proj", nn.Linear(4 * WIDTH, WIDTH)),
                    ]
                )
            )

        def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
            x = x + self.attn(self.ln_1(x), cos, sin)
            return x + self.mlp(self.ln_2(x))

    class Transformer(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.resblocks = nn.ModuleList([Block() for _ in range(LAYERS)])

    class Backbone(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.conv1 = nn.Conv2d(3, WIDTH, kernel_size=PATCH, stride=PATCH, bias=False)
            self.class_embedding = nn.Parameter(torch.empty(WIDTH))
            self.positional_embedding = nn.Parameter(torch.empty(grid * grid + 1, WIDTH))
            self.ln_pre = nn.LayerNorm(WIDTH, eps=1e-5)
            self.ln_post = nn.LayerNorm(WIDTH, eps=1e-5)
            self.transformer = Transformer()
            angles = rope_angles()
            self.register_buffer("cos", angles.cos(), persistent=False)
            self.register_buffer("sin", angles.sin(), persistent=False)

        def forward(self, images: torch.Tensor) -> torch.Tensor:
            batch = images.shape[0]
            x = self.conv1(images).permute(0, 2, 3, 1).reshape(batch, grid * grid, WIDTH)
            cls = self.class_embedding.view(1, 1, -1).expand(batch, -1, -1)
            x = torch.cat([cls, x], dim=1) + self.positional_embedding[None]
            x = self.ln_pre(x)
            cos: torch.Tensor = self.get_buffer("cos")
            sin: torch.Tensor = self.get_buffer("sin")
            for block in self.transformer.resblocks:
                x = block(x, cos, sin)
            return self.ln_post(x)[:, 1:].mean(dim=1)

    class CuReModel(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.backbone = Backbone()
            self.register_buffer("mu", torch.empty(WIDTH))
            self.register_buffer("W", torch.empty(WIDTH, SUBSPACE))
            self.head = nn.Linear(SUBSPACE, 2)

        def forward(self, images: torch.Tensor) -> torch.Tensor:
            features = self.backbone(images)
            mu: torch.Tensor = self.get_buffer("mu")
            w: torch.Tensor = self.get_buffer("W")
            return self.head((features - mu) @ w)

    model = CuReModel()
    model.load_state_dict(state, strict=True)
    model.requires_grad_(False)
    return model.eval()


class CuRe:
    """P(AI) from the CuRe detector (PE-Core L/14 with merged LoRA and a subspace head)."""

    meta: Final = PassMeta(
        id="cure",
        version="1",
        family=Family.VFM,
        license="Apache-2.0",
        min_memory_gb=4.0,
        inputs=frozenset({Input.PIXELS, Input.FILE_BYTES}),
    )

    def __init__(self, *, device: str | None = None) -> None:
        self._device = device
        self._model: Any = None

    def _loaded(self) -> torch.nn.Module:
        if self._model is None:
            device = get_device(self._device)
            state = merge_state(load_pickle(WEIGHTS[0]), load_pickle(WEIGHTS[1]))
            self._model = _build(state).to(device)
        model: torch.nn.Module = self._model
        return model

    def logits(self, image: LoadedImage) -> tuple[float, float]:
        import torch

        model = self._loaded()
        device = next(model.parameters()).device
        pixels = preprocess(np.asarray(image.rgb), png=image.format == "PNG")
        batch = torch.from_numpy(pixels).unsqueeze(0).to(device)  # pyright: ignore[reportUnknownMemberType]
        with torch.inference_mode():
            out = model(batch).float().cpu()[0]
        return float(out[0]), float(out[1])

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        real, fake = self.logits(image)
        margin = min(max(fake - real, -60.0), 60.0)
        score = 1.0 / (1.0 + math.exp(-margin))
        evidence = {"logit_margin": round(fake - real, 4), "png_reencoded": image.format == "PNG"}
        return self.meta.result(score, evidence=evidence)
