"""The FSD pass: the Gram sums, the filters, the description, the mixture, the pass contract."""

from __future__ import annotations

import io
import math
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import fsd, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")

DIM = fsd.FILTERS * (fsd.WINDOW**2 - 1)


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _noise(*shape: int, seed: int = 0) -> Any:
    generator = torch.Generator().manual_seed(seed)
    return torch.randn(*shape, generator=generator, dtype=torch.float64)


def _windows(x: Any, size: int) -> Any:
    """Every window of ``x`` as a row, in (channel, row, column) order."""
    k = x.shape[0]
    return x.unfold(1, size, 1).unfold(2, size, 1).permute(1, 2, 0, 3, 4).reshape(-1, k * size**2)


@pytest.mark.parametrize(
    ("channels", "height", "width", "window"), [(2, 9, 14, 3), (3, 20, 11, 5), (1, 7, 7, 7)]
)
def test_the_gram_sums_equal_the_product_of_all_windows(
    channels: int, height: int, width: int, window: int
) -> None:
    x = _noise(channels, height, width)
    v = _windows(x, window)
    assert torch.allclose(fsd.gram(x, window), v.T @ v, rtol=0, atol=1e-11)


def test_the_filters_predict_a_pixel_from_its_neighbours_only() -> None:
    w = _noise(fsd.FILTERS, 1, fsd.FILTER_SIZE, fsd.FILTER_SIZE).float()
    filters = fsd.prediction_filters({"w": w})
    centre = fsd.FILTER_SIZE // 2
    assert torch.all(filters[:, 0, centre, centre] == 0)
    assert torch.allclose(filters.sum((1, 2, 3)), torch.ones(fsd.FILTERS, dtype=torch.float64))
    with pytest.raises(ValueError, match="does not hold"):
        fsd.prediction_filters({"w": torch.zeros(3, 1, 15, 15)})


def test_the_residuals_are_resized_and_cropped_to_the_same_square() -> None:
    filters = fsd.prediction_filters({"w": _noise(8, 1, 15, 15).float()})
    grey = np.random.default_rng(0).integers(0, 256, (40, 64), dtype=np.uint8)
    assert tuple(fsd.residuals(grey, filters).shape) == (8, fsd.SIDE, fsd.SIDE)
    flat = np.full((40, 64), 77, dtype=np.uint8)
    assert float(fsd.residuals(flat, filters).abs().max()) < 1e-9  # a flat image is predictable


def test_filtering_in_strips_equals_filtering_the_whole_image() -> None:
    filters = fsd.prediction_filters({"w": _noise(8, 1, 15, 15).float()})
    grey = np.random.default_rng(0).integers(0, 256, (150, 90), dtype=np.uint8)
    assert grey.shape[0] > 2 * fsd.STRIP
    x = torch.from_numpy(grey).double()[None, None]
    whole = x[:, :, 7:-7, 7:-7] - torch.nn.functional.conv2d(x, filters)
    size = (round(136 * fsd.SIDE / 76), fsd.SIDE)
    resized = torch.nn.functional.interpolate(whole, size=size, mode="bilinear")[0]
    top = (size[0] - fsd.SIDE) // 2
    # Equal bit for bit on Apple silicon; x86 rounds a convolution differently by input shape.
    expected = resized[:, top : top + fsd.SIDE]
    assert torch.allclose(fsd.residuals(grey, filters), expected, rtol=0.0, atol=1e-9)


def test_the_description_solves_the_constrained_least_squares(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(fsd, "SCALES", 1)
    r = _noise(fsd.FILTERS, 48, 48)
    weights = fsd.describe(r)
    assert tuple(weights.shape) == (DIM,)
    sums = weights.reshape(fsd.FILTERS, -1).sum(1)
    assert torch.allclose(sums, torch.ones(fsd.FILTERS, dtype=torch.float64))
    # No other weights with the same sums have a smaller ridge objective.
    half = fsd.WINDOW // 2
    padded = torch.nn.functional.pad(r[None], (half,) * 4, mode="reflect")[0]
    v = _windows(padded, fsd.WINDOW)
    centre = torch.arange(v.shape[1]) % fsd.WINDOW**2 == fsd.WINDOW**2 // 2

    def objective(w: Any) -> float:
        error = v[:, ~centre] @ w - v[:, centre].sum(1)
        return float((error**2).sum() + fsd.RIDGE * (w**2).sum())

    step = _noise(fsd.FILTERS, DIM // fsd.FILTERS, seed=1) * 1e-3
    step = (step - step.mean(1, keepdim=True)).reshape(-1)
    best = objective(weights)
    assert best < objective(weights + step)
    assert best < objective(weights - step)


def _parts() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    hidden = 4
    state = {
        "net.0.weight": torch.zeros(hidden, DIM, dtype=torch.float64),
        "net.0.bias": torch.zeros(hidden, dtype=torch.float64),
        "net.2.weight": torch.zeros(hidden, hidden, dtype=torch.float64),
        "net.2.bias": torch.zeros(hidden, dtype=torch.float64),
        "net.4.weight": torch.zeros(DIM, hidden, dtype=torch.float64),
        "net.4.bias": torch.full((DIM,), 0.5, dtype=torch.float64),
    }
    mixture = {
        "n_components": 2,
        "covariance_type": "tied",
        "means_": torch.stack([torch.zeros(DIM), torch.ones(DIM)]).double(),
        "weights_": torch.tensor([0.25, 0.75], dtype=torch.float64),
        "precisions_cholesky_": torch.eye(DIM, dtype=torch.float64),
    }
    transforms = {"config": {"dim": DIM, "hidden": hidden}, "transforms": [state, state]}
    return {"w": _noise(8, 1, 15, 15).float()}, transforms, mixture


def test_the_z_score_is_the_standardized_mixture_likelihood() -> None:
    model = fsd.Model.build(*_parts())
    # Each transform adds 0.5, so a zero description lands on the second mean.
    z = model.z_score(torch.zeros(DIM, dtype=torch.float64))
    constant = -0.5 * DIM * math.log(2 * math.pi)
    log_likelihood = constant + math.log(0.75 + 0.25 * math.exp(-0.5 * DIM))
    assert z == pytest.approx((log_likelihood - fsd.TRAIN_MEAN) / fsd.TRAIN_STD)


def test_unexpected_weight_files_are_refused() -> None:
    filters, transforms, mixture = _parts()
    with pytest.raises(ValueError, match="no transforms"):
        fsd.Model.build(filters, {"config": {}}, mixture)
    with pytest.raises(ValueError, match="configuration"):
        fsd.Model.build(filters, {**transforms, "config": {"dim": 3, "hidden": 4}}, mixture)
    with pytest.raises(ValueError, match="layers"):
        fsd.Model.build(filters, {**transforms, "transforms": [{"a": 1}]}, mixture)
    with pytest.raises(ValueError, match="not shared"):
        fsd.Model.build(filters, transforms, {**mixture, "covariance_type": "full"})
    with pytest.raises(ValueError, match="means_"):
        fsd.Model.build(filters, transforms, {**mixture, "means_": torch.zeros(1)})


def test_the_probability_ranks_like_the_z_score() -> None:
    assert fsd.probability(fsd.THRESHOLD) == 0.5
    z = [5.0, 0.5, -1.9, -2.1, -15.0, -1e3, -1e6, -1e6 - 1]
    scores = [fsd.probability(v) for v in z]
    assert scores == sorted(scores)
    assert len(set(scores)) == len(scores)  # far scores keep their order
    assert 0.0 < scores[0] < 0.5 < scores[-1] < 1.0


def test_the_pass_scores_an_image(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(fsd, "SIDE", 64)
    p = fsd.FSD()
    assert isinstance(p, Pass)
    p._model = fsd.Model.build(*_parts())
    first, second = p.run(_image(80, 60)), p.run(_image(80, 60))
    assert first.score is not None
    assert first.score == second.score
    assert first.score == pytest.approx(fsd.probability(p.z_score(_image(80, 60))))
    assert set(first.evidence) == {"z_score"}


def test_a_tiny_image_abstains() -> None:
    result = fsd.FSD().run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_files() -> None:
    assert registry.weights_of("fsd") == fsd.WEIGHTS
    assert "fsd" in registry.DEFAULT
    assert [w.filename for w in fsd.WEIGHTS] == ["fre.pt", "fsd_transforms.pt", "gmm.pt"]
