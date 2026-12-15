"""The Aligned (Stay-Positive) pass: cropping, tiling, area weighting, loading, the contract."""

from __future__ import annotations

import io
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import aligned, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


class _Mean(torch.nn.Module):
    """Stands in for the network: an image's logit is the mean of its pixels."""

    def __init__(self) -> None:
        super().__init__()
        self.weight = torch.nn.Parameter(torch.ones(1))

    def forward(self, x: Any) -> Any:
        return self.weight * x.mean((1, 2, 3))[:, None]


def _pass() -> aligned.Aligned:
    detector = aligned.Aligned(device="cpu")
    detector._model = _Mean()
    return detector


def test_a_large_image_is_cropped_around_its_centre() -> None:
    rgb = _image(1500, 1100).rgb
    crop = aligned.centre_crop(rgb, 1024)
    assert crop.shape == (1024, 1024, 3)
    assert np.array_equal(crop, rgb[38:1062, 238:1262])
    small = _image(600, 300).rgb
    assert np.array_equal(aligned.centre_crop(small, 1024), small)


def test_tiles_are_the_fewest_near_equal_parts_row_by_row() -> None:
    rgb = _image(1000, 700).rgb
    parts = aligned.tiles(rgb, 512)
    assert [p.shape[:2] for p in parts] == [(350, 500)] * 4
    assert np.array_equal(parts[0], rgb[:350, :500])
    assert np.array_equal(parts[1], rgb[:350, 500:])
    assert np.array_equal(parts[3], rgb[350:, 500:])
    assert sum(p.shape[0] * p.shape[1] for p in parts) == 1000 * 700


def test_an_image_within_one_tile_is_seen_whole() -> None:
    rgb = _image(512, 300).rgb
    (part,) = aligned.tiles(rgb, 512)
    assert np.array_equal(part, rgb)


def test_the_logit_is_the_area_weighted_mean_of_the_tiles() -> None:
    image = _image(1300, 520)
    detector = _pass()
    parts = detector.logits(image)
    crop = aligned.centre_crop(image.rgb)
    assert [size for _, size in parts] == [p.shape[0] * p.shape[1] for p in aligned.tiles(crop)]
    want = sum(aligned.normalize(p).mean() * p.shape[0] * p.shape[1] for p in aligned.tiles(crop))
    want /= crop.shape[0] * crop.shape[1]
    result = detector.run(image)
    assert result.evidence["logit"] == pytest.approx(want, abs=1e-4)
    assert result.score == pytest.approx(1 / (1 + np.exp(-want)), abs=1e-4)
    assert result.evidence["tiles"] == 4
    assert result.evidence["cropped"] is True


def test_the_model_loads_from_upstreams_checkpoint_layout() -> None:
    from torchvision.models import resnet50

    state = resnet50(weights=None, num_classes=1).state_dict()
    model = aligned.build_model({"model": state, "optimizer": {}, "total_steps": 3})
    assert not model.training
    assert model.conv1.stride == (1, 1)
    assert torch.equal(model.state_dict()["fc.weight"], state["fc.weight"])
    with torch.inference_mode():
        assert model(torch.zeros(1, 3, 40, 56)).shape == (1, 1)


def test_tiny_images_abstain_without_loading_weights() -> None:
    result = aligned.Aligned(device="cpu").run(_image(aligned.MIN_SIDE - 1, 400))
    assert result.score is None
    assert result.abstained


def test_it_is_registered() -> None:
    assert isinstance(aligned.Aligned(), Pass)
    assert registry.weights_of("aligned") == aligned.WEIGHTS
