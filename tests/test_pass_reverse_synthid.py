"""Tests for the reverse_synthid pass, with a tiny hand-made codebook (no download, no network)."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from mpaid.image import load_image
from mpaid.passes import registry
from mpaid.passes import reverse_synthid as rs


def _npy(array: np.ndarray) -> bytes:
    buf = io.BytesIO()
    np.save(buf, array, allow_pickle=True)
    return buf.getvalue()


class _Boom:
    """Unpickling this object fails the test: the codebook's object arrays must stay unread."""

    def __reduce__(self) -> tuple[object, tuple[str]]:
        return (pytest.fail, ("an object array of the codebook was unpickled",))


def _codebook(path: Path, sizes: dict[str, tuple[int, int]], *, version: int = 5) -> Path:
    rng = np.random.default_rng(0)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("format_version.npy", _npy(np.array(version)))
        z.writestr("keys.npy", _npy(np.array([_Boom()], dtype=object)))
        for model, (h, w) in sizes.items():
            prefix = f"{model}|{h}x{w}/"
            rw = w // 2 + 1
            z.writestr(prefix + "color_names.npy", _npy(np.array([_Boom()], dtype=object)))
            z.writestr(prefix + "cons.npy", _npy(rng.integers(0, 256, (h, rw, 3), np.uint8)))
            z.writestr(prefix + "phase.npy", _npy(rng.integers(-127, 128, (h, rw, 3), np.int8)))
            z.writestr(prefix + "phase__scale.npy", _npy(np.array(np.pi / 127.0, dtype=np.float32)))
    return path


def test_the_codebook_reads_profiles_from_member_names_without_unpickling(
    tmp_path: Path,
) -> None:
    path = _codebook(tmp_path / "cb.npz", {"model-a": (8, 6), "model-b": (8, 6)})
    cb = rs.Codebook(path)
    assert cb.keys == (("model-a", 8, 6), ("model-b", 8, 6))
    assert cb.models_for(8, 6) == ["model-a", "model-b"]
    assert cb.models_for(6, 8) == []
    profile, key, exact = cb.get_profile(8, 6, model="model-b")
    assert key == ("model-b", 8, 6)
    assert exact
    assert profile.consensus_coherence.shape == (8, 6, 3)
    assert profile.consensus_phase.dtype == np.float32


def test_an_old_codebook_format_is_refused(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="format 4"):
        rs.Codebook(_codebook(tmp_path / "cb.npz", {"m": (4, 4)}, version=4))


@pytest.mark.parametrize(("h", "w"), [(8, 6), (7, 9), (5, 5)])
def test_the_half_spectrum_expands_like_a_real_fft(h: int, w: int) -> None:
    signal = np.random.default_rng(1).normal(size=(h, w, 3))
    full = np.fft.fft2(signal, axes=(0, 1))
    half = full[:, : w // 2 + 1]
    magnitude = rs._full_spectrum(np.abs(half), h, w, odd=False)
    phase = rs._full_spectrum(np.angle(half), h, w, odd=True)
    np.testing.assert_allclose(magnitude, np.abs(full), atol=1e-9)
    np.testing.assert_allclose(np.exp(1j * phase), np.exp(1j * np.angle(full)), atol=1e-9)


class _Extractor:
    def __init__(self, confidences: dict[str, float]) -> None:
        self.confidences = confidences
        self.calls: list[str] = []

    def detect_from_v4_codebook(
        self, image: np.ndarray, codebook: rs.Codebook, model: str | None = None
    ) -> SimpleNamespace:
        assert model is not None
        self.calls.append(model)
        codebook.get_profile(image.shape[0], image.shape[1], model=model)
        c = self.confidences[model]
        return SimpleNamespace(
            confidence=c, phase_match=0.5 + c / 10, details={"per_channel_scores": [c, c, c]}
        )


def _pass(tmp_path: Path, confidences: dict[str, float]) -> tuple[rs.ReverseSynthID, _Extractor]:
    p = rs.ReverseSynthID()
    extractor = _Extractor(confidences)
    cb = rs.Codebook(_codebook(tmp_path / "cb.npz", dict.fromkeys(confidences, (8, 6))))
    p._codebook, p._extractor = cb, extractor
    return p, extractor


def _png(h: int, w: int) -> bytes:
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (w, h), (10, 20, 30)).save(buf, "PNG")
    return buf.getvalue()


def test_an_unprofiled_size_abstains(tmp_path: Path) -> None:
    p, extractor = _pass(tmp_path, {"model-a": 0.9})
    result = p.run(load_image(_png(6, 8)))
    assert result.score is None
    assert result.abstain_reason == "no codebook profile at 6x8"
    assert extractor.calls == []


def test_the_best_profile_scores_when_it_matches(tmp_path: Path) -> None:
    p, extractor = _pass(tmp_path, {"model-a": 0.2, "model-b": 0.9})
    result = p.run(load_image(_png(8, 6)))
    assert result.score == pytest.approx(0.9)
    assert extractor.calls == ["model-a", "model-b"]
    assert result.evidence["profile"] == "model-b/8x6"


def test_no_match_abstains_with_its_evidence(tmp_path: Path) -> None:
    p, _ = _pass(tmp_path, {"model-a": 0.2})
    result = p.run(load_image(_png(8, 6)))
    assert result.score is None
    assert result.abstain_reason == "no SynthID match"
    assert result.evidence["profile"] == "model-a/8x6"


def test_the_pass_is_registered_with_its_pinned_files() -> None:
    assert registry.weights_of("reverse_synthid") == rs.WEIGHTS
    assert [w.filename for w in rs.WEIGHTS] == ["robust_extractor.py", "spectral_codebook_v4.npz"]
    assert all(rs._COMMIT in w.url for w in rs.WEIGHTS)
