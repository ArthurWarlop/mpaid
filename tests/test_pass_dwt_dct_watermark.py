"""Tests for the DWT-DCT watermark pass (issue #8).

The tests never embed a watermark (rule 6): the decoder is checked bit for bit against the
vendored upstream decode path, and the scoring on decoded match counts.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from mpaid.image import load_image
from mpaid.passes import dwt_dct_watermark as wm
from mpaid.passes.base import Family, Input

pytest.importorskip("cv2")
pytest.importorskip("pywt")

VENDORED = Path(__file__).resolve().parents[1] / "third_party/invisible-watermark/maxdct_decode.py"


def upstream() -> Any:
    spec = importlib.util.spec_from_file_location("maxdct_decode", VENDORED)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.MaxDctDecoder


def images() -> list[np.ndarray[Any, np.dtype[np.uint8]]]:
    rng = np.random.default_rng(0)
    noise = [
        rng.integers(0, 256, size=(h, w, 3), dtype=np.uint8)
        for h, w in ((150, 210), (257, 333), (480, 640))
    ]
    y, x = np.mgrid[0:300, 0:400]
    gradient = np.stack([x * 255 // 400, y * 255 // 300, (x + y) % 256], axis=-1).astype(np.uint8)
    flat = np.full((256, 256, 3), 128, dtype=np.uint8)
    return [*noise, gradient, flat]  # fmt: skip


@pytest.mark.parametrize("name", list(wm.MESSAGES))
def test_the_decoder_matches_upstream_bit_for_bit(name: str) -> None:
    decoder = upstream()
    length = len(wm.MESSAGES[name])
    for image in images():
        bits = wm.decode(image, length)
        if bits is None:
            continue
        expected = decoder(wmLen=length).decode(image)
        assert bits.tolist() == list(expected)


def test_the_messages_are_the_published_ones() -> None:
    assert [len(m) for m in wm.MESSAGES.values()] == [48, 46, 136, 32]
    sdxl = int("".join("1" if b else "0" for b in wm.MESSAGES["sdxl"]), 2)
    assert sdxl == 0xB3EC907BB19E
    assert np.packbits(np.array(wm.MESSAGES["sd2"], dtype=np.uint8)).tobytes() == b"SDV2"


def test_thresholds_are_far_above_chance() -> None:
    for name, message in wm.MESSAGES.items():
        assert wm.THRESHOLDS[name] >= 0.7 * len(message)


def test_a_small_image_cannot_carry_a_message() -> None:
    tiny = np.zeros((40, 40, 3), dtype=np.uint8)
    assert wm.decode(tiny, 48) is None
    result = wm.DwtDctWatermark().run(load_image(_png(tiny)))
    assert result.abstain_reason == "too small to carry a watermark"


def test_an_image_without_a_watermark_is_an_abstention() -> None:
    for image in images():
        result = wm.DwtDctWatermark().run(load_image(_png(image)))
        assert result.abstained
        assert result.abstain_reason == "no public watermark"
        assert int(result.evidence["matched_bits"]) < int(result.evidence["threshold"])  # type: ignore[call-overload]


def test_a_match_above_threshold_scores(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(wm, "matches", lambda rgb: {"sdxl/bgr": 47, "sd1/rgb": 70})
    result = wm.DwtDctWatermark().run(load_image(_png(images()[0])))
    assert result.score == wm.SCORE
    assert result.evidence["best"] == "sdxl/bgr"


def test_the_pass_reads_pixels() -> None:
    meta = wm.DwtDctWatermark.meta
    assert (meta.id, meta.family, meta.inputs) == (
        "dwt_dct_watermark",
        Family.WATERMARK,
        {Input.PIXELS},
    )
    assert not meta.needs_network


def _png(image: np.ndarray[Any, np.dtype[np.uint8]]) -> bytes:
    import io

    from PIL import Image

    out = io.BytesIO()
    Image.fromarray(image).save(out, "PNG")
    return out.getvalue()
