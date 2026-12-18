"""The stacker fusion (mpaid.fusion.stacker) and its fitting (mpaid.fusion.fit)."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

import numpy as np
import pytest

from mpaid.fusion import fit
from mpaid.fusion import registry as fusions
from mpaid.fusion import stacker as st
from mpaid.fusion.base import Verdict, verdict_of
from mpaid.passes import registry as passes
from mpaid.passes.base import Family, PassMeta, PassResult


def _toy_regime(name: str, ai: float = 0.9, real: float = 0.1) -> st.Regime:
    models = {
        key: st.Model(weights=dict.fromkeys(key.split("+"), 1.0), bias=0.0, platt=(1.0, 0.0))
        for key in st.subsets(name)
    }
    return st.Regime(models, dict.fromkeys(st.PIXEL, 0.5), ai, real)


def _toy_params() -> st.Params:
    return st.Params({name: _toy_regime(name) for name in st.REGIMES})


def _results(*, small: bool = False, **scores: float | None) -> dict[str, PassResult]:
    return _results_of(scores, small=small)


def _results_of(scores: Mapping[str, float | None], *, small: bool) -> dict[str, PassResult]:
    out: dict[str, PassResult] = {}
    for c in st.COMPONENTS:
        meta = PassMeta(id=c.pass_id, version=c.version, family=Family.VFM, license="x")
        score = scores.get(c.pass_id)
        evidence = {"padded": small} if c.pass_id == st.ROUTER[0] else {}
        out[c.pass_id] = (
            meta.abstain("nothing") if score is None else meta.result(score, evidence=evidence)
        )
    return out


def _fuse(*, small: bool = False, **scores: float | None) -> PassResult:
    return _fuse_of(scores, small=small)


def _fuse_of(scores: Mapping[str, float | None], *, small: bool = False) -> PassResult:
    return st.Stacker(_toy_params()).fuse(_results_of(scores, small=small))


def test_all_missing_inputs_are_inconclusive_with_no_score() -> None:
    fused = _fuse()
    assert fused.score is None
    assert verdict_of(fused) is Verdict.INCONCLUSIVE


def test_a_single_survivor_never_says_ai_however_sure() -> None:
    for p in st.PIXEL:
        fused = _fuse_of({p: 0.999999})
        assert fused.score is not None
        assert fused.score > 0.99
        assert verdict_of(fused) is Verdict.INCONCLUSIVE, p
        assert fused.evidence["quorum"] == "1 of 2 independent votes"


def test_two_independent_votes_say_ai() -> None:
    two = _fuse(dda=0.99, cure=0.99)
    assert two.evidence["votes"] == ["dinov2", "pe_core"]
    assert verdict_of(two) is Verdict.AI


def test_the_regime_follows_the_routers_evidence() -> None:
    assert st.regime_of(_results(dda=0.5, small=True)) == "small"
    assert st.regime_of(_results(dda=0.5, small=False)) == "large"
    assert st.regime_of(_results(cure=0.5)) == "small"  # the router did not score


def test_a_large_input_uses_the_model_of_the_passes_that_scored() -> None:
    both = _fuse(cure=0.8, dda=0.6)
    assert both.evidence["regime"] == "large"
    assert both.evidence["model"] == "cure+dda"
    assert both.score == pytest.approx(st.sigmoid(st.logit(0.8) + st.logit(0.6)))


def test_a_small_input_ranks_by_cure_alone_when_cure_scored() -> None:
    fused = _fuse(small=True, cure=0.8, dda=0.6, community_forensics=0.99)
    assert fused.evidence["regime"] == "small"
    assert fused.evidence["model"] == "cure"
    assert fused.score == pytest.approx(0.8)
    without = _fuse(small=True, dda=0.6, community_forensics=0.7)
    assert without.evidence["model"] == "community_forensics+dda"
    assert st.subsets("small") == {
        "cure",
        "community_forensics",
        "dda",
        "community_forensics+dda",
    }
    assert len(st.subsets("large")) == 2 ** len(st.PIXEL) - 1


def test_a_signed_declaration_or_a_watermark_decides_ai_alone() -> None:
    for p in st.SHORT_CIRCUIT:
        fused = _fuse_of({p: 0.97, "cure": 0.01})
        assert verdict_of(fused) is Verdict.AI
        assert fused.score == pytest.approx(0.97)
        assert fused.evidence["short_circuit"] == [p]
    only = _fuse(c2pa=0.99)
    assert verdict_of(only) is Verdict.AI


def test_an_unsigned_label_is_one_vote_and_blocks_a_real_verdict() -> None:
    alone = _fuse(unsigned_metadata=0.95)
    assert alone.score == pytest.approx(0.95)
    assert verdict_of(alone) is Verdict.INCONCLUSIVE
    with_pixel = _fuse(unsigned_metadata=0.95, cure=0.99)
    assert verdict_of(with_pixel) is Verdict.AI
    low = _fuse(unsigned_metadata=0.95, cure=0.01, dda=0.01)
    assert verdict_of(low) is Verdict.INCONCLUSIVE


def test_low_scores_say_real_and_the_middle_is_inconclusive() -> None:
    assert verdict_of(_fuse(cure=0.01, dda=0.02)) is Verdict.REAL
    assert verdict_of(_fuse(cure=0.5)) is Verdict.INCONCLUSIVE


def test_each_regime_has_its_own_thresholds() -> None:
    params = st.Params(
        {"small": _toy_regime("small", real=0.3), "large": _toy_regime("large", real=0.05)}
    )
    results = {"cure": 0.2, "dda": 0.2}
    small = st.Stacker(params).fuse(_results(small=True, **results))
    large = st.Stacker(params).fuse(_results(small=False, **results))
    assert small.score == pytest.approx(0.2)  # CuRe alone, below the small regime's 0.3
    assert verdict_of(small) is Verdict.REAL
    assert large.score == pytest.approx(st.sigmoid(2 * st.logit(0.2)))  # about 0.059
    assert verdict_of(large) is Verdict.INCONCLUSIVE  # above the large regime's 0.05


def _json(params: st.Params) -> dict[str, Any]:
    return {
        "version": st.VERSION,
        "components": [
            {"pass_id": c.pass_id, "version": c.version, "variant": c.variant}
            for c in st.COMPONENTS
        ],
        "regimes": {
            name: {
                "models": {
                    key: {"weights": dict(m.weights), "bias": m.bias, "platt": list(m.platt)}
                    for key, m in regime.models.items()
                },
                "votes": dict(regime.votes),
                "thresholds": {"ai": regime.ai_threshold, "real": regime.real_threshold},
            }
            for name, regime in params.regimes.items()
        },
    }


def test_parameters_are_checked_when_they_load() -> None:
    good = _json(_toy_params())
    assert st.Params.from_json(good).regimes["small"].ai_threshold == 0.9
    with pytest.raises(ValueError, match="version"):
        st.Params.from_json({**good, "version": "0"})
    with pytest.raises(ValueError, match="other components"):
        st.Params.from_json({**good, "components": good["components"][1:]})
    with pytest.raises(ValueError, match="regimes"):
        st.Params.from_json({**good, "regimes": {"small": good["regimes"]["small"]}})
    small = good["regimes"]["small"]
    few = {**small, "models": {"cure": small["models"]["cure"]}}
    with pytest.raises(ValueError, match="one model per subset"):
        st.Params.from_json({**good, "regimes": {**good["regimes"], "small": few}})
    swapped = {**small, "thresholds": {"ai": 0.1, "real": 0.9}}
    with pytest.raises(ValueError, match="out of order"):
        st.Params.from_json({**good, "regimes": {**good["regimes"], "small": swapped}})


def test_logistic_regression_recovers_known_coefficients() -> None:
    rng = np.random.default_rng(0)
    x = rng.normal(size=(20_000, 2))
    p = 1 / (1 + np.exp(-(1.5 * x[:, 0] - 0.5 * x[:, 1] + 0.3)))
    y = (rng.random(20_000) < p).astype(np.float64)
    coef, bias = fit.logistic(x, y, np.ones(20_000), l2=0.0)
    assert coef == pytest.approx([1.5, -0.5], abs=0.06)
    assert bias == pytest.approx(0.3, abs=0.06)


def test_folds_keep_a_group_together_and_are_stable() -> None:
    groups = [7, 7, 8, 9, 7, 10]
    first = fit.folds(groups)
    assert first.tolist() == fit.folds(groups).tolist()
    assert len({int(first[i]) for i in (0, 1, 4)}) == 1
    assert set(fit.folds(range(1000)).tolist()) == set(range(fit.FOLDS))


def test_threshold_below_leaves_at_most_alpha_under_it() -> None:
    scores = np.arange(100, dtype=np.float64) / 100
    t = fit.threshold_below(scores, np.ones(100), 0.05)
    assert t == pytest.approx(0.05)
    assert (scores < t).mean() <= 0.05


def test_a_fit_on_synthetic_passes_loads_and_respects_its_budgets() -> None:
    rng = np.random.default_rng(1)
    n = 6_000
    labels = np.array([0, 1] * (n // 2), dtype=np.int64)
    small = rng.random(n) < 0.5
    scores: dict[str, np.ndarray] = {}
    for k, p in enumerate(st.PIXEL):
        signal = rng.normal(labels * (1.0 + k), 1.0)
        s = 1 / (1 + np.exp(-signal))
        s[rng.random(n) < 0.05] = np.nan  # abstentions
        scores[p] = s
    small |= np.isnan(scores["dda"])  # an image the router did not score is small
    params = fit.fit(scores, labels, np.ones(n), list(range(n)), small)
    loaded = st.Params.from_json(json.loads(json.dumps(params)))
    for regime in loaded.regimes.values():
        assert 0.0 <= regime.real_threshold <= regime.ai_threshold <= 1.0
    full = params["regimes"]["large"]["models"][st.subset_key(st.PIXEL)]
    weights = full["weights"]
    assert weights["dda"] > weights["cure"] > weights["community_forensics"] > 0
    assert set(params["regimes"]["small"]["models"]) == st.subsets("small")
    fused = []
    for i in range(n):
        present = {p: float(scores[p][i]) for p in st.PIXEL if scores[p][i] == scores[p][i]}
        results = _results_of(present, small=bool(small[i]))
        fused.append(st.Stacker(loaded).fuse(results))
    real_ai = np.mean(
        [verdict_of(f) is Verdict.AI for f, y in zip(fused, labels, strict=True) if y == 0]
    )
    assert real_ai <= 0.02  # 1% on out-of-fold scores, in-sample here


def test_a_held_out_real_set_raises_the_ai_threshold_to_its_own_budget() -> None:
    rng = np.random.default_rng(2)
    n = 6_000
    labels = np.array([0, 1] * (n // 2), dtype=np.int64)
    small = rng.random(n) < 0.3
    unusual = (labels == 0) & ~small & (rng.random(n) < 0.1)  # real images that look like fakes
    scores: dict[str, np.ndarray] = {}
    for k, p in enumerate(st.PIXEL):
        signal = rng.normal(labels * (1.0 + k) + unusual * 2.0, 1.0)
        scores[p] = 1 / (1 + np.exp(-signal))
    plain = fit.fit(scores, labels, np.ones(n), list(range(n)), small)
    held = fit.fit(scores, labels, np.ones(n), list(range(n)), small, {"unusual": unusual})
    thresholds = held["regimes"]["large"]["thresholds"]
    assert thresholds["usual_ai"] == pytest.approx(plain["regimes"]["large"]["thresholds"]["ai"])
    assert thresholds["margin"]["unusual"] > thresholds["usual_ai"]
    assert thresholds["ai"] == pytest.approx(thresholds["margin"]["unusual"])
    assert "unusual" not in held["regimes"]["small"]["thresholds"]["margin"]  # no image there
    loaded = st.Params.from_json(json.loads(json.dumps(held)))
    flagged = [
        st.Stacker(loaded).fuse(
            _results_of({p: float(scores[p][i]) for p in st.PIXEL}, small=False)
        )
        for i in np.flatnonzero(unusual)
    ]
    assert np.mean([f.score is not None and f.score > thresholds["ai"] for f in flagged]) <= 0.02


def test_the_registered_stacker_matches_the_passes_on_main() -> None:
    assert "stacker" in fusions.DEFAULT
    fusion = fusions.load_fusion("stacker")
    for c in fusion.meta.components:
        assert passes.load_pass(c.pass_id).meta.version == c.version, c.pass_id
    assert isinstance(fusion, st.Stacker)
    for regime in fusion.params.regimes.values():
        assert regime.ai_threshold >= regime.real_threshold
