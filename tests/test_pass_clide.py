"""The CLIDE pass: the preprocessing, the local distance, the contract."""

from __future__ import annotations

import io
from types import SimpleNamespace
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import clide, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


class _Backbone(torch.nn.Module):
    """Stands in for CLIP: the "embedding" is a fixed direction scaled by the image's mean."""

    def __init__(self) -> None:
        super().__init__()
        self.weight = torch.nn.Parameter(torch.linspace(1.0, 2.0, 768))

    def forward(self, pixel_values: Any) -> Any:
        return SimpleNamespace(
            image_embeds=self.weight * (3.0 + pixel_values.mean((1, 2, 3)))[:, None]
        )


def _pass() -> clide.Clide:
    detector = clide.Clide(device="cpu")
    detector._model = _Backbone()
    detector._reference = np.random.default_rng(0).normal(1.0, 1.0, (600, 768))
    return detector


@pytest.mark.parametrize(("width", "height"), [(224, 224), (32, 32), (33, 700), (2000, 255)])
def test_every_size_gives_one_crop(width: int, height: int) -> None:
    pixels = clide.preprocess(_image(width, height).rgb)
    assert pixels.shape == (3, 224, 224)
    assert pixels.dtype == np.float32


def test_an_image_of_the_crop_size_is_only_normalized() -> None:
    image = _image(224, 224)
    got = clide.preprocess(image.rgb).transpose(1, 2, 0) * clide.STD + clide.MEAN
    assert np.allclose(got * 255.0, image.rgb, atol=1e-3)


def test_the_distance_equals_whitening_by_the_covariance() -> None:
    rng = np.random.default_rng(1)
    reference = rng.normal(0.5, 1.0, (60, 20))
    embedding = rng.normal(0.5, 1.0, 20)
    cosine = reference @ embedding / np.linalg.norm(reference, axis=1)
    nearest = reference[np.argsort(-cosine)[:30]]
    values, vectors = np.linalg.eigh(np.cov(nearest.T))
    white = (embedding - nearest.mean(0)) @ vectors[:, -12:] / np.sqrt(values[-12:])
    got = clide.local_distance(embedding, reference, neighbours=30, directions=12)
    assert got == pytest.approx(float(white @ white), rel=1e-9)


def test_far_from_the_reference_is_further() -> None:
    rng = np.random.default_rng(2)
    reference = rng.normal(1.0, 1.0, (600, 768))
    near = reference[:50].mean(0)
    far = near + rng.normal(0.0, 3.0, 768)
    assert clide.local_distance(far, reference) > clide.local_distance(near, reference)


def test_the_pass_follows_the_contract() -> None:
    detector = _pass()
    assert isinstance(detector, Pass)
    result = detector.run(_image(300, 200))
    distance = result.evidence["squared_distance"]
    assert isinstance(distance, float)
    assert result.score == pytest.approx(distance / (distance + clide.DIRECTIONS), abs=1e-6)
    assert detector.run(_image(300, 200)).score == result.score


def test_a_tiny_image_abstains() -> None:
    assert _pass().run(_image(31, 400)).score is None


def test_it_is_registered_with_its_weights() -> None:
    assert "clide" in registry.DEFAULT
    assert registry.weights_of("clide") == clide.WEIGHTS
