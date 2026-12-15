"""OmniAID (Guo et al., ICML 2026), the CLIP v2 checkpoint, run as published.

A CLIP ViT-L/14 at 336 px whose attention projections carry a mixture of rank-1 experts: five
semantic experts (human, animal, object, scene, anime), of which a router picks two per image, and
one artifact expert, trained on VAE-reconstructed real images, that is always on. The router reads
the frozen CLIP tower's pooled output. A linear head on the expert tower's class token gives two
logits; P(AI) is the softmax of the second. Trained on Mirage-Train, the authors' dataset of recent
generators. Checklist rank 16, issue #27.

Upstream: github.com/yunncheng/OmniAID (MIT, commit 5217acb); its self-contained inference model
is ``reward/omniaid.py``, vendored in ``third_party/omniaid/`` for the equivalence check. Weights:
``ckpt/checkpoint_omniaid_v2.pth`` of Hugging Face ``Yunncheng/OmniAID`` (MIT, revision 279cae7), a
pickle with both towers, the experts, the router and the head, loaded with ``weights_only=True``
after its SHA-256 check.

The network here is the same computation written out: for one image, each expert projection
``W x + sum_e g_e U_e diag(S_e) V_e x + b`` is evaluated as one linear layer with the gated experts
added to ``W`` (exact up to rounding). Preprocessing is upstream's evaluation transform: a resize to
336 x 336 without keeping the aspect ratio (Pillow, bilinear) and CLIP's normalization.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "omniaid-v2"
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        "https://huggingface.co/Yunncheng/OmniAID/resolve/279cae7398ac6636f46fc4668f755f11210b36bf"
        "/ckpt/checkpoint_omniaid_v2.pth",
        "checkpoint_omniaid_v2.pth",
        sha256="919338928cab88cef1e6e4b85777749c74bdff6a1796fcd7e43a91422327f906",
        size=3_241_518_989,
    ),
)
SIZE: Final = 336
HEADS: Final = 16
EXPERTS: Final = 6
"""Five semantic experts, then the artifact expert."""
TOP_K: Final = 2
EPS: Final = 1e-5
MIN_SIDE: Final = 16
"""Below this short side there is too little image to judge: the pass abstains."""
MEAN: Final = np.array([0.48145466, 0.4578275, 0.40821073], dtype=np.float32)
STD: Final = np.array([0.26862954, 0.26130258, 0.27577711], dtype=np.float32)
PROJECTIONS: Final = ("q_proj", "k_proj", "v_proj", "out_proj")


def preprocess(rgb: NDArray[np.uint8]) -> NDArray[np.float32]:
    """Upstream's evaluation transform: ``(1, 3, 336, 336)``, CLIP-normalized."""
    resized = Image.fromarray(rgb).resize((SIZE, SIZE), Image.Resampling.BILINEAR)
    pixels = (np.asarray(resized, dtype=np.float32) / 255.0 - MEAN) / STD
    return pixels.transpose(2, 0, 1)[None].copy()


class Network:
    """OmniAID's two towers, router and head as tensors, with a functional forward pass."""

    def __init__(
        self, state: Mapping[str, torch.Tensor], device: torch.device, *, heads: int = HEADS
    ) -> None:
        self.weights = {
            key.removeprefix("module."): value.to(device) for key, value in state.items()
        }
        self.heads = heads
        self.layers = sum(
            1 for key in self.weights if key.endswith(".self_attn.q_proj.weight_main")
        )
        self.patch = int(self.weights["embeddings.patch_embedding.weight"].shape[-1])

    def _w(self, key: str) -> torch.Tensor:
        return self.weights[key]

    def _layer_norm(self, x: torch.Tensor, prefix: str) -> torch.Tensor:
        import torch.nn.functional as F

        weight, bias = self._w(f"{prefix}.weight"), self._w(f"{prefix}.bias")
        return F.layer_norm(x, (x.shape[-1],), weight, bias, EPS)

    def _embed(self, pixels: torch.Tensor, prefix: str) -> torch.Tensor:
        import torch
        import torch.nn.functional as F

        patches = F.conv2d(pixels, self._w(f"{prefix}.patch_embedding.weight"), stride=self.patch)
        tokens = patches.flatten(2).transpose(1, 2)
        cls = self._w(f"{prefix}.class_embedding").expand(tokens.shape[0], 1, -1)
        return torch.cat([cls, tokens], 1) + self._w(f"{prefix}.position_embedding.weight")

    def _encode(
        self, x: torch.Tensor, layer: str, projection: Mapping[str, torch.Tensor] | None = None
    ) -> torch.Tensor:
        """The CLIP blocks; ``projection`` maps ``"<i>.<name>"`` to an expert-merged weight."""
        import torch
        import torch.nn.functional as F

        for i in range(self.layers):
            prefix = f"{layer}.{i}"
            weight = {
                name: projection[f"{i}.{name}"]
                if projection is not None
                else self._w(f"{prefix}.self_attn.{name}.weight")
                for name in PROJECTIONS
            }
            h = self._layer_norm(x, f"{prefix}.layer_norm1")
            batch, length, width = h.shape
            q, k, v = (
                F.linear(h, weight[name], self._w(f"{prefix}.self_attn.{name}.bias"))
                .view(batch, length, self.heads, width // self.heads)
                .transpose(1, 2)
                for name in PROJECTIONS[:3]
            )
            attended = F.scaled_dot_product_attention(q, k, v)
            attended = attended.transpose(1, 2).reshape(batch, length, width)
            out_bias = self._w(f"{prefix}.self_attn.out_proj.bias")
            x = x + F.linear(attended, weight["out_proj"], out_bias)
            h = self._layer_norm(x, f"{prefix}.layer_norm2")
            h = F.linear(h, self._w(f"{prefix}.mlp.fc1.weight"), self._w(f"{prefix}.mlp.fc1.bias"))
            h = h * torch.sigmoid(1.702 * h)
            x = x + F.linear(
                h, self._w(f"{prefix}.mlp.fc2.weight"), self._w(f"{prefix}.mlp.fc2.bias")
            )
        return x

    def gates(self, pixels: torch.Tensor) -> tuple[list[int], list[float]]:
        """The router's two semantic experts and their gates, then the artifact expert at 1."""
        import torch
        import torch.nn.functional as F

        tower = "feature_extractor"
        x = self._layer_norm(self._embed(pixels, f"{tower}.embeddings"), f"{tower}.pre_layrnorm")
        x = self._encode(x, f"{tower}.encoder.layers")
        pooled = self._layer_norm(x[:, 0], f"{tower}.post_layernorm")
        hidden = F.relu(
            F.linear(
                pooled,
                self._w("gating_network.network.0.weight"),
                self._w("gating_network.network.0.bias"),
            )
        )
        logits = F.linear(
            hidden,
            self._w("gating_network.network.2.weight"),
            self._w("gating_network.network.2.bias"),
        )
        top, indices = torch.topk(logits[0], TOP_K)
        gates = torch.softmax(top, -1)
        chosen = [int(i) for i in indices.cpu().unbind()]
        weights = [float(g) for g in gates.float().cpu().unbind()]
        return [*chosen, EXPERTS - 1], [*weights, 1.0]

    def merged(self, experts: list[int], gates: list[float]) -> dict[str, torch.Tensor]:
        """Each expert projection's main weight plus its chosen experts, gated."""
        out: dict[str, torch.Tensor] = {}
        for i in range(self.layers):
            for name in PROJECTIONS:
                prefix = f"encoder_layers.{i}.self_attn.{name}"
                weight = self._w(f"{prefix}.weight_main").clone()
                for expert, gate in zip(experts, gates, strict=True):
                    u = self._w(f"{prefix}.U_experts.{expert}")
                    s = self._w(f"{prefix}.S_experts.{expert}")
                    v = self._w(f"{prefix}.V_experts.{expert}")
                    weight += gate * (u * s) @ v
                out[f"{i}.{name}"] = weight
        return out

    def __call__(self, pixels: torch.Tensor) -> tuple[float, list[int], list[float]]:
        """P(AI), the experts used and their gates, for one preprocessed image."""
        import torch
        import torch.nn.functional as F

        with torch.inference_mode():
            experts, gates = self.gates(pixels)
            x = self._layer_norm(self._embed(pixels, "embeddings"), "ln_pre")
            x = self._encode(x, "encoder_layers", self.merged(experts, gates))
            pooled = self._layer_norm(x[:, 0], "ln_post")
            logits = F.linear(pooled, self._w("head.weight"), self._w("head.bias"))
            probability = float(torch.softmax(logits.float(), -1)[0, 1])
        return probability, experts, gates


def model_state(checkpoint: Mapping[str, object]) -> dict[str, torch.Tensor]:
    """The tensors of the checkpoint's ``model`` entry, without its optimizer state."""
    import torch

    state = checkpoint.get("model", checkpoint)
    if not isinstance(state, Mapping):
        raise TypeError("OmniAID checkpoint has no model state")
    out: dict[str, torch.Tensor] = {}
    for key, value in state.items():  # pyright: ignore[reportUnknownVariableType]
        if isinstance(value, torch.Tensor):
            out[str(key).removeprefix("module.")] = value  # pyright: ignore[reportUnknownArgumentType]
    return out


SEMANTIC: Final = ("human", "animal", "object", "scene", "anime")


class OmniAID:
    """P(AI) from OmniAID v2 (CLIP), with the experts the router chose."""

    meta: Final = PassMeta(
        id="omniaid",
        version="1",
        family=Family.VFM,
        license="MIT (code and weights)",
        min_memory_gb=4.0,
    )

    def __init__(self, *, device: str | None = None, weights: WeightFile = WEIGHTS[0]) -> None:
        self._device = device
        self._weights = weights
        self._network: Network | None = None

    def _loaded(self) -> Network:
        if self._network is None:
            import torch

            device = torch.device(get_device(self._device))
            self._network = Network(model_state(load_pickle(self._weights)), device)
        return self._network

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        import torch

        network = self._loaded()
        device = next(iter(network.weights.values())).device
        pixels = torch.from_numpy(preprocess(image.rgb)).to(device)  # pyright: ignore[reportUnknownMemberType]
        score, experts, gates = network(pixels)
        return self.meta.result(
            score,
            evidence={
                "experts": {
                    SEMANTIC[e]: round(g, 4) for e, g in zip(experts[:TOP_K], gates, strict=False)
                },
            },
        )
