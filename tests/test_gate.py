"""The merge gate (mpaid.eval.gate)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest

from mpaid.eval import gate, slices


def _world(track: str = "robust") -> slices.Table:
    rng = np.random.default_rng(0)
    spec = [
        ("fake", "seen", "flux", None, None, 900),
        ("fake", "unseen", "veo", None, None, 700),
        ("real", "seen", None, "imagenet", None, 1500),
        ("real", "unseen", None, "docci", None, 1000),
        ("real", "hard-negative", None, None, "screenshot", 600),
    ]
    rows: list[dict[str, Any]] = []
    for label, role, family, source, hard, n in spec:
        for _ in range(n):
            rows.append(
                {
                    "image_id": rng.bytes(8).hex(),
                    "label": label,
                    "role": role,
                    "family": family,
                    "source": source,
                    "hard_negative": hard,
                    "dataset": "gen" if family == "veo" else "ds",
                    "group": len(rows),
                    "ops": [],
                }
            )
    rows.sort(key=lambda r: r["image_id"])
    return slices._table("val", track, rows)


def _scores(table: slices.Table, shift: dict[str, float], seed: int = 1) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    s = rng.normal(0.35 + 0.25 * table.labels, 0.12)
    for sl in table.slices:
        if sl.name in shift:
            s = s + shift[sl.name] * sl.mask
    return dict(zip(table.image_id, np.clip(s, 0, 1).tolist(), strict=True))


def _rule(result: dict[str, Any], n: int) -> dict[str, Any]:
    return next(r for r in result["rules"] if r["rule"] == n)


BETTER = {"flux": 0.1, "veo": 0.1, "seen real": -0.1, "unseen real": -0.1, "screenshot": -0.1}


def test_a_clear_improvement_passes_the_detection_rules() -> None:
    table = _world()
    base = _scores(table, {})
    cand = _scores(table, BETTER)
    res = gate.compare(table, base, cand, resamples=200)
    # the toy scores are not calibrated, so rule 4 is tested on its own below
    assert all(_rule(res, n)["passed"] for n in (1, 2, 3, 5)), res["rules"]
    assert _rule(res, 1)["change"]["low"] > 0
    assert res["passed"] == _rule(res, 4)["passed"]
    text = gate.to_markdown(res)
    assert "| 1 | macro TPR at 1% FPR improves" in text
    assert text.splitlines()[0] in ("## Merge gate: **PASSED**", "## Merge gate: **FAILED**")


def test_no_change_fails_rule_1() -> None:
    table = _world()
    base = _scores(table, {})
    res = gate.compare(table, base, base, resamples=100)
    assert not _rule(res, 1)["passed"]
    assert _rule(res, 2)["passed"]
    assert _rule(res, 3)["passed"]


def test_a_slice_that_loses_fails_rule_2() -> None:
    table = _world()
    base = _scores(table, {})
    cand = _scores(table, {"flux": 0.2, "veo": -0.15})
    res = gate.compare(table, base, cand, resamples=200)
    assert set(_rule(res, 2)["failed"]) == {"veo", "unseen fake", "gen fake"}
    assert not res["passed"]


def test_more_false_positives_on_hard_negatives_fail_rule_3() -> None:
    table = _world()
    base = _scores(table, {})
    cand = _scores(table, {**BETTER, "screenshot": 0.15})
    res = gate.compare(table, base, cand, resamples=200)
    assert _rule(res, 3)["failed"] == ["screenshot"]


def test_runtime_rule() -> None:
    table = _world()
    base = _scores(table, {})
    cand = _scores(table, BETTER)
    slow = gate.compare(table, base, cand, runtime=(100, 130), resamples=50)
    assert not _rule(slow, 5)["passed"]
    ok = gate.compare(table, base, cand, runtime=(100, 130), runtime_justified=True, resamples=50)
    assert _rule(ok, 5)["passed"]
    assert "x1.30 (justified)" in gate.to_markdown(ok)


def test_worse_calibration_fails_rule_4() -> None:
    table = _world()
    base = _scores(table, {})
    squeezed = {k: v * 0.1 for k, v in base.items()}  # same ranking, all near 0
    res = gate.compare(table, base, squeezed, resamples=50)
    assert not _rule(res, 4)["passed"]
    assert abs(_rule(res, 1)["change"]["value"]) < 1e-9  # ranking unchanged


def test_a_margin_makes_rule_1_a_non_inferiority_check() -> None:
    table = _world()
    base = _scores(table, {})
    same = gate.compare(table, base, base, resamples=100, margin=0.005)
    assert _rule(same, 1)["passed"]
    assert "loses at most 0.5 points" in _rule(same, 1)["check"]
    worse = _scores(table, {"flux": -0.1, "veo": -0.1})
    lost = gate.compare(table, base, worse, resamples=100, margin=0.005)
    assert not _rule(lost, 1)["passed"]


def test_excluded_datasets_count_for_neither_side() -> None:
    table = _world()
    base = _scores(table, {})
    cand = _scores(table, {"veo": -0.3})  # veo is the only family of dataset "gen"
    kept = gate.compare(table, base, cand, resamples=100)
    assert "veo" in _rule(kept, 2)["failed"]
    left = gate.compare(table, base, cand, resamples=100, exclude_datasets=["gen"])
    assert left["n"] == table.n - 700
    assert left["excluded_datasets"] == ["gen"]
    assert "veo" not in {x["name"] for x in left["slices"]}
    assert _rule(left, 2)["passed"]
    assert "Left out (contamination): gen." in gate.to_markdown(left)


def test_the_fusion_rule_needs_parity_everywhere_and_a_gain_somewhere() -> None:
    tables = {t: _world(t) for t in gate.FUSION_TRACKS}
    base = {t: _scores(tables[t], {}) for t in gate.FUSION_TRACKS}
    gain = {**base, "metadata": _scores(tables["metadata"], BETTER)}
    ok = gate.compare_fusion(tables, base, gain, resamples=100)
    assert ok["kind"] == "fusion"
    assert ok["passed"], {t: ok["tracks"][t]["rules"] for t in gate.FUSION_TRACKS}
    assert [r["rule"] for r in ok["tracks"]["metadata"]["rules"]] == [1, 2, 3]
    assert [r["rule"] for r in ok["tracks"]["metadata"]["not_gated"]] == [4, 5]
    assert "## Merge gate, fusion rule: **PASSED**" in gate.fusion_markdown(ok)
    flat = gate.compare_fusion(tables, base, base, resamples=100)
    assert not flat["passed"]  # no gain anywhere
    assert all(flat["tracks"][t]["passed"] for t in gate.FUSION_TRACKS)
    assert flat["gain"]["gained"] == []
    assert "Gain: **fail**" in gate.fusion_markdown(flat)
    worse = {**gain, "robust": _scores(tables["robust"], {"flux": -0.1, "veo": -0.1})}
    lost = gate.compare_fusion(tables, base, worse, resamples=100)
    assert not lost["tracks"]["robust"]["passed"]
    assert not lost["passed"]


@pytest.mark.parametrize(
    ("track", "gained"), [("robust", True), ("clean", False), ("metadata", True)]
)
def test_the_gain_may_be_on_the_robust_track_or_the_originals(
    track: str, gained: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(gate, "MAX_ECE_INCREASE", 1.0)  # the toy scores are not calibrated
    tables = {t: _world(t) for t in gate.FUSION_TRACKS}
    base = {t: _scores(tables[t], {}) for t in gate.FUSION_TRACKS}
    cand = {**base, track: _scores(tables[track], BETTER)}
    res = gate.compare_fusion(tables, base, cand, resamples=100)
    assert all(res["tracks"][t]["passed"] for t in gate.FUSION_TRACKS)
    assert res["gain"]["gained"] == ([track] if gained else [])
    assert res["passed"] is gained


def test_a_gain_on_the_robust_track_does_not_excuse_a_loss_on_the_originals() -> None:
    tables = {t: _world(t) for t in gate.FUSION_TRACKS}
    base = {t: _scores(tables[t], {}) for t in gate.FUSION_TRACKS}
    cand = {
        **base,
        "robust": _scores(tables["robust"], BETTER),
        "metadata": _scores(tables["metadata"], {"flux": -0.1, "veo": -0.1}),
    }
    res = gate.compare_fusion(tables, base, cand, resamples=100)
    assert res["gain"]["passed"]
    assert not _rule(res["tracks"]["metadata"], 1)["passed"]
    assert not res["passed"]


def test_a_fusion_may_not_trade_a_slice_of_the_originals_for_its_gain() -> None:
    tables = {t: _world(t) for t in gate.FUSION_TRACKS}
    base = {t: _scores(tables[t], {}) for t in gate.FUSION_TRACKS}
    for shift, rule, name in (
        ({"flux": 0.3, "veo": -0.1}, 2, "veo"),
        ({**BETTER, "screenshot": 0.3}, 3, "screenshot"),
    ):
        cand = {**base, "metadata": _scores(tables["metadata"], shift)}
        res = gate.compare_fusion(tables, base, cand, resamples=100)
        originals = res["tracks"]["metadata"]
        assert _rule(originals, 1)["passed"]  # better on average
        assert name in _rule(originals, rule)["failed"]
        assert not originals["passed"]
        assert not res["passed"]
        assert f"| {name} |" in gate.fusion_markdown(res)
