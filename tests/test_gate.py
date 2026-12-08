"""The merge gate (mpaid.eval.gate)."""

from __future__ import annotations

from typing import Any

import numpy as np

from mpaid.eval import gate, slices


def _world() -> slices.Table:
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
                    "dataset": "ds",
                    "group": len(rows),
                    "ops": [],
                }
            )
    rows.sort(key=lambda r: r["image_id"])
    return slices._table("val", "robust", rows)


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
    assert set(_rule(res, 2)["failed"]) == {"veo", "unseen fake"}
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
