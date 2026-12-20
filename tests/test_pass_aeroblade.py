"""The autoencoder-distance pass: the crop, the autoencoder, LPIPS, the score, the contract."""

from __future__ import annotations

import io
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import aeroblade, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _conv(state: dict[str, Any], name: str, out: int, inp: int, k: int = 3) -> None:
    state[f"{name}.weight"] = 0.05 * torch.randn(out, inp, k, k)
    state[f"{name}.bias"] = 0.01 * torch.randn(out)


def _norm(state: dict[str, Any], name: str, channels: int) -> None:
    state[f"{name}.weight"] = torch.ones(channels)
    state[f"{name}.bias"] = torch.zeros(channels)


def _resnet(state: dict[str, Any], prefix: str, inp: int, out: int) -> None:
    _norm(state, f"{prefix}norm1", inp)
    _conv(state, f"{prefix}conv1", out, inp)
    _norm(state, f"{prefix}norm2", out)
    _conv(state, f"{prefix}conv2", out, out)
    if inp != out:
        _conv(state, f"{prefix}conv_shortcut", out, inp, 1)


def _mid(state: dict[str, Any], prefix: str, channels: int, old_names: bool) -> None:
    _resnet(state, f"{prefix}resnets.0.", channels, channels)
    _resnet(state, f"{prefix}resnets.1.", channels, channels)
    attention = f"{prefix}attentions.0."
    _norm(state, f"{attention}group_norm", channels)
    names = (
        ("query", "key", "value", "proj_attn")
        if old_names
        else ("to_q", "to_k", "to_v", "to_out.0")
    )
    for name in names:
        shape = (channels, channels, 1, 1) if old_names else (channels, channels)
        state[f"{attention}{name}.weight"] = 0.05 * torch.randn(*shape)
        state[f"{attention}{name}.bias"] = torch.zeros(channels)


def _autoencoder(latent: int = 4, *, quant: bool = True, old_names: bool = False) -> dict[str, Any]:
    """A two-level autoencoder in diffusers' layout, with random weights."""
    torch.manual_seed(0)
    channels = (32, 64)
    state: dict[str, Any] = {}
    _conv(state, "encoder.conv_in", 32, 3)
    previous = 32
    for i, c in enumerate(channels):
        for j in range(2):
            _resnet(state, f"encoder.down_blocks.{i}.resnets.{j}.", previous if j == 0 else c, c)
        previous = c
        if i < len(channels) - 1:
            _conv(state, f"encoder.down_blocks.{i}.downsamplers.0.conv", c, c)
    _mid(state, "encoder.mid_block.", 64, old_names)
    _norm(state, "encoder.conv_norm_out", 64)
    _conv(state, "encoder.conv_out", 2 * latent, 64)
    if quant:
        _conv(state, "quant_conv", 2 * latent, 2 * latent, 1)
        _conv(state, "post_quant_conv", latent, latent, 1)
    _conv(state, "decoder.conv_in", 64, latent)
    _mid(state, "decoder.mid_block.", 64, old_names)
    previous = 64
    for i, c in enumerate(reversed(channels)):
        for j in range(3):
            _resnet(state, f"decoder.up_blocks.{i}.resnets.{j}.", previous if j == 0 else c, c)
        previous = c
        if i < len(channels) - 1:
            _conv(state, f"decoder.up_blocks.{i}.upsamplers.0.conv", c, c)
    _norm(state, "decoder.conv_norm_out", 32)
    _conv(state, "decoder.conv_out", 3, 32)
    state["bn.running_mean"] = torch.zeros(latent)
    return state


def _lpips() -> dict[str, Any]:
    torch.manual_seed(1)
    vgg: dict[str, Any] = {}
    for index, (out, inp) in {0: (64, 3), 2: (64, 64), 5: (128, 64), 7: (128, 128)}.items():
        _conv(vgg, f"features.{index}", out, inp)
    return aeroblade.lpips_state(vgg, {"lin1.model.1.weight": torch.rand(1, 128, 1, 1)})


def _pass() -> aeroblade.Aeroblade:
    detector = aeroblade.Aeroblade(device="cpu")
    state = aeroblade.autoencoder_state(_autoencoder())
    detector._bank = {"a": state, "b": aeroblade.autoencoder_state(_autoencoder(16, quant=False))}
    detector._lpips = _lpips()
    return detector


def test_the_crop_is_the_native_centre_on_the_8_px_grid() -> None:
    image = _image(700, 301)
    got = aeroblade.crop(image.rgb, 256)
    assert got.shape == (3, 256, 256)
    want = image.rgb[22:278, 222:478].astype(np.float32) / 127.5 - 1.0
    assert np.array_equal(got, want.transpose(2, 0, 1))
    assert aeroblade.crop(_image(203, 900).rgb, 512).shape == (3, 200, 200)


def test_old_attention_names_and_the_latent_batch_norm_are_handled() -> None:
    old = aeroblade.autoencoder_state(_autoencoder(old_names=True))
    assert "encoder.mid_block.attentions.0.to_out.0.weight" in old
    assert old["encoder.mid_block.attentions.0.to_q.weight"].ndim == 2
    assert not any(key.startswith("bn.") for key in old)
    x = torch.from_numpy(aeroblade.crop(_image(64, 64).rgb)[None])
    assert aeroblade.reconstruct(x, old).shape == x.shape


@pytest.mark.parametrize(("latent", "quant"), [(4, True), (16, False), (32, True)])
def test_the_reconstruction_has_the_input_shape_and_range(latent: int, quant: bool) -> None:
    state = aeroblade.autoencoder_state(_autoencoder(latent, quant=quant))
    x = torch.from_numpy(aeroblade.crop(_image(96, 80).rgb)[None])
    out = aeroblade.reconstruct(x, state)
    assert out.shape == x.shape
    assert float(out.abs().max()) <= 1.0


def test_lpips_is_zero_for_the_same_image_and_symmetric() -> None:
    w = _lpips()
    a = torch.from_numpy(aeroblade.crop(_image(64, 64, 1).rgb)[None])
    b = torch.from_numpy(aeroblade.crop(_image(64, 64, 2).rgb)[None])
    assert float(aeroblade.lpips2(a, a, w)[0]) == pytest.approx(0.0, abs=1e-7)
    ab, ba = float(aeroblade.lpips2(a, b, w)[0]), float(aeroblade.lpips2(b, a, w)[0])
    assert ab > 0.0
    assert ab == pytest.approx(ba, rel=1e-5)


def test_the_probability_falls_with_the_distance() -> None:
    assert aeroblade.probability(0.0) == 1.0
    assert aeroblade.probability(aeroblade.SCALE) == pytest.approx(0.5)
    assert 0.0 < aeroblade.probability(1.0) < aeroblade.probability(0.01) < 1.0


def test_the_result_keeps_the_smallest_distance_and_explains_it() -> None:
    detector = _pass()
    image = _image(300, 120)
    result = detector.run(image)
    distances = detector.distances(image)
    assert result.score == pytest.approx(aeroblade.probability(min(distances.values())))
    assert result.evidence["closest"] == min(distances, key=lambda k: distances[k])
    assert result.evidence["crop"] == 120
    assert result.score == detector.run(image).score


def test_the_contract_and_the_registration() -> None:
    detector = aeroblade.Aeroblade(device="cpu")
    assert isinstance(detector, Pass)
    assert registry.PASSES["aeroblade"] == "mpaid.passes.aeroblade:Aeroblade"
    assert "aeroblade" in registry.DEFAULT
    assert registry.weights_of("aeroblade") == aeroblade.WEIGHTS
    assert len({w.model_id for w in aeroblade.WEIGHTS}) == len(aeroblade.WEIGHTS)


def test_it_abstains_on_tiny_images_without_loading_weights() -> None:
    result = aeroblade.Aeroblade(device="cpu").run(_image(500, 63))
    assert result.abstain_reason is not None
