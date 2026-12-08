"""Evaluation metrics (docs/PLAN.md section 5).

Conventions, part of the benchmark definition (``mpaid.benchmark``):

- **Labels and scores.** Label 1 is fake (AI-generated), 0 is real. A score is P(AI) in [0, 1],
  as a pass or the fusion returns it; higher means more likely fake.
- **Weights.** Every metric is computed with a non-negative weight per image. A plain evaluation
  uses weight 1 everywhere; the bootstrap (:mod:`mpaid.eval.bootstrap`) uses the number of times
  an image's group was drawn, so a resample never copies arrays.
- **Operating threshold at a false-positive rate.** For a budget ``alpha``, the threshold ``t`` is
  the smallest real image's score such that the weight of real images scoring strictly above
  ``t`` is at most ``alpha`` of all real weight. An image is called fake when its score is
  strictly above ``t``: ties at the threshold count as real, so the false-positive rate on the
  images that set the threshold never exceeds ``alpha``, even when a detector saturates at 0 or 1.
  **TPR at alpha FPR** is the share of fake weight strictly above that threshold.
- **ROC-AUC** is the probability that a fake scores above a real image, ties counting half.
- **Calibration.** Brier score is the mean squared error of the score; ECE uses
  :data:`ECE_BINS` equal-width bins of the score, the last one closed, weighted by bin weight.
- **Tri-state.** A verdict is 1 (fake), 0 (real) or -1 (inconclusive). Coverage is the share of
  weight with a decided verdict; accuracy is measured on the decided ones only.

:class:`Scored` holds one detector's scores on one set of images, with the sorting done once, so
that every metric is a weighted count in O(n).
"""

# NumPy's stubs leave ArrayLike and several overloads (unique, bincount, nanpercentile, ...)
# partially unknown, which strict mode reports on every call.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false, reportUnknownParameterType=false

from __future__ import annotations

from typing import Final

import numpy as np
from numpy.typing import ArrayLike, NDArray

ECE_BINS: Final = 15
FAKE: Final = 1
REAL: Final = 0
INCONCLUSIVE: Final = -1

Floats = NDArray[np.float64]


def _weights(weights: ArrayLike | None, n: int) -> Floats:
    if weights is None:
        return np.ones(n, dtype=np.float64)
    w = np.asarray(weights, dtype=np.float64)
    if w.shape != (n,):
        raise ValueError(f"weights must have shape ({n},), got {w.shape}")
    if not bool(np.all(w >= 0)):
        raise ValueError("weights must be non-negative")
    return w


class Scored:
    """One detector's scores on one set of labelled images."""

    def __init__(self, scores: ArrayLike, labels: ArrayLike) -> None:
        s = np.asarray(scores, dtype=np.float64)
        y = np.asarray(labels)
        if s.ndim != 1 or y.shape != s.shape:
            raise ValueError("scores and labels must be 1-D and of the same length")
        if not bool(np.all(np.isfinite(s))) or not bool(np.all((s >= 0) & (s <= 1))):
            raise ValueError("scores must be finite and in [0, 1]")
        if not bool(np.all((y == FAKE) | (y == REAL))):
            raise ValueError("labels must be 0 (real) or 1 (fake)")
        self.scores: Floats = s
        self.fake: NDArray[np.bool_] = y == FAKE
        self.n: int = len(s)
        values, inverse = np.unique(s, return_inverse=True)
        self._values: Floats = values.astype(np.float64)
        self._inverse: NDArray[np.intp] = inverse.reshape(-1).astype(np.intp)
        bins = np.minimum((s * ECE_BINS).astype(np.intp), ECE_BINS - 1)
        self._bins: NDArray[np.intp] = bins

    def _per_value(self, w: Floats) -> tuple[Floats, Floats]:
        """Fake and real weight at each distinct score, in ascending score order."""
        m = len(self._values)
        fake = np.bincount(self._inverse, weights=w * self.fake, minlength=m)
        real = np.bincount(self._inverse, weights=w * ~self.fake, minlength=m)
        return fake.astype(np.float64), real.astype(np.float64)

    def roc_auc(self, weights: ArrayLike | None = None) -> float:
        w = _weights(weights, self.n)
        fake, real = self._per_value(w)
        n_fake, n_real = float(fake.sum()), float(real.sum())
        if n_fake == 0 or n_real == 0:
            return float("nan")
        real_below = np.cumsum(real) - real
        return float(np.sum(fake * (real_below + 0.5 * real)) / (n_fake * n_real))

    def threshold_at_fpr(self, alpha: float, weights: ArrayLike | None = None) -> float:
        """The operating threshold for a false-positive budget ``alpha`` (see the module doc)."""
        if not 0.0 <= alpha <= 1.0:
            raise ValueError(f"alpha must be in [0, 1], got {alpha}")
        w = _weights(weights, self.n)
        _fake, real = self._per_value(w)
        n_real = float(real.sum())
        if n_real == 0:
            return float("nan")
        if alpha >= 1.0:
            return float("-inf")
        above = n_real - np.cumsum(real)  # real weight strictly above each distinct score
        ok = (above <= alpha * n_real * (1 + 1e-12)) & (real > 0)
        return float(self._values[int(np.argmax(ok))])

    def rates(self, threshold: float, weights: ArrayLike | None = None) -> tuple[float, float]:
        """(TPR, FPR) when images scoring strictly above ``threshold`` are called fake."""
        w = _weights(weights, self.n)
        called = self.scores > threshold
        n_fake = float(np.sum(w * self.fake))
        n_real = float(np.sum(w * ~self.fake))
        tpr = float(np.sum(w * (called & self.fake))) / n_fake if n_fake else float("nan")
        fpr = float(np.sum(w * (called & ~self.fake))) / n_real if n_real else float("nan")
        return tpr, fpr

    def tpr_at_fpr(self, alpha: float, weights: ArrayLike | None = None) -> float:
        return self.rates(self.threshold_at_fpr(alpha, weights), weights)[0]

    def balanced_accuracy(self, threshold: float, weights: ArrayLike | None = None) -> float:
        tpr, fpr = self.rates(threshold, weights)
        return (tpr + 1.0 - fpr) / 2.0

    def share_above(
        self, threshold: float, codes: ArrayLike, n_codes: int, weights: ArrayLike | None = None
    ) -> Floats:
        """Per slice code, the share of weight strictly above ``threshold`` (NaN if empty).

        On fake slices this is each slice's TPR, on real slices its FPR, at one common
        threshold. ``codes`` holds an integer in ``[0, n_codes)`` per image, or -1 to skip it.
        """
        w = _weights(weights, self.n)
        c = np.asarray(codes, dtype=np.intp)
        keep = c >= 0
        total = np.bincount(c[keep], weights=w[keep], minlength=n_codes)
        called = self.scores[keep] > threshold
        above = np.bincount(c[keep], weights=w[keep] * called, minlength=n_codes)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(total > 0, above / np.where(total > 0, total, 1.0), np.nan)

    def brier(self, weights: ArrayLike | None = None) -> float:
        w = _weights(weights, self.n)
        total = float(w.sum())
        if total == 0:
            return float("nan")
        return float(np.sum(w * (self.scores - self.fake) ** 2) / total)

    def ece(self, weights: ArrayLike | None = None) -> float:
        w = _weights(weights, self.n)
        total = float(w.sum())
        if total == 0:
            return float("nan")
        gap = np.bincount(self._bins, weights=w * (self.fake - self.scores), minlength=ECE_BINS)
        return float(np.sum(np.abs(gap)) / total)


def coverage_accuracy(
    verdicts: ArrayLike, labels: ArrayLike, weights: ArrayLike | None = None
) -> tuple[float, float]:
    """(coverage, accuracy on decided images) of tri-state verdicts (see the module doc)."""
    v = np.asarray(verdicts)
    y = np.asarray(labels)
    if v.shape != y.shape or v.ndim != 1:
        raise ValueError("verdicts and labels must be 1-D and of the same length")
    if not bool(np.all((v == FAKE) | (v == REAL) | (v == INCONCLUSIVE))):
        raise ValueError("verdicts must be 1 (fake), 0 (real) or -1 (inconclusive)")
    w = _weights(weights, len(v))
    total = float(w.sum())
    decided = v != INCONCLUSIVE
    n_decided = float(np.sum(w * decided))
    coverage = n_decided / total if total else float("nan")
    accuracy = float(np.sum(w * (decided & (v == y)))) / n_decided if n_decided else float("nan")
    return coverage, accuracy
