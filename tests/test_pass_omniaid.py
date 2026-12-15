"""The OmniAID pass: preprocessing, the network against upstream's model, loading, the contract."""

from __future__ import annotations

import importlib.util
import io
import types
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import omniaid, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

UPSTREAM = Path(__file__).parents[1] / "third_party" / "omniaid" / "omniaid" / "model.py"


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _upstream(monkeypatch: pytest.MonkeyPatch) -> Any:
    """Upstream's model on a tiny random CLIP, with random experts and router."""
    vision = transformers.CLIPVisionConfig(
        hidden_size=32,
        intermediate_size=64,
        num_hidden_layers=2,
        num_attention_heads=4,
        image_size=28,
        patch_size=14,
        hidden_act="quick_gelu",
        projection_dim=16,
    )
    config = transformers.CLIPConfig(vision_config=vision.to_dict())
    monkeypatch.setattr(
        transformers.CLIPModel,
        "from_pretrained",
        classmethod(lambda cls, *a, **k: transformers.CLIPModel(config)),
    )
    spec = importlib.util.spec_from_file_location("omniaid_upstream", UPSTREAM)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    torch.manual_seed(0)
    net = module.OmniAID(
        types.SimpleNamespace(
            CLIP_path="unused",
            num_experts=6,
            rank_per_expert=1,
            moe_top_k=2,
            moe_router_hidden_dim=8,
            is_hybrid=True,
        )
    )
    with torch.no_grad():
        for name, value in net.named_parameters():
            if "_experts" in name or name.startswith(("gating_network", "head")):
                value.normal_(0, 0.5)
    return net.eval()


def test_preprocessing_squashes_to_336_with_clip_normalization() -> None:
    rgb = _image(500, 200).rgb
    pixels = omniaid.preprocess(rgb)
    assert pixels.shape == (1, 3, 336, 336)
    resized = np.asarray(Image.fromarray(rgb).resize((336, 336), Image.Resampling.BILINEAR))
    want = (resized[10, 20] / 255.0 - omniaid.MEAN) / omniaid.STD
    np.testing.assert_allclose(pixels[0, :, 10, 20], want, atol=1e-6)


def test_the_network_matches_upstreams_model(monkeypatch: pytest.MonkeyPatch) -> None:
    net = _upstream(monkeypatch)
    state = omniaid.model_state({"model": net.state_dict(), "args": None})
    mine = omniaid.Network(state, torch.device("cpu"), heads=4)
    assert mine.layers == 2
    for seed in range(4):
        pixels = torch.randn(1, 3, 28, 28, generator=torch.Generator().manual_seed(seed))
        with torch.no_grad():
            want = float(net(pixels)[0])
        score, experts, gates = mine(pixels)
        assert score == pytest.approx(want, abs=1e-5)
        assert len(set(experts[:2])) == 2
        assert max(experts[:2]) < 5
        assert experts[2] == 5
        assert sum(gates[:2]) == pytest.approx(1.0)
        assert gates[2] == 1.0


def test_the_checkpoint_state_drops_everything_but_tensors() -> None:
    state = omniaid.model_state(
        {"model": {"module.head.bias": torch.zeros(2), "note": "x"}, "optimizer": {}}
    )
    assert list(state) == ["head.bias"]
    with pytest.raises(TypeError):
        omniaid.model_state({"model": 3})


def test_tiny_images_abstain_without_loading_weights() -> None:
    result = omniaid.OmniAID(device="cpu").run(_image(omniaid.MIN_SIDE - 1, 400))
    assert result.score is None
    assert result.abstained


def test_it_is_registered() -> None:
    assert isinstance(omniaid.OmniAID(), Pass)
    assert registry.weights_of("omniaid") == omniaid.WEIGHTS
