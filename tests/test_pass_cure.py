"""The CuRe pass: preprocessing, the LoRA merge, the model against upstream, the pass contract."""

from __future__ import annotations

import importlib
import io
import sys
import types
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import cure, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
cv2 = pytest.importorskip("cv2")

VENDORED = Path(__file__).resolve().parents[1] / "third_party/cure/cure"


def _vendored(name: str) -> Any:
    """A module of the vendored upstream package, without its ``__init__`` (which needs
    albumentations)."""
    package = "mpaid_vendored_cure"
    if package not in sys.modules:
        module = types.ModuleType(package)
        module.__path__ = [str(VENDORED)]
        sys.modules[package] = module
    return importlib.import_module(f"{package}.{name}")


def _image(width: int, height: int, fmt: str = "PNG", seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format=fmt)
    return load_image(buffer.getvalue())


@pytest.mark.parametrize(("width", "height"), [(512, 700), (1000, 400), (390, 390), (64, 33)])
def test_preprocessing_follows_the_upstream_steps(width: int, height: int) -> None:
    rgb = _image(width, height).rgb
    got = cure.preprocess(rgb, png=False)
    assert got.shape == (3, cure.SIZE, cure.SIZE)
    assert got.dtype == np.float32
    assert got.min() >= -1.0
    assert got.max() <= 1.0
    # The same steps by hand: short side to 390, centre crop, 336, JPEG q70 on the array as is.
    scale = cure.RESIZE / min(height, width)
    h, w = round(height * scale), round(width * scale)
    resized = rgb if (h, w) == (height, width) else cv2.resize(rgb, (w, h), None, 0, 0, 2)
    top, left = (h - 390) // 2, (w - 390) // 2
    crop = cv2.resize(
        np.ascontiguousarray(resized[top : top + 390, left : left + 390]), (336, 336), None, 0, 0, 2
    )
    _, jpeg = cv2.imencode(".jpg", crop, (cv2.IMWRITE_JPEG_QUALITY, 70))
    want = (cv2.imdecode(jpeg, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0 - 0.5) / 0.5
    np.testing.assert_allclose(got, want.transpose(2, 0, 1), atol=1e-6)


def test_a_png_is_reencoded_first() -> None:
    rgb = _image(400, 400).rgb
    assert not np.array_equal(cure.preprocess(rgb, png=True), cure.preprocess(rgb, png=False))


def _small_checkpoints(
    width: int = 8, rank: int = 2, layers: int = 2
) -> tuple[dict[str, Any], dict[str, Any]]:
    g = torch.Generator().manual_seed(0)
    backbone: dict[str, Any] = {
        "visual.conv1.weight": torch.randn(width, 3, 2, 2, generator=g),
        "visual.proj": torch.randn(width, 4, generator=g),
        "visual.attn_pool.probe": torch.randn(1, 1, width, generator=g),
        "text.token_embedding.weight": torch.randn(5, width, generator=g),
    }
    adapter: dict[str, Any] = {"mu": torch.randn(width, generator=g), "head.bias": torch.zeros(2)}
    for layer in range(layers):
        prefix = f"transformer.resblocks.{layer}.attn."
        backbone[f"visual.{prefix}in_proj_weight"] = torch.randn(3 * width, width, generator=g)
        for part in ("q", "v"):
            adapter[f"backbone.{prefix}lora_A_{part}"] = torch.randn(rank, width, generator=g)
            adapter[f"backbone.{prefix}lora_B_{part}"] = torch.randn(width, rank, generator=g)
    return adapter, backbone


def test_the_lora_is_merged_into_the_query_and_value_rows() -> None:
    adapter, backbone = _small_checkpoints()
    state = cure.merge_state(adapter, backbone)
    assert not any(
        "lora" in k or "attn_pool" in k or k.endswith("proj") for k in state if "in_proj" not in k
    )
    assert "backbone.conv1.weight" in state
    assert "mu" in state
    assert not any(k.startswith("text") for k in state)
    prefix = "transformer.resblocks.1.attn."
    original = backbone[f"visual.{prefix}in_proj_weight"]
    merged = state[f"backbone.{prefix}in_proj_weight"]
    x = torch.randn(3, 8)
    for part, rows in (("q", slice(0, 8)), ("v", slice(16, 24))):
        a, b = (
            adapter[f"backbone.{prefix}lora_A_{part}"],
            adapter[f"backbone.{prefix}lora_B_{part}"],
        )
        want = x @ original[rows].T + 2.0 * (x @ a.T) @ b.T
        torch.testing.assert_close(x @ merged[rows].T, want, rtol=1e-5, atol=1e-5)
    torch.testing.assert_close(merged[8:16], original[8:16])


def test_an_adapter_that_overrides_the_backbone_or_lacks_a_lora_half_is_refused() -> None:
    adapter, backbone = _small_checkpoints()
    with pytest.raises(ValueError, match="overrides"):
        cure.merge_state({**adapter, "backbone.conv1.weight": torch.zeros(1)}, backbone)
    del adapter["backbone.transformer.resblocks.0.attn.lora_A_q"]
    with pytest.raises(ValueError, match="incomplete LoRA"):
        cure.merge_state(adapter, backbone)


@pytest.mark.slow
def test_the_model_matches_upstream_on_random_weights() -> None:
    """Full size (about 1.2 GB per model in fp32): the vendored model with its LoRA unmerged."""
    upstream = _vendored("model").CuRe().float().eval()
    g = torch.Generator().manual_seed(0)
    state = {k: torch.randn(v.shape, generator=g) * 0.02 for k, v in upstream.state_dict().items()}
    for key in state:
        if key.endswith(("ln_1.weight", "ln_2.weight", "ln_pre.weight", "ln_post.weight")):
            state[key] = torch.ones_like(state[key])
    upstream.load_state_dict(state)
    adapter = {k: v for k, v in state.items() if "lora_" in k or not k.startswith("backbone.")}
    backbone = {"visual." + k[9:]: v for k, v in state.items() if k not in adapter}
    port = cure._build(cure.merge_state(adapter, backbone))
    images = torch.randn(2, 3, 336, 336, generator=g)
    with torch.inference_mode():
        torch.testing.assert_close(port(images), upstream(images), rtol=1e-4, atol=1e-4)


class _Fixed(torch.nn.Module):
    def __init__(self, real: float, fake: float) -> None:
        super().__init__()
        self.anchor = torch.nn.Parameter(torch.zeros(1))
        self.logits = torch.tensor([[real, fake]])
        self.seen: list[Any] = []

    def forward(self, images: Any) -> Any:
        self.seen.append(images)
        return self.logits


def test_the_pass_scores_the_softmax_of_the_fake_logit() -> None:
    p = cure.CuRe(device="cpu")
    assert isinstance(p, Pass)
    model = _Fixed(0.5, 2.0)
    p._model = model
    result = p.run(_image(100, 80, fmt="JPEG"))
    assert result.score == pytest.approx(float(torch.tensor([0.5, 2.0]).softmax(0)[1]))
    assert result.evidence == {"logit_margin": 1.5, "png_reencoded": False}
    assert tuple(model.seen[0].shape) == (1, 3, 336, 336)
    assert p.run(_image(100, 80, fmt="PNG")).evidence["png_reencoded"] is True


def test_a_tiny_image_abstains() -> None:
    result = cure.CuRe(device="cpu").run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_weights() -> None:
    assert registry.weights_of("cure") == cure.WEIGHTS
    assert [w.filename for w in cure.WEIGHTS] == ["cure_adapter.pt", "PE-Core-L14-336.pt"]
