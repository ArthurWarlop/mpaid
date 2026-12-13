"""The RIGID pass: the crop, the noise, the distance, the contract."""

from __future__ import annotations

import io
from types import SimpleNamespace
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import registry, rigid
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


class _Backbone(torch.nn.Module):
    """Stands in for DINOv2: the "embedding" is the mean of each channel's left and right half."""

    def __init__(self) -> None:
        super().__init__()
        self.weight = torch.nn.Parameter(torch.ones(1))

    def forward(self, pixel_values: Any) -> Any:
        halves = [pixel_values[..., :112], pixel_values[..., 112:]]
        tokens = torch.cat([h.mean((2, 3)) for h in halves], dim=1)
        return SimpleNamespace(last_hidden_state=self.weight * tokens[:, None])


def _pass() -> rigid.Rigid:
    detector = rigid.Rigid(device="cpu")
    detector._model = _Backbone()
    return detector


def test_the_crop_is_the_centre_of_the_resized_image() -> None:
    image = _image(512, 384)
    resized = np.asarray(image.pil().resize((341, 256), Image.Resampling.BICUBIC))
    want = resized[16:240, 58:282].astype(np.float32) / 255.0
    got = rigid.crop(image.rgb)
    assert got.dtype == np.float32
    assert np.array_equal(got, want.transpose(2, 0, 1))


@pytest.mark.parametrize(("width", "height"), [(32, 32), (33, 700), (2000, 255)])
def test_every_size_gives_one_crop(width: int, height: int) -> None:
    assert rigid.crop(_image(width, height).rgb).shape == (3, 224, 224)


def test_the_noise_is_seeded_and_scaled() -> None:
    grey = np.full((3, 224, 224), 0.5, dtype=np.float32)
    clean = rigid.normalize(grey)
    once = rigid.noisy(grey, 0.05, "norm")
    assert np.array_equal(once, rigid.noisy(grey, 0.05, "norm"))
    assert once.dtype == np.float32
    assert np.std(once - clean) == pytest.approx(0.05, rel=0.02)
    in_pixels = (rigid.noisy(grey, 0.05, "pixel") - clean) * rigid.STD[:, None, None]
    assert np.std(in_pixels) == pytest.approx(0.05, rel=0.02)


def test_pixel_noise_stays_in_the_image_range() -> None:
    white = np.ones((3, 224, 224), dtype=np.float32)
    assert (rigid.noisy(white, 0.2, "pixel") <= rigid.normalize(white) + 1e-6).all()


def test_the_distance_is_zero_without_noise_and_grows_with_it() -> None:
    none, small, large = _pass().distances(
        _image(300, 300), (("norm", 0.0), ("norm", 0.5), ("norm", 5.0))
    )
    assert none == pytest.approx(0.0, abs=1e-6)
    assert none < small < large


def test_the_result_is_reproducible_and_explained() -> None:
    detector = _pass()
    image = _image(300, 260)
    result = detector.run(image)
    assert result.score is not None
    assert 0.0 <= result.score <= 1.0
    assert result.score == detector.run(image).score
    assert "cosine_distance" in result.evidence


def test_a_tiny_image_abstains() -> None:
    result = _pass().run(_image(31, 400))
    assert result.score is None
    assert result.abstained


def test_the_checkpoint_names_are_translated() -> None:
    keys = [f"encoder.layer.0{old}weight" for old in rigid._RENAMED]
    for key, new in zip(keys, rigid._RENAMED.values(), strict=True):
        assert rigid.renamed(key) == f"encoder.layer.0{new}weight"
    assert rigid.renamed("encoder.layer.0.mlp.fc1.weight") == "encoder.layer.0.mlp.fc1.weight"


def test_it_is_registered() -> None:
    assert isinstance(rigid.Rigid(), Pass)
    assert registry.weights_of("rigid") == rigid.WEIGHTS
