"""The DDA pass: preprocessing, the LoRA merge, the native-size forward and the pass contract."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import dda, registry
from mpaid.passes.base import Pass
from mpaid.weights import WeightFile

torch = pytest.importorskip("torch")
timm = pytest.importorskip("timm")

SMALL: str = "vit_small_patch14_dinov2"
"""A small DINOv2 ViT with the same layout as ViT-L/14, so tests stay fast."""


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


@pytest.mark.parametrize(
    ("width", "height", "side"),
    [(512, 700, 336), (901, 450, 336), (336, 336, 336), (256, 256, 252), (300, 401, 294),
     (335, 120, 112)],
)  # fmt: skip
def test_preprocessing_is_a_centre_crop_without_padding(width: int, height: int, side: int) -> None:
    assert dda.crop_side(width, height) == side
    transforms = pytest.importorskip("torchvision.transforms")
    upstream = transforms.Compose(
        [
            transforms.CenterCrop(side),
            transforms.ToTensor(),
            transforms.Normalize(mean=dda.MEAN.tolist(), std=dda.STD.tolist()),
        ]
    )
    image = _image(width, height)
    got = dda.preprocess(image.rgb)
    assert got.shape == (3, side, side)
    np.testing.assert_allclose(got, upstream(image.pil()).numpy(), atol=1e-5)


def _upstream_checkpoint(seed: int = 0) -> tuple[dict[str, object], Any]:
    """A random small DINOv2 in the upstream layout (LoRA unmerged), and the model it encodes."""
    torch.manual_seed(seed)
    base = timm.create_model(SMALL, pretrained=False, img_size=518, num_classes=0)
    model: dict[str, Any] = {"base_model.model.mask_token": torch.zeros(1, 384)}
    for key, value in base.state_dict().items():
        layer, _, param = key.rpartition(".")
        if layer.endswith(("attn.qkv", "attn.proj", "mlp.fc1", "mlp.fc2")):
            model[f"base_model.model.{layer}.original_layer.{param}"] = value
            if param == "weight":
                out_dim, in_dim = value.shape
                model[f"base_model.model.{layer}.lora.lora_A"] = torch.randn(dda.LORA_RANK, in_dim)
                model[f"base_model.model.{layer}.lora.lora_B"] = torch.randn(out_dim, dda.LORA_RANK)
        else:
            model[f"base_model.model.{key}"] = value
    model["base_model.fc.weight"] = torch.randn(1, 384)
    model["base_model.fc.bias"] = torch.randn(1)
    return {"model": model, "optimizer": {}, "total_steps": 1}, base


def test_lora_is_merged_into_the_linear_weights() -> None:
    checkpoint, _ = _upstream_checkpoint()
    model = checkpoint["model"]
    assert isinstance(model, dict)
    state = dda.merge_state(checkpoint)
    prefix = "base_model.model.blocks.0.attn.qkv"
    w0, a, b = (
        model[f"{prefix}.{k}"] for k in ("original_layer.weight", "lora.lora_A", "lora.lora_B")
    )
    x = torch.randn(5, w0.shape[1])
    lora_layer = x @ w0.T + (x @ a.T @ b.T) * (dda.LORA_ALPHA / dda.LORA_RANK)  # upstream forward
    torch.testing.assert_close(
        x @ state["blocks.0.attn.qkv.weight"].T, lora_layer, rtol=1e-4, atol=1e-4
    )
    assert "mask_token" not in state
    assert not any(".lora." in k or "original_layer" in k for k in state)
    assert state["head.weight"] is model["base_model.fc.weight"]
    assert state["pos_embed"].shape == (1, 1 + 37 * 37, 384)  # resized per input, not here


def test_the_positional_embedding_is_resized_as_dinov2_does() -> None:
    pos = torch.randn(1, 1 + 37 * 37, 8)
    resized = dda.resize_pos_embed(pos, 24)
    expected = torch.nn.functional.interpolate(
        pos[:, 1:].reshape(1, 37, 37, 8).permute(0, 3, 1, 2),
        scale_factor=((24 + 0.1) / 37, (24 + 0.1) / 37),
        mode="bicubic",
        antialias=False,
    )
    torch.testing.assert_close(resized[:, 1:], expected.permute(0, 2, 3, 1).reshape(1, 576, 8))
    torch.testing.assert_close(resized[:, :1], pos[:, :1])


@pytest.mark.parametrize("grid", [24, 18, 7])
def test_the_forward_runs_timm_at_the_inputs_own_grid(
    grid: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    """At any grid, ``forward`` is timm's ViT built for that size with the resized embedding."""
    checkpoint, _ = _upstream_checkpoint()
    state = dda.merge_state(checkpoint)
    pos = dda.resize_pos_embed(state["pos_embed"], grid)
    reference = timm.create_model(
        SMALL, pretrained=False, img_size=grid * dda.PATCH, num_classes=1, global_pool="token"
    )
    reference.load_state_dict({**state, "pos_embed": pos}, strict=True)
    reference.eval()
    monkeypatch.setattr(dda, "ARCHITECTURE", SMALL)
    model = dda.build_model(state)
    batch = torch.randn(2, 3, grid * dda.PATCH, grid * dda.PATCH)
    with torch.inference_mode():
        torch.testing.assert_close(dda.forward(model, batch, pos), reference(batch))


def test_unexpected_checkpoints_are_refused() -> None:
    with pytest.raises(ValueError, match="no 'model'"):
        dda.merge_state({"state_dict": {}})
    with pytest.raises(ValueError, match="unexpected key"):
        dda.merge_state({"model": {"backbone.weight": torch.zeros(1)}})


@pytest.fixture
def small_weights(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> WeightFile:
    """A random small checkpoint in the upstream layout, as a verified pickle weight file."""
    monkeypatch.setenv("MPAID_DATA_ROOT", str(tmp_path / "data"))
    monkeypatch.setattr(dda, "ARCHITECTURE", SMALL)
    checkpoint, _ = _upstream_checkpoint()
    source = tmp_path / "ckpt.pth"
    torch.save(checkpoint, source)
    data = source.read_bytes()
    weights = WeightFile("toy-dda", "https://example.org", "ckpt.pth",
                         hashlib.sha256(data).hexdigest(), len(data))  # fmt: skip
    weights.path.parent.mkdir(parents=True)
    weights.path.write_bytes(data)
    return weights


@pytest.mark.parametrize(("width", "height", "side"), [(400, 380, 336), (200, 260, 196)])
def test_the_pass_scores_and_explains(
    small_weights: WeightFile, width: int, height: int, side: int
) -> None:
    detector = dda.DDA(device="cpu", weights=small_weights)
    result = detector.run(_image(width, height))
    assert result.score is not None
    assert 0.0 <= result.score <= 1.0
    assert result.evidence["side"] == side


def test_tiny_images_abstain_without_loading_weights() -> None:
    result = dda.DDA(device="cpu").run(_image(400, dda.MIN_SIDE - 1))
    assert result.abstained


def test_it_is_registered_by_default() -> None:
    assert isinstance(registry.load_pass("dda"), Pass)
    assert "dda" in registry.DEFAULT
    assert registry.weights_of("dda") == dda.WEIGHTS
