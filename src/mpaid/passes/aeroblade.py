"""Autoencoder distance in the style of AEROBLADE (Ricker, Lukovnikov and Fischer, CVPR 2024).

Zero-shot: no detector was trained. An image made by a latent-diffusion model has already been
through its generator's autoencoder, so encoding and decoding it again changes it little. The
pass reconstructs a native-resolution centre crop with each autoencoder of a bank, measures the
LPIPS distance between the crop and each reconstruction on VGG-16's second layer (the paper's
choice), and keeps the smallest: a small distance means generated. Checklist rank 19, issue #29.

AEROBLADE's repository has no license, so nothing is copied from it: the autoencoders and the
LPIPS layer are written here with ``torch.nn.functional`` and load the published safetensors.
``scripts/aeroblade_checks.py reference`` compares them with diffusers and the ``lpips`` package.

The bank replaces the paper's SD1, SD2 and Kandinsky 2.1 autoencoders with the ones MPAID's
generators use: SD 1.x, SD 2.x (the same bytes as ``sd-vae-ft-mse``), SDXL, FLUX.1 and FLUX.2.
The crop side was chosen on ``calib`` (``EXPERIMENTS.md``, issue #29).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Final

import numpy as np
from numpy.typing import NDArray

from mpaid.device import get_device
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle, load_safetensors

if TYPE_CHECKING:
    import torch

    Weights = Mapping[str, torch.Tensor]


def _hf(model_id: str, repo: str, revision: str, path: str, sha256: str, size: int) -> WeightFile:
    """A file in a subfolder of a Hugging Face repository, stored under its plain name."""
    url = f"https://huggingface.co/{repo}/resolve/{revision}/{path}"
    return WeightFile(model_id, url, path.rsplit("/", 1)[-1], sha256, size)


_VAE: Final = "diffusion_pytorch_model.safetensors"

BANK: Final[Mapping[str, WeightFile]] = {
    "sd1": _hf(
        "sd1-vae-kl-f8",
        "stable-diffusion-v1-5/stable-diffusion-v1-5",
        "451f4fe16113bff5a5d2269ed5ad43b0592e9a14",
        f"vae/{_VAE}",
        "a2b5134f4dbc140d9c11f11cba3233099e00af40f262f136c691fb7d38d2194c",
        334_643_276,
    ),
    "sd2": _hf(
        "sd-vae-ft-mse",
        "stabilityai/sd-vae-ft-mse",
        "31f26fdeee1355a5c34592e401dd41e45d25a493",
        _VAE,
        "a1d993488569e928462932c8c38a0760b874d166399b14414135bd9c42df5815",
        334_643_276,
    ),
    "sdxl": _hf(
        "sdxl-vae",
        "stabilityai/sdxl-vae",
        "6f5909a7e596173e25d4e97b07fd19cdf9611c76",
        _VAE,
        "1598f3d24932bcfe6634e8b618ea1e30ab1d57f5aad13a6d2de446d2199f2341",
        334_643_268,
    ),
    "flux1": _hf(
        "flux1-vae",
        "Tongyi-MAI/Z-Image-Turbo",
        "f332072aa78be7aecdf3ee76d5c247082da564a6",
        f"vae/{_VAE}",
        "f5b59a26851551b67ae1fe58d32e76486e1e812def4696a4bea97f16604d40a3",
        167_666_902,
    ),
    "flux2": _hf(
        "flux2-vae",
        "black-forest-labs/FLUX.2-klein-4B",
        "e7b7dc27f91deacad38e78976d1f2b499d76a294",
        f"vae/{_VAE}",
        "ca70d2202afe6415bdbcb8793ba8cd99fd159cfe6192381504d6c4d3036e0f04",
        168_120_878,
    ),
}
"""The autoencoders, by short name."""

VGG: Final = WeightFile.hugging_face(
    "vgg16-tv-in1k",
    "timm/vgg16.tv_in1k",
    "b8d8aa2dd860af9233c8c67385a8097fd6c35d3f",
    "model.safetensors",
    sha256="57b026918159a6bf9faf8405c3a551903768e7138989d9c6224a14227203fad8",
    size=553_432_986,
)
LPIPS: Final = WeightFile(
    "lpips-vgg-v0.1",
    "https://raw.githubusercontent.com/richzhang/PerceptualSimilarity/"
    "082bb24f84c091ea94de2867d34c4544f68e0963/lpips/weights/v0.1/vgg.pth",
    "vgg.pth",
    "a78928a0af1e5f0fcb1f3b9e8f8c3a2a5a3de244d830ad5c1feddc79b8432868",
    7_289,
)
WEIGHTS: Final = (*BANK.values(), VGG, LPIPS)

SIDE: Final = 256
"""Largest side of the centre crop, chosen on ``calib`` between 256 and 512."""
GRID: Final = 8
MIN_SIDE: Final = 64
SCALE: Final = 0.02
"""P(AI) = 1 / (1 + d / SCALE): a fixed decreasing map of the distance d."""

_SHIFT: Final = (-0.030, -0.088, -0.188)
_STD: Final = (0.458, 0.448, 0.450)
"""LPIPS's input scaling, for images in [-1, 1]."""
_EPS: Final = 1e-6
_RENAMED: Final = {
    ".query.": ".to_q.",
    ".key.": ".to_k.",
    ".value.": ".to_v.",
    ".proj_attn.": ".to_out.0.",
}
"""Older diffusers names of the attention layers."""


def crop(rgb: NDArray[np.uint8], side: int = SIDE) -> NDArray[np.float32]:
    """The centre square, at native resolution, as ``(3, s, s)`` values in [-1, 1].

    Its side is ``min(side, short side)`` rounded down to a multiple of 8.
    """
    height, width = rgb.shape[:2]
    size = min(side, height, width) // GRID * GRID
    top, left = (height - size) // 2, (width - size) // 2
    window = rgb[top : top + size, left : left + size]
    return (window.astype(np.float32) / 127.5 - 1.0).transpose(2, 0, 1).copy()


def autoencoder_state(state: Mapping[str, torch.Tensor]) -> dict[str, torch.Tensor]:
    """A diffusers autoencoder's tensors under current names, in float32.

    Older checkpoints name the attention layers ``query``/``key``/``value``/``proj_attn`` and
    may store them as 1x1 convolutions; FLUX.2's latent batch norm (``bn.*``) only matters to the
    diffusion pipeline, since it cancels out in a reconstruction, and is dropped.
    """
    out: dict[str, torch.Tensor] = {}
    for key, value in state.items():
        if key.startswith("bn."):
            continue
        if ".attentions." in key:
            for old, new in _RENAMED.items():
                key = key.replace(old, new)
            if value.ndim == 4:
                value = value[:, :, 0, 0]
        out[key] = value.float()
    return out


def _conv(x: torch.Tensor, w: Weights, name: str, **kwargs: int) -> torch.Tensor:
    import torch.nn.functional as F

    return F.conv2d(x, w[f"{name}.weight"], w[f"{name}.bias"], **kwargs)


def _norm(x: torch.Tensor, w: Weights, name: str) -> torch.Tensor:
    import torch.nn.functional as F

    return F.silu(F.group_norm(x, 32, w[f"{name}.weight"], w[f"{name}.bias"], eps=_EPS))


def _resnet(x: torch.Tensor, w: Weights, prefix: str) -> torch.Tensor:
    h = _conv(_norm(x, w, f"{prefix}norm1"), w, f"{prefix}conv1", padding=1)
    h = _conv(_norm(h, w, f"{prefix}norm2"), w, f"{prefix}conv2", padding=1)
    if f"{prefix}conv_shortcut.weight" in w:
        x = _conv(x, w, f"{prefix}conv_shortcut")
    return x + h


def _attention(x: torch.Tensor, w: Weights, prefix: str) -> torch.Tensor:
    import torch.nn.functional as F

    batch, channels, height, width = x.shape
    h = F.group_norm(x, 32, w[f"{prefix}group_norm.weight"], w[f"{prefix}group_norm.bias"], _EPS)
    h = h.reshape(batch, channels, height * width).transpose(1, 2)
    q, k, v = (F.linear(h, w[f"{prefix}to_{n}.weight"], w[f"{prefix}to_{n}.bias"]) for n in "qkv")
    out = F.scaled_dot_product_attention(q[:, None], k[:, None], v[:, None])[:, 0]
    out = F.linear(out, w[f"{prefix}to_out.0.weight"], w[f"{prefix}to_out.0.bias"])
    return x + out.transpose(1, 2).reshape(batch, channels, height, width)


def _mid(x: torch.Tensor, w: Weights, prefix: str) -> torch.Tensor:
    x = _resnet(x, w, f"{prefix}resnets.0.")
    if f"{prefix}attentions.0.to_q.weight" in w:
        x = _attention(x, w, f"{prefix}attentions.0.")
    return _resnet(x, w, f"{prefix}resnets.1.")


def _count(w: Weights, prefix: str, suffix: str) -> int:
    n = 0
    while f"{prefix}{n}{suffix}" in w:
        n += 1
    return n


def reconstruct(x: torch.Tensor, w: Weights) -> torch.Tensor:
    """Encode ``x`` (in [-1, 1]), take the posterior mean, decode, clamp to [-1, 1]."""
    import torch.nn.functional as F

    h = _conv(x, w, "encoder.conv_in", padding=1)
    for i in range(_count(w, "encoder.down_blocks.", ".resnets.0.conv1.weight")):
        block = f"encoder.down_blocks.{i}."
        for j in range(_count(w, f"{block}resnets.", ".conv1.weight")):
            h = _resnet(h, w, f"{block}resnets.{j}.")
        if f"{block}downsamplers.0.conv.weight" in w:
            h = _conv(F.pad(h, (0, 1, 0, 1)), w, f"{block}downsamplers.0.conv", stride=2)
    h = _mid(h, w, "encoder.mid_block.")
    h = _conv(_norm(h, w, "encoder.conv_norm_out"), w, "encoder.conv_out", padding=1)
    if "quant_conv.weight" in w:
        h = _conv(h, w, "quant_conv")
    z = h[:, : h.shape[1] // 2]
    if "post_quant_conv.weight" in w:
        z = _conv(z, w, "post_quant_conv")
    h = _mid(_conv(z, w, "decoder.conv_in", padding=1), w, "decoder.mid_block.")
    for i in range(_count(w, "decoder.up_blocks.", ".resnets.0.conv1.weight")):
        block = f"decoder.up_blocks.{i}."
        for j in range(_count(w, f"{block}resnets.", ".conv1.weight")):
            h = _resnet(h, w, f"{block}resnets.{j}.")
        if f"{block}upsamplers.0.conv.weight" in w:
            h = F.interpolate(h, scale_factor=2.0, mode="nearest")
            h = _conv(h, w, f"{block}upsamplers.0.conv", padding=1)
    h = _conv(_norm(h, w, "decoder.conv_norm_out"), w, "decoder.conv_out", padding=1)
    return h.clamp(-1.0, 1.0)


def lpips_state(
    vgg: Mapping[str, torch.Tensor], lin: Mapping[str, object]
) -> dict[str, torch.Tensor]:
    """VGG-16's first four convolutions and LPIPS's weights for the second layer, in float32."""
    import torch

    out = {
        f"features.{i}.{part}": vgg[f"features.{i}.{part}"].float()
        for i in (0, 2, 5, 7)
        for part in ("weight", "bias")
    }
    weight = lin["lin1.model.1.weight"]
    if not isinstance(weight, torch.Tensor) or tuple(weight.shape) != (1, 128, 1, 1):
        raise ValueError("LPIPS weights: lin1.model.1.weight is not a (1, 128, 1, 1) tensor")
    out["lin1"] = weight.float()
    out["shift"] = torch.tensor(_SHIFT).view(1, 3, 1, 1)
    out["std"] = torch.tensor(_STD).view(1, 3, 1, 1)
    return out


def _relu2_2(x: torch.Tensor, w: Weights) -> torch.Tensor:
    import torch.nn.functional as F

    h = (x - w["shift"]) / w["std"]
    h = F.relu(_conv(h, w, "features.0", padding=1))
    h = F.relu(_conv(h, w, "features.2", padding=1))
    h = F.max_pool2d(h, 2)
    h = F.relu(_conv(h, w, "features.5", padding=1))
    h = F.relu(_conv(h, w, "features.7", padding=1))
    return h / (h.pow(2).sum(dim=1, keepdim=True).sqrt() + 1e-10)


def lpips2(a: torch.Tensor, b: torch.Tensor, w: Weights) -> torch.Tensor:
    """LPIPS v0.1 (VGG), second layer only, averaged over the image: one value per image."""
    import torch.nn.functional as F

    diff = (_relu2_2(a, w) - _relu2_2(b, w)).pow(2)
    return F.conv2d(diff, w["lin1"]).mean(dim=(1, 2, 3))


def probability(distance: float) -> float:
    """P(AI) from the smallest distance: 1 / (1 + d / SCALE)."""
    return 1.0 / (1.0 + max(distance, 0.0) / SCALE)


class Aeroblade:
    """The smallest LPIPS distance between the image and its reconstruction by an autoencoder."""

    meta: Final = PassMeta(
        id="aeroblade",
        version="1",
        family=Family.ZERO_SHOT,
        license="MIT and Apache-2.0 autoencoders; SD 1.x autoencoder CreativeML OpenRAIL-M",
        min_memory_gb=4.0,
    )

    def __init__(self, *, device: str | None = None) -> None:
        self._device = device
        self._bank: dict[str, dict[str, torch.Tensor]] | None = None
        self._lpips: dict[str, torch.Tensor] | None = None

    def _loaded(self) -> tuple[dict[str, dict[str, torch.Tensor]], dict[str, torch.Tensor]]:
        if self._bank is None or self._lpips is None:
            device = get_device(self._device)
            self._bank = {
                name: {k: v.to(device) for k, v in autoencoder_state(load_safetensors(f)).items()}
                for name, f in BANK.items()
            }
            state = lpips_state(load_safetensors(VGG), load_pickle(LPIPS))
            self._lpips = {k: v.to(device) for k, v in state.items()}
        return self._bank, self._lpips

    def distances(self, image: LoadedImage, side: int = SIDE) -> dict[str, float]:
        """The LPIPS distance to each autoencoder's reconstruction of the centre crop."""
        import torch

        bank, lp = self._loaded()
        device = lp["lin1"].device
        x = torch.from_numpy(crop(image.rgb, side)[None]).to(device)  # pyright: ignore[reportUnknownMemberType]
        out: dict[str, float] = {}
        with torch.inference_mode():
            for name, w in bank.items():
                out[name] = float(lpips2(x, reconstruct(x, w), lp).cpu()[0])
        return out

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        distances = self.distances(image)
        closest = min(distances, key=lambda name: distances[name])
        return self.meta.result(
            probability(distances[closest]),
            evidence={
                "closest": closest,
                "distances": {k: round(v, 6) for k, v in distances.items()},
                "crop": min(SIDE, image.width, image.height) // GRID * GRID,
            },
        )
