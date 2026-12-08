"""Evaluation metrics and the grouped bootstrap (mpaid.eval)."""

from __future__ import annotations

import math

import numpy as np
import pytest

from mpaid.eval import bootstrap as bs
from mpaid.eval import metrics as mt


def _brute_auc(s: np.ndarray, y: np.ndarray) -> float:
    pos, neg = s[y == 1], s[y == 0]
    wins = (pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()
    return float(wins / (len(pos) * len(neg)))


def test_auc_matches_pairwise_counting_with_ties() -> None:
    rng = np.random.default_rng(0)
    s = np.round(rng.random(300), 1)  # many ties
    y = (rng.random(300) < 0.4).astype(int)
    assert mt.Scored(s, y).roc_auc() == pytest.approx(_brute_auc(s, y))


def test_weights_act_like_repeated_images() -> None:
    rng = np.random.default_rng(1)
    s = np.round(rng.random(200), 2)
    y = (rng.random(200) < 0.5).astype(int)
    w = rng.integers(0, 4, 200)
    rep = mt.Scored(np.repeat(s, w), np.repeat(y, w))
    sc = mt.Scored(s, y)
    assert sc.roc_auc(w) == pytest.approx(rep.roc_auc())
    for alpha in (0.0, 0.01, 0.05, 0.3):
        assert sc.threshold_at_fpr(alpha, w) == rep.threshold_at_fpr(alpha)
        assert sc.tpr_at_fpr(alpha, w) == pytest.approx(rep.tpr_at_fpr(alpha))
    assert sc.brier(w) == pytest.approx(rep.brier())
    assert sc.ece(w) == pytest.approx(rep.ece())


def test_threshold_never_exceeds_the_budget_even_with_ties() -> None:
    # a saturated detector: half the real images score exactly 1.0
    s = np.array([1.0] * 50 + [0.2] * 50 + [1.0] * 100)
    y = np.array([0] * 100 + [1] * 100)
    sc = mt.Scored(s, y)
    t = sc.threshold_at_fpr(0.01)
    tpr, fpr = sc.rates(t)
    assert fpr <= 0.01
    assert tpr == 0.0  # the fakes tie with the false positives, so none can be called


def test_tpr_at_fpr_on_a_simple_case() -> None:
    reals = np.linspace(0.0, 0.99, 100)  # 0.00, 0.01, ..., 0.99
    fakes = np.array([0.985, 0.995, 0.5, 0.2])
    sc = mt.Scored(np.concatenate([reals, fakes]), [0] * 100 + [1] * 4)
    # 1% of 100 reals: one may be above the threshold, so t = 0.98 (only 0.99 above it)
    assert sc.threshold_at_fpr(0.01) == pytest.approx(0.98)
    assert sc.tpr_at_fpr(0.01) == pytest.approx(0.5)
    assert sc.threshold_at_fpr(0.0) == pytest.approx(0.99)
    assert sc.tpr_at_fpr(0.0) == pytest.approx(0.25)
    assert sc.threshold_at_fpr(1.0) == -math.inf


def test_share_above_gives_per_slice_rates() -> None:
    s = np.array([0.9, 0.1, 0.8, 0.7, 0.2, 0.95])
    y = np.array([1, 1, 1, 1, 0, 0])
    codes = np.array([0, 0, 1, 1, 2, -1])
    out = mt.Scored(s, y).share_above(0.5, codes, 4)
    assert out[:3].tolist() == [0.5, 1.0, 0.0]
    assert math.isnan(out[3])


def test_calibration_and_balanced_accuracy() -> None:
    sc = mt.Scored([0.0, 1.0, 0.0, 1.0], [0, 1, 0, 1])
    assert sc.brier() == 0.0
    assert sc.ece() == 0.0
    assert sc.balanced_accuracy(0.5) == 1.0
    flat = mt.Scored([0.5] * 4, [0, 1, 0, 0])
    assert flat.brier() == pytest.approx(0.25)
    assert flat.ece() == pytest.approx(0.25)  # one bin: mean label 0.25, mean score 0.5


def test_coverage_accuracy() -> None:
    cov, acc = mt.coverage_accuracy([1, 0, -1, 1], [1, 1, 0, 1])
    assert cov == pytest.approx(0.75)
    assert acc == pytest.approx(2 / 3)


def test_inputs_are_checked() -> None:
    with pytest.raises(ValueError, match=r"\[0, 1\]"):
        mt.Scored([1.5], [1])
    with pytest.raises(ValueError, match="labels"):
        mt.Scored([0.5], [2])
    with pytest.raises(ValueError, match="non-negative"):
        mt.Scored([0.5], [1]).brier([-1.0])


def test_resampler_draws_whole_groups_per_label() -> None:
    groups = np.array([0, 0, 0, 1, 2, 2, 3])
    labels = np.array([1, 1, 1, 1, 0, 0, 0])
    rs = bs.GroupResampler(groups, labels)
    for w in rs.weights(20):
        assert w[0] == w[1] == w[2]  # one group, one weight
        assert w[4] == w[5]
        assert w[0] + w[3] == 2  # two fake groups drawn
        assert w[4] + w[6] == 2  # two real groups drawn


def test_a_group_mixing_labels_is_refused() -> None:
    with pytest.raises(ValueError, match="mixes"):
        bs.GroupResampler([0, 0], [0, 1])


def test_interval_is_deterministic_and_covers_the_point() -> None:
    rng = np.random.default_rng(2)
    n = 2000
    y = (rng.random(n) < 0.5).astype(int)
    s = np.clip(rng.normal(0.4 + 0.2 * y, 0.15), 0, 1)
    groups = np.arange(n) // 2 * 2 + y  # pairs of same-label images
    sc = mt.Scored(s, y)
    rs = bs.GroupResampler(groups, y)
    a = bs.interval(sc.roc_auc, rs, resamples=200)
    b = bs.interval(sc.roc_auc, rs, resamples=200)
    assert a == b
    (est,) = a
    assert est.low < est.value < est.high
    assert est.high - est.low < 0.06
    assert est.n == n
    assert est.groups == len(np.unique(groups))


def test_paired_difference_of_a_detector_with_itself_is_zero() -> None:
    rng = np.random.default_rng(3)
    y = (rng.random(500) < 0.5).astype(int)
    s = np.clip(rng.normal(0.4 + 0.2 * y, 0.2), 0, 1)
    a, b = mt.Scored(s, y), mt.Scored(s, y)
    rs = bs.GroupResampler(np.arange(500), y)
    (d,) = bs.interval(lambda w: b.tpr_at_fpr(0.01, w) - a.tpr_at_fpr(0.01, w), rs, 100)
    assert (d.value, d.low, d.high) == (0.0, 0.0, 0.0)


def test_interval_on_a_slice_and_vector_statistics() -> None:
    y = np.array([1, 1, 0, 0, 1, 0])
    s = np.array([0.9, 0.8, 0.1, 0.2, 0.3, 0.7])
    sc = mt.Scored(s, y)
    rs = bs.GroupResampler(np.arange(6), y)
    base = np.array([1, 1, 1, 1, 0, 0])
    (auc,) = bs.interval(sc.roc_auc, rs, 50, base=base)
    assert auc.value == 1.0
    assert auc.n == 4
    out = bs.interval(lambda w: np.array([sc.brier(w), sc.ece(w)]), rs, 50)
    assert len(out) == 2
