"""Bootstrap confidence intervals over groups (docs/PLAN.md section 5, ``CLAUDE.md`` rule 4).

Images in one group (a duplicate cluster or prompt siblings, ``manifests/splits.parquet``) are not
independent, so a resample draws whole **groups** with replacement, and an image's weight is the
number of times its group was drawn. Real and fake groups are drawn separately (a group never
mixes labels), so every resample keeps the number of real and fake groups of the original.

A statistic is any function of the weight vector, returning a number or an array of numbers
(for example every slice's TPR at once). Every quantity is recomputed in every resample,
operating thresholds included, so the interval covers the threshold's own noise.

**Paired** comparisons (the merge gate's rule 1) use one statistic that returns the difference
between two detectors on the same images: both see the same resamples.

The interval is the percentile interval of :data:`RESAMPLES` resamples drawn from a fixed seed,
so the same inputs always give the same interval.
"""

# NumPy's stubs leave ArrayLike and several overloads (unique, bincount, nanpercentile, ...)
# partially unknown, which strict mode reports on every call.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false, reportUnknownParameterType=false

from __future__ import annotations

import warnings
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Final

import numpy as np
from numpy.typing import ArrayLike, NDArray

RESAMPLES: Final = 1000
LEVEL: Final = 0.95
SEED: Final = 20261208
CHUNK: Final = 50

Statistic = Callable[[NDArray[np.float64]], float | NDArray[np.float64]]


@dataclass(frozen=True, slots=True)
class Estimate:
    """A number with its 95% bootstrap interval and what it was measured on."""

    value: float
    low: float
    high: float
    n: int
    """Images with non-zero weight in the point estimate."""
    groups: int
    """Groups those images come from: the units the bootstrap resamples."""

    def to_dict(self) -> dict[str, float | int]:
        return {
            "value": self.value,
            "low": self.low,
            "high": self.high,
            "n": self.n,
            "groups": self.groups,
        }


class GroupResampler:
    """Draws weight vectors that resample whole groups, real and fake groups separately."""

    def __init__(self, groups: ArrayLike, labels: ArrayLike, seed: int = SEED) -> None:
        g = np.asarray(groups)
        y = np.asarray(labels)
        if g.ndim != 1 or g.shape != y.shape:
            raise ValueError("groups and labels must be 1-D and of the same length")
        codes = np.unique(g, return_inverse=True)[1].reshape(-1)
        n_groups = int(codes.max()) + 1 if len(codes) else 0
        label_of = np.full(n_groups, -1, dtype=np.int64)
        for code, label in zip(codes.tolist(), y.tolist(), strict=True):
            if label_of[code] not in (-1, label):
                raise ValueError(f"group {g[codes == code][0]!r} mixes labels")
            label_of[code] = label
        self.n: int = len(g)
        self.groups: int = n_groups
        self.seed: int = seed
        self._codes: NDArray[np.intp] = codes.astype(np.intp)
        self._strata: list[NDArray[np.intp]] = [
            np.flatnonzero(label_of == label).astype(np.intp) for label in np.unique(label_of)
        ]

    def codes_of(self, mask: NDArray[np.bool_]) -> NDArray[np.intp]:
        """The group codes of the images selected by ``mask``."""
        return self._codes[mask]

    def weights(self, resamples: int) -> Iterator[NDArray[np.float64]]:
        """``resamples`` weight vectors, one per resample, from the fixed seed."""
        rng = np.random.default_rng(self.seed)
        for start in range(0, resamples, CHUNK):
            size = min(CHUNK, resamples - start)
            counts = np.zeros((size, self.groups), dtype=np.float64)
            for members in self._strata:
                drawn = rng.integers(0, len(members), size=(size, len(members)))
                for row in range(size):
                    counts[row] += np.bincount(members[drawn[row]], minlength=self.groups)
            for row in range(size):
                yield counts[row][self._codes]


def interval(
    statistic: Statistic,
    resampler: GroupResampler,
    resamples: int = RESAMPLES,
    base: ArrayLike | None = None,
) -> list[Estimate]:
    """Point estimate and percentile interval of each output of ``statistic``.

    ``base`` restricts the evaluation to images with non-zero base weight (a slice); by default
    every image counts once. Resample weights multiply the base weight.
    """
    w0 = np.ones(resampler.n) if base is None else np.asarray(base, dtype=np.float64)
    point = np.atleast_1d(np.asarray(statistic(w0), dtype=np.float64))
    draws = np.empty((resamples, len(point)), dtype=np.float64)
    for i, w in enumerate(resampler.weights(resamples)):
        draws[i] = np.atleast_1d(np.asarray(statistic(w * w0), dtype=np.float64))
    tail = (1 - LEVEL) / 2 * 100
    with np.errstate(all="ignore"), warnings.catch_warnings():
        # a slice empty in every resample (all NaN) has a NaN interval, which is what we want
        warnings.simplefilter("ignore", RuntimeWarning)
        lows = np.nanpercentile(draws, tail, axis=0) if resamples else point
        highs = np.nanpercentile(draws, 100 - tail, axis=0) if resamples else point
    used = w0 > 0
    n = int(used.sum())
    groups = len(np.unique(resampler.codes_of(used)))
    return [
        Estimate(float(v), float(lo), float(hi), n, groups)
        for v, lo, hi in zip(
            point.tolist(), np.atleast_1d(lows).tolist(), np.atleast_1d(highs).tolist(), strict=True
        )
    ]
