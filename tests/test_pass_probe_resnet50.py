"""The PROBE ResNet-50 pass: the tiling, the averaging, model loading and the pass contract."""

from __future__ import annotations

import io
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import probe_resnet50 as probe
from mpaid.passes import registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


class _Mean(torch.nn.Module):
    """Stands in for the network: a tile's logit is the mean of its pixels."""

    def __init__(self) -> None:
        super().__init__()
        self.weight = torch.nn.Parameter(torch.ones(1))

    def forward(self, x: Any) -> Any:
        return self.weight * x.mean((1, 2, 3))[:, None]


def _pass() -> probe.ProbeResNet50:
    detector = probe.ProbeResNet50(device="cpu")
    detector._model = _Mean()
    return detector


def test_tiles_cover_the_image_from_the_top_left_row_by_row() -> None:
    rgb = _image(224 * 3 + 50, 224 * 2 + 223).rgb
    cut = probe.tiles(rgb)
    assert cut.shape == (6, 224, 224, 3)
    assert np.array_equal(cut[0], rgb[:224, :224])
    assert np.array_equal(cut[1], rgb[:224, 224:448])
    assert np.array_equal(cut[5], rgb[224:448, 448:672])


def test_a_small_image_is_centred_on_black() -> None:
    rgb = _image(100, 60).rgb
    (cut,) = probe.tiles(rgb)
    assert np.array_equal(cut[82:142, 62:162], rgb)
    assert int(cut.sum()) == int(rgb.sum())


def test_one_short_side_gives_one_centred_tile() -> None:
    rgb = _image(500, 100).rgb
    (cut,) = probe.tiles(rgb)
    assert np.array_equal(cut[62:162], rgb[:, 138:362])


def test_the_score_averages_the_logits_of_every_batch(monkeypatch: pytest.MonkeyPatch) -> None:
    image = _image(224 * 3, 224 * 2)
    detector = _pass()
    logits = detector.logits(image)
    want = probe.normalize(probe.tiles(image.rgb)).mean((1, 2, 3))
    np.testing.assert_allclose(logits, want, atol=1e-5)
    result = detector.run(image)
    assert result.score == pytest.approx(1 / (1 + np.exp(-want.mean())), abs=1e-5)
    assert result.evidence["tiles"] == 6
    monkeypatch.setattr(probe, "BATCH", 4)
    np.testing.assert_allclose(detector.logits(image), logits, atol=1e-6)


def test_the_model_loads_from_upstreams_checkpoint_layout() -> None:
    from torchvision.models import resnet50

    state = resnet50(weights=None, num_classes=1).state_dict()
    model = probe.build_model({"model_state_dict": state, "step": 3})
    assert not model.training
    assert torch.equal(model.state_dict()["fc.weight"], state["fc.weight"])


def test_tiny_images_abstain_without_loading_weights() -> None:
    result = probe.ProbeResNet50(device="cpu").run(_image(probe.MIN_SIDE - 1, 400))
    assert result.score is None
    assert result.abstained


def test_it_is_registered() -> None:
    assert isinstance(probe.ProbeResNet50(), Pass)
    assert registry.weights_of("probe_resnet50") == probe.WEIGHTS
