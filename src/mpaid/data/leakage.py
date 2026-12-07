"""The leakage test: can anything but the picture give the label away? (docs/PLAN.md section 4.4).

Two checks, both run by ``scripts/leakage.py`` and recorded in ``results/leakage.json``:

- **File level.** A trivial classifier sees only what a file says about itself: format, pixel
  size, colour mode, JPEG quantization tables, chroma subsampling, progressive coding, EXIF and
  ICC presence. It is trained on real versus fake, per split and track, with out-of-fold scores.
  On the pixels-only tracks it must stay near chance. The original files are scored the same way
  as a contrast, to show what the tracks remove.
- **Compression history.** The clean pipeline downscales every image before its one JPEG, which
  misaligns an earlier JPEG's 8 x 8 grid but may not erase its faint blocking. The check makes
  pairs of the same never-compressed picture, one copy JPEG-compressed first at a real photo's
  quality and size, sends both through a track, and asks a classifier on compression-history
  features (:func:`history_features`) which copy had a JPEG past. Two controls skip the
  downscale: an aligned crop saved losslessly (the power check: the features must see a JPEG past
  there), and the same crop saved as the clean JPEG (an aligned double compression, for context).

The classifier is an L2-regularized logistic regression on standardized features, fitted by
Newton's method in numpy: deliberately simple, so a pass means "no easy shortcut", not "no
shortcut at all". A check fails when its out-of-fold ROC-AUC is above :data:`MAX_AUC`.
"""

# NumPy's stubs leave several overloads used here (histogram, unique, repeat, percentile, ...)
# partially unknown, which strict mode reports on every call.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

import hashlib
import io
from collections.abc import Mapping, Sequence
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image, JpegImagePlugin

from mpaid.data import manifest as mf

MAX_AUC: Final = 0.55
"""Chance is 0.5; a check fails above this ("more than a few points", docs/PLAN.md section 4.4)."""
MIN_CONTROL_AUC: Final = 0.9
"""The lossless control must reach this, or the compression-history check is inconclusive."""
FOLDS: Final = 5
L2: Final = 1.0
BOOTSTRAP: Final = 1000
DCT_FREQUENCIES: Final = (1, 8, 16, 9, 2, 3, 10, 17, 24)
"""Natural-order indices of the nine lowest AC coefficients, in zigzag order."""
HISTOGRAM_RANGE: Final = 10
SPECTRUM_BINS: Final = 64

_STD_LUMA: Final = np.array(
    [
        16, 11, 10, 16, 24, 40, 51, 61, 12, 12, 14, 19, 26, 58, 60, 55,
        14, 13, 16, 24, 40, 57, 69, 56, 14, 17, 22, 29, 51, 87, 80, 62,
        18, 22, 37, 56, 68, 109, 103, 77, 24, 35, 55, 64, 81, 104, 113, 92,
        49, 64, 78, 87, 103, 121, 120, 101, 72, 92, 95, 98, 112, 100, 103, 99,
    ],
    dtype=np.float64,
)  # fmt: skip
"""The JPEG standard's luminance table (Annex K), natural order, which libjpeg scales by quality."""


def parameters() -> dict[str, Any]:
    """Everything that decides the leakage test, recorded next to its results."""
    return {
        "max_auc": MAX_AUC,
        "min_control_auc": MIN_CONTROL_AUC,
        "folds": FOLDS,
        "l2": L2,
        "bootstrap": BOOTSTRAP,
        "classifier": "L2 logistic regression on standardized features (Newton)",
        "dct_frequencies": list(DCT_FREQUENCIES),
        "histogram_range": HISTOGRAM_RANGE,
        "spectrum_bins": SPECTRUM_BINS,
    }


# --- File-level features ------------------------------------------------------------------------


def jpeg_quality(luma: Sequence[int]) -> int:
    """The libjpeg quality whose scaled standard table is closest to ``luma`` (natural order)."""
    table = np.asarray(luma, dtype=np.float64)
    best, best_err = 50, float("inf")
    for quality in range(1, 101):
        scale = 5000 / quality if quality < 50 else 200 - 2 * quality
        expected = np.clip(np.floor((_STD_LUMA * scale + 50) / 100), 1, 255)
        err = float(np.abs(expected - table).sum())
        if err < best_err:
            best, best_err = quality, err
    return best


def file_features(data: bytes) -> dict[str, Any]:
    """What an encoded file says about itself, read from its header (pixels are not decoded)."""
    with Image.open(io.BytesIO(data)) as im:
        out: dict[str, Any] = {
            "format": im.format or "?",
            "mode": im.mode,
            "width": int(im.width),
            "height": int(im.height),
            "exif": "exif" in im.info,
            "icc": "icc_profile" in im.info,
            "progressive": bool(im.info.get("progressive") or im.info.get("progression")),
            "subsampling": -1,
            "tables": "",
            "quality": -1,
        }
        if isinstance(im, JpegImagePlugin.JpegImageFile):
            tables = {int(k): list(v) for k, v in im.quantization.items()}
            digest = hashlib.sha256(repr(sorted(tables.items())).encode()).hexdigest()[:12]
            out.update(
                subsampling=int(JpegImagePlugin.get_sampling(im)),
                tables=digest,
                quality=jpeg_quality(tables[0]) if 0 in tables else -1,
            )
    return out


NUMERIC_FILE_FEATURES: Final = ("width", "height", "exif", "icc", "progressive", "quality")
CATEGORICAL_FILE_FEATURES: Final = ("format", "mode", "subsampling", "tables")


def file_matrix(rows: Sequence[Mapping[str, Any]]) -> NDArray[np.float64]:
    """Numeric columns plus one-hot columns of the categorical ones (aspect ratio included)."""
    cols: list[NDArray[np.float64]] = []
    for name in NUMERIC_FILE_FEATURES:
        if name in rows[0]:
            cols.append(np.array([float(r[name]) for r in rows]))
    width = np.array([float(r["width"]) for r in rows])
    height = np.array([float(r["height"]) for r in rows])
    cols += [np.log(np.maximum(width, 1)), np.log(np.maximum(height, 1)), width / height]
    for name in CATEGORICAL_FILE_FEATURES:
        if name not in rows[0]:
            continue
        values = [str(r[name]) for r in rows]
        for level in sorted(set(values)):
            cols.append(np.array([float(v == level) for v in values]))
    return np.stack(cols, axis=1)


# --- Compression-history features ---------------------------------------------------------------


def _luma(data: bytes) -> tuple[NDArray[np.float64], NDArray[np.float64] | None]:
    with Image.open(io.BytesIO(data)) as im:
        table: NDArray[np.float64] | None = None
        if isinstance(im, JpegImagePlugin.JpegImageFile) and 0 in im.quantization:
            table = np.asarray(list(im.quantization[0]), dtype=np.float64)
        rgb = np.asarray(mf.rgb_image(im), dtype=np.float64)
    return rgb @ np.array([0.299, 0.587, 0.114]), table


def _dct_histograms(y: NDArray[np.float64], table: NDArray[np.float64] | None) -> list[float]:
    h, w = (y.shape[0] // 8) * 8, (y.shape[1] // 8) * 8
    blocks = (y[:h, :w] - 128.0).reshape(h // 8, 8, w // 8, 8).transpose(0, 2, 1, 3)
    d = mf._dct_matrix(8)  # pyright: ignore[reportPrivateUsage]
    coeffs = np.einsum("ij,abjk,lk->abil", d, blocks, d).reshape(-1, 64)
    q = table if table is not None else np.ones(64)
    out: list[float] = []
    edges = np.arange(-HISTOGRAM_RANGE - 0.5, HISTOGRAM_RANGE + 1.0)
    for f in DCT_FREQUENCIES:
        k = np.rint(coeffs[:, f] / q[f])
        counts, _ = np.histogram(k, bins=edges)
        out += list(np.log1p(counts / max(1, len(k)) * 1000.0))
    return out


def _periodicity(y: NDArray[np.float64], axis: int) -> list[float]:
    g = np.abs(np.diff(y, axis=axis)).mean(axis=1 - axis)
    g = g / (g.mean() or 1.0) - 1.0
    spectrum = np.abs(np.fft.rfft(g)) / np.sqrt(len(g))
    freqs = np.fft.rfftfreq(len(g))
    grid = np.linspace(0.0, 0.5, SPECTRUM_BINS)
    return list(np.interp(grid, freqs, spectrum))


def history_features(data: bytes) -> NDArray[np.float64]:
    """Features that see an earlier JPEG compression, on the stored grid or off it.

    Histograms of the nine lowest AC DCT coefficients on the file's own 8 x 8 grid, divided by
    its quantization step (double compression leaves periodic gaps), plus the spectrum of the
    mean horizontal and vertical gradient, where blocking from an earlier, resampled grid shows
    as a peak at its new period.
    """
    y, table = _luma(data)
    return np.array([*_dct_histograms(y, table), *_periodicity(y, 0), *_periodicity(y, 1)])


# --- Classifier and scores ----------------------------------------------------------------------


def fit_logistic(
    x: NDArray[np.float64], y: NDArray[np.float64], l2: float = L2, iterations: int = 25
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    """Mean, scale and weights (intercept last) of an L2 logistic regression."""
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    # A column whose values are all equal carries nothing; its float mean can still differ from
    # the value by a rounding error, which a tiny std would blow up into noise.
    constant = np.ptp(x, axis=0) == 0
    mean[constant] = x[0, constant]
    scale[constant | (scale == 0)] = 1.0
    z = np.hstack([(x - mean) / scale, np.ones((len(x), 1))])
    w = np.zeros(z.shape[1])
    penalty = np.full(z.shape[1], l2)
    penalty[-1] = 0.0
    for _ in range(iterations):
        p = 1.0 / (1.0 + np.exp(-np.clip(z @ w, -30, 30)))
        grad = z.T @ (p - y) + penalty * w
        hess = (z * (p * (1 - p))[:, None]).T @ z + np.diag(penalty + 1e-9)
        step = np.linalg.solve(hess, grad)
        w = w - step
        if float(np.abs(step).max()) < 1e-6:
            break
    return mean, scale, w


def predict_logistic(
    model: tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]],
    x: NDArray[np.float64],
) -> NDArray[np.float64]:
    mean, scale, w = model
    z = np.hstack([(x - mean) / scale, np.ones((len(x), 1))])
    return z @ w


def folds_of(groups: Sequence[str], folds: int = FOLDS) -> NDArray[np.int64]:
    """Fold of each row: rows of one group share a fold, fixed by a hash of the group."""
    return np.array(
        [int.from_bytes(hashlib.sha256(g.encode()).digest()[:4], "big") % folds for g in groups]
    )


def out_of_fold(
    x: NDArray[np.float64], y: NDArray[np.float64], groups: Sequence[str]
) -> NDArray[np.float64]:
    """Scores of each row from a model fitted on the other folds."""
    fold = folds_of(groups)
    scores = np.zeros(len(y))
    for f in range(FOLDS):
        test = fold == f
        if not test.any():
            continue
        train = ~test
        if len(set(y[train].tolist())) < 2:
            continue
        mean, scale, w = fit_logistic(x[train], y[train])
        # The intercept only encodes the training folds' class balance; leaving it out keeps
        # scores from different folds comparable when they are pooled into one AUC.
        scores[test] = ((x[test] - mean) / scale) @ w[:-1]
    return scores


def auc(y: NDArray[np.float64], scores: NDArray[np.float64]) -> float:
    """ROC-AUC by the rank-sum formula, ties counted as half."""
    _uniq, inverse, counts = np.unique(scores, return_inverse=True, return_counts=True)
    ends = np.cumsum(counts)
    ranks = (ends - (counts - 1) / 2.0)[inverse]
    pos = y == 1
    n_pos, n_neg = int(pos.sum()), int((~pos).sum())
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    return float((ranks[pos].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg))


def auc_ci(
    y: NDArray[np.float64],
    scores: NDArray[np.float64],
    groups: Sequence[str],
    n: int = BOOTSTRAP,
    seed: int = 0,
) -> tuple[float, float]:
    """95% bootstrap interval of the AUC, resampling whole groups."""
    _names, codes = np.unique(np.asarray(groups), return_inverse=True)
    order = np.argsort(codes, kind="stable")
    counts = np.bincount(codes)
    starts = np.cumsum(counts) - counts
    rng = np.random.default_rng(seed)
    values: list[float] = []
    for _ in range(n):
        pick = rng.integers(0, len(counts), len(counts))
        lengths = counts[pick]
        offsets = np.repeat(np.cumsum(lengths) - lengths, lengths)
        positions = np.arange(int(lengths.sum())) - offsets + np.repeat(starts[pick], lengths)
        rows = order[positions]
        value = auc(y[rows], scores[rows])
        if value == value:
            values.append(value)
    low, high = np.percentile(values, [2.5, 97.5])
    return float(low), float(high)


def check(x: NDArray[np.float64], y: NDArray[np.float64], groups: Sequence[str]) -> dict[str, Any]:
    """Out-of-fold AUC with its 95% interval and sample sizes."""
    scores = out_of_fold(x, y, groups)
    value = auc(y, scores)
    low, high = auc_ci(y, scores, groups)
    return {
        "auc": round(value, 4),
        "ci": [round(low, 4), round(high, 4)],
        "n": len(y),
        "n_positive": int((y == 1).sum()),
        "features": int(x.shape[1]),
    }
