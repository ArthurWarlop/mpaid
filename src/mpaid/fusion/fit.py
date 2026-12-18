"""Fitting the stacker's parameters on ``calib`` (:mod:`mpaid.fusion.stacker`).

Everything here is cheap and deterministic: weighted logistic regressions by Newton's method
with a small L2 penalty, folds by a hash of each image's group, and thresholds read from
out-of-fold scores. ``scripts/fit_fusion.py`` feeds it the cached pass results of ``calib``.
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

import hashlib
from collections.abc import Mapping, Sequence
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid.eval import metrics as mt
from mpaid.fusion import stacker as st

FOLDS: Final = 5
L2: Final = 1e-3
"""L2 penalty on the weights (not the bias), per unit of total sample weight."""
MAX_STEPS: Final = 100


def _sigmoid(x: NDArray[np.float64]) -> NDArray[np.float64]:
    e = np.exp(-np.abs(x))
    return np.where(x >= 0, 1 / (1 + e), e / (1 + e))


def logistic(
    x: NDArray[np.float64],
    y: NDArray[np.float64],
    w: NDArray[np.float64],
    l2: float = L2,
) -> tuple[NDArray[np.float64], float]:
    """Weighted L2-penalized logistic regression: ``(coefficients, bias)``."""
    n, d = x.shape
    a = np.hstack([x, np.ones((n, 1))])
    beta = np.zeros(d + 1)
    penalty = np.full(d + 1, l2 * float(w.sum()))
    penalty[-1] = 0.0
    for _ in range(MAX_STEPS):
        p = _sigmoid(a @ beta)
        gradient = a.T @ (w * (p - y)) + penalty * beta
        hessian = (a * (w * p * (1 - p))[:, None]).T @ a + np.diag(penalty) + 1e-9 * np.eye(d + 1)
        step = np.linalg.solve(hessian, gradient)
        beta -= step
        if float(np.max(np.abs(step))) < 1e-10:
            break
    return beta[:-1], float(beta[-1])


def folds(groups: Sequence[int], k: int = FOLDS) -> NDArray[np.int64]:
    """A fold per image, from a hash of its group: siblings never straddle two folds."""

    def fold(group: int) -> int:
        digest = hashlib.sha256(f"mpaid-fusion:{group}".encode()).digest()
        return int.from_bytes(digest[:8]) % k

    return np.array([fold(g) for g in groups], dtype=np.int64)


def threshold_below(scores: NDArray[np.float64], w: NDArray[np.float64], alpha: float) -> float:
    """The largest score ``t`` with at most ``alpha`` of the weight strictly below it."""
    order = np.argsort(scores, kind="stable")
    s, ws = scores[order], w[order] / float(w.sum())
    values, first = np.unique(s, return_index=True)
    below = np.concatenate([[0.0], np.cumsum(ws)])[first]
    return float(values[below <= alpha + 1e-12].max())


def _regime(
    name: str,
    z: Mapping[str, NDArray[np.float64]],
    scores: Mapping[str, NDArray[np.float64]],
    labels: NDArray[np.int64],
    weights: NDArray[np.float64],
    fold: NDArray[np.int64],
    design: st.Design = st.STACKER,
) -> dict[str, Any]:
    """One regime's regressions, votes and thresholds, from its rows only."""
    return regime_out_of_fold(name, z, scores, labels, weights, fold, design)[0]


def regime_out_of_fold(
    name: str,
    z: Mapping[str, NDArray[np.float64]],
    scores: Mapping[str, NDArray[np.float64]],
    labels: NDArray[np.int64],
    weights: NDArray[np.float64],
    fold: NDArray[np.int64],
    design: st.Design = st.STACKER,
) -> tuple[dict[str, Any], NDArray[np.float64]]:
    """One regime's parameters, and each of its rows' out-of-fold P(AI) (NaN if none scored)."""
    y = (labels == mt.FAKE).astype(np.float64)
    models: dict[str, Any] = {}
    routed = np.full(len(y), np.nan)  # each image's out-of-fold P(AI), from the model it uses
    scored = np.stack([~np.isnan(z[p]) for p in design.pixel], axis=1)
    use_of = [
        st.subset_key(design.used(name, [p for p, ok in zip(design.pixel, row, strict=True) if ok]))
        if row.any()
        else ""
        for row in scored
    ]
    for key in sorted(design.subsets(name)):
        subset = key.split("+")
        rows = np.all([~np.isnan(z[p]) for p in subset], axis=0)
        x = np.stack([z[p][rows] for p in subset], axis=1)
        yr, wr, fr = y[rows], weights[rows], fold[rows]
        raw = np.empty(int(rows.sum()))
        for k in range(FOLDS):
            train = fr != k
            coef, bias = logistic(x[train], yr[train], wr[train])
            raw[~train] = x[~train] @ coef + bias
        (a,), c = logistic(raw[:, None], yr, wr, l2=0.0)
        coef, bias = logistic(x, yr, wr)
        models[key] = {
            "weights": {p: float(v) for p, v in zip(subset, coef.tolist(), strict=True)},
            "bias": bias,
            "platt": [float(a), c],
            "images": int(rows.sum()),
        }
        mine = np.array([u == key for u in use_of]) & rows
        routed[mine] = _sigmoid(a * raw[mine[rows]] + c)
    ok = ~np.isnan(routed)
    real = ok & (y == 0)
    fake = ok & (y == 1)
    ai = mt.Scored(routed[ok], labels[ok]).threshold_at_fpr(st.AI_FPR, (weights * real)[ok])
    real_t = threshold_below(routed[fake], weights[fake], st.REAL_FNR)
    votes: dict[str, float] = {}
    for p in design.pixel:
        has = ~np.isnan(scores[p])
        votes[p] = mt.Scored(scores[p][has], labels[has]).threshold_at_fpr(
            st.VOTE_FPR, weights[has] * (y[has] == 0)
        )
    return {
        "models": models,
        "votes": votes,
        "thresholds": {"ai": float(min(max(ai, real_t), 1.0)), "real": real_t},
        "images": {"real": int((y == 0).sum()), "fake": int((y == 1).sum())},
    }, routed


def _probabilities(
    name: str,
    regime: Mapping[str, Any],
    z: Mapping[str, NDArray[np.float64]],
    design: st.Design = st.STACKER,
) -> NDArray[np.float64]:
    """Each row's P(AI) under one fitted regime's models, NaN where no pixel pass scored."""
    models = st.Regime.from_json(name, regime, design).models
    out = np.full(len(next(iter(z.values()))), np.nan)
    for i in range(len(out)):
        present = {p: float(v[i]) for p, v in z.items() if v[i] == v[i]}
        use = design.used(name, list(present))
        if use:
            out[i] = models[st.subset_key(use)].probability(present)
    return out


def margin(
    name: str,
    z: Mapping[str, NDArray[np.float64]],
    scores: Mapping[str, NDArray[np.float64]],
    labels: NDArray[np.int64],
    weights: NDArray[np.float64],
    fold: NDArray[np.int64],
    held_out: Mapping[str, NDArray[np.bool_]],
    design: st.Design = st.STACKER,
) -> dict[str, float]:
    """Per real set held out of a refit, the P(AI) above which at most :data:`st.AI_FPR` of it lies.

    The regime is refitted without the set's images, and the set is scored by that refit: a stand-in
    for a source of real images that ``calib`` does not have. Sets with no real image in the regime
    are skipped.
    """
    out: dict[str, float] = {}
    for set_name, mask in held_out.items():
        held = mask & (labels != mt.FAKE)
        if not held.any():
            continue
        keep = ~mask
        refit = _regime(
            name,
            {p: v[keep] for p, v in z.items()},
            {p: v[keep] for p, v in scores.items()},
            labels[keep],
            weights[keep],
            fold[keep],
            design,
        )
        p_ai = _probabilities(name, refit, {p: v[held] for p, v in z.items()}, design)
        ok = ~np.isnan(p_ai)
        if ok.any():
            out[set_name] = float(np.quantile(p_ai[ok], 1 - st.AI_FPR, method="higher"))
    return out


def fit(
    scores: Mapping[str, NDArray[np.float64]],
    labels: NDArray[np.int64],
    weights: NDArray[np.float64],
    groups: Sequence[int],
    small: NDArray[np.bool_],
    held_out: Mapping[str, NDArray[np.bool_]] | None = None,
    design: st.Design = st.STACKER,
) -> dict[str, Any]:
    """The parameters of :class:`~mpaid.fusion.stacker.Stacker`, as its JSON holds them.

    ``scores`` holds each pixel pass's P(AI) per image, NaN where it abstained; ``weights``
    balance the classes (and tracks) as the caller wants; ``small`` routes each image to the
    small-input regime (:func:`mpaid.fusion.stacker.regime_of`). ``held_out`` names sets of real
    images that stand in for unseen sources: each regime's AI threshold is raised, if needed, so
    that a refit without a set calls at most :data:`st.AI_FPR` of it AI (:func:`margin`).
    """
    fold = folds(groups)
    z = {
        p: np.array([st.logit(float(v)) if v == v else np.nan for v in scores[p]])
        for p in design.pixel
    }
    regimes: dict[str, Any] = {}
    for name in design.regimes:
        rows = small if name == "small" else ~small if name == "large" else np.ones_like(small)
        args = (
            {p: v[rows] for p, v in z.items()},
            {p: v[rows] for p, v in scores.items()},
            labels[rows],
            weights[rows],
            fold[rows],
        )
        regimes[name] = _regime(name, *args, design)
        if held_out:
            sets = margin(name, *args, {k: v[rows] for k, v in held_out.items()}, design)
            thresholds = regimes[name]["thresholds"]
            thresholds["usual_ai"] = thresholds["ai"]
            thresholds["margin"] = sets
            thresholds["ai"] = float(max([thresholds["ai"], *sets.values()]))
    return {
        "version": design.version,
        "components": [
            {"pass_id": c.pass_id, "version": c.version, "variant": c.variant}
            for c in design.components
        ],
        "regimes": regimes,
    }
