"""The Smaug pass: upstream's crops, the model's inputs, the score, the contract."""

from __future__ import annotations

import io
from types import SimpleNamespace
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import registry, smaug
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def test_a_mid_size_image_is_cropped_without_resizing() -> None:
    rgb = _image(900, 550).rgb
    got = smaug.crops(rgb)
    assert len(got) == 3
    for crop, x in zip(got, (0, 186, 372), strict=True):
        assert np.array_equal(crop, rgb[11:539, x : x + 528])


def test_the_crops_follow_the_long_side() -> None:
    rgb = _image(550, 900).rgb
    for crop, y in zip(smaug.crops(rgb), (0, 186, 372), strict=True):
        assert np.array_equal(crop, rgb[y : y + 528, 11:539])


def test_a_large_image_is_reduced_and_a_small_one_enlarged() -> None:
    large = _image(900, 700)
    reduced = np.asarray(large.pil().resize((741, 576), Image.Resampling.LANCZOS))
    assert np.array_equal(smaug.crops(large.rgb)[0], reduced[24:552, :528])
    small = _image(131, 100)
    enlarged = np.asarray(small.pil().resize((692, 528), Image.Resampling.BICUBIC))
    assert np.array_equal(smaug.crops(small.rgb)[2], enlarged[:, 692 - 528 :])


@pytest.mark.parametrize(("side", "n"), [(131, 1), (528, 1), (560, 3), (1024, 3)])
def test_coinciding_crops_are_taken_once(side: int, n: int) -> None:
    crops = smaug.crops(_image(side, side).rgb)
    assert [c.shape for c in crops] == [(528, 528, 3)] * n


def test_patches_are_rows_of_pixels_left_to_right() -> None:
    crop = _image(528, 528).rgb
    rows = smaug.patches(crop)
    assert rows.shape == (33 * 33, 768)
    assert rows.dtype == np.float32
    second_row_third_column = crop[16:32, 32:48].reshape(-1) / 255
    np.testing.assert_allclose(rows[33 + 2], second_row_third_column, rtol=1e-6)


class _Encoder(torch.nn.Module):
    """Returns a hidden state whose mean over the tokens is 3 along the first axis, 4 along the
    second, and keeps its inputs."""

    def __init__(self) -> None:
        super().__init__()
        self.inputs: dict[str, Any] = {}

    def forward(self, **inputs: Any) -> Any:
        self.inputs = inputs
        n, tokens = inputs["input_ids"].shape
        hidden = torch.zeros(n, tokens, smaug.WIDTH)
        hidden[:, 0, 0] = 3.0 * tokens
        hidden[:, :, 1] = 4.0
        return SimpleNamespace(last_hidden_state=hidden)


def _head() -> Any:
    weight = torch.zeros(1, smaug.WIDTH)
    weight[0, :2] = torch.tensor([1.0, 2.0])
    return smaug.build_head({"linear.weight": weight, "linear.bias": torch.tensor([0.5])})


def test_the_model_reads_one_image_between_its_markers() -> None:
    encoder = _Encoder()
    batch = np.zeros((2, 33 * 33, 768), dtype=np.float32)
    out = smaug.logits(encoder, _head(), batch)
    # The mean embedding (3, 4, 0, ...) is normalized to (0.6, 0.8): 0.6 + 2 * 0.8 + 0.5.
    torch.testing.assert_close(out, torch.tensor([2.7, 2.7]))
    ids = encoder.inputs["input_ids"]
    assert ids.shape == (2, 125)
    assert ids[0, [0, 1, 2, -3, -2, -1]].tolist() == [2, 255999, 258880, 258880, 258882, 1]
    positions = encoder.inputs["image_position_ids"]
    assert positions.shape == (2, 33 * 33, 2)
    assert positions[0, [0, 1, 33]].tolist() == [[0, 0], [1, 0], [0, 1]]  # (x, y)


def test_the_pass_scores_the_sigmoid_of_the_mean_logit(monkeypatch: pytest.MonkeyPatch) -> None:
    p = smaug.Smaug(device="cpu")
    assert isinstance(p, Pass)
    p._model = (_Encoder(), _head())
    monkeypatch.setattr(smaug, "logits", lambda *_: torch.tensor([1.0, 2.0, 6.0]))
    result = p.run(_image(700, 530))
    assert result.score == pytest.approx(1 / (1 + np.exp(-3.0)))
    assert result.evidence == {"logit": 3.0, "crop_logits": [1.0, 2.0, 6.0]}


def test_a_tiny_image_abstains() -> None:
    result = smaug.Smaug(device="cpu").run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_weights() -> None:
    assert registry.weights_of("smaug") == smaug.WEIGHTS
