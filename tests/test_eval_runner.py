"""Slicing and the evaluation runner (mpaid.eval.slices, mpaid.eval.runner)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from mpaid import benchmark
from mpaid.eval import runner, slices
from mpaid.paths import DATA_ROOT_ENV_VAR

REPO = Path(__file__).resolve().parents[1]


def _rows(seed: int = 0) -> list[dict[str, Any]]:
    rng = np.random.default_rng(seed)
    spec = [
        ("fake", "seen", "flux", None, None, "ds-a", 300),
        ("fake", "unseen", "veo", None, None, "ds-b", 200),
        ("fake", "seen", "tiny", None, None, "ds-a", 20),
        ("real", "seen", None, "imagenet", None, "ds-a", 400),
        ("real", "unseen", None, "docci", None, "ds-b", 300),
        ("real", "hard-negative", None, None, "screenshot", "ds-c", 150),
        ("fake", "reference", None, None, None, "ds-r", 100),
        ("real", "reference", None, "ref", None, "ds-r", 100),
    ]
    rows: list[dict[str, Any]] = []
    for label, role, family, source, hard, dataset, n in spec:
        for _ in range(n):
            plan = [{"op": "blur"}, {"op": "jpeg", "quality": int(rng.integers(50, 96))}]
            rows.append(
                {
                    "image_id": rng.bytes(8).hex(),
                    "label": label,
                    "role": role,
                    "family": family,
                    "source": source,
                    "hard_negative": hard,
                    "dataset": dataset,
                    "group": len(rows),
                    "ops": slices._robust_ops(json.dumps(plan)),
                }
            )
    rows.sort(key=lambda r: r["image_id"])
    return rows


def _scores(table: slices.Table, separation: float, seed: int = 1) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    s = np.clip(rng.normal(0.3 + separation * table.labels, 0.15), 0, 1)
    return dict(zip(table.image_id, s.tolist(), strict=True))


def test_a_hard_negative_category_of_two_datasets_has_a_slice_for_each() -> None:
    rows = _rows()
    for k, r in enumerate(r for r in rows if r["role"] == "hard-negative"):
        r["dataset"] = "ds-c" if k % 3 else "ds-d"
    sizes = {
        s.name: int(s.mask.sum())
        for s in slices._table("val", "robust", rows).slices
        if s.kind == "hard-negative"
    }
    assert sizes == {"screenshot": 150, "screenshot (ds-c)": 100, "screenshot (ds-d)": 50}


def test_slices_cover_roles_and_degradations() -> None:
    table = slices._table("val", "robust", _rows())
    kinds = {(sl.kind, sl.name) for sl in table.slices}
    assert ("family", "flux") in kinds
    assert ("source", "docci (unseen)") in kinds
    assert ("hard-negative", "screenshot") in kinds
    assert ("reference", "ds-r fake") in kinds
    assert ("degradation", "blur") in kinds
    assert table.main.sum() == 300 + 200 + 20 + 400 + 300
    for sl in table.slices:
        assert set(table.labels[sl.mask].tolist()) == {1 if sl.label == "fake" else 0}


def test_a_perfect_detector_and_a_chance_one() -> None:
    table = slices._table("val", "robust", _rows())
    good = runner.evaluate(table, _scores(table, 0.7), detector="good", resamples=100)
    s = good["summary"]
    assert s["macro_tpr_at_1pct_fpr"]["value"] > 0.95
    assert s["roc_auc"]["value"] > 0.99
    assert good["macro_families"] == ["flux", "veo"]  # "tiny" has fewer than MIN_FAMILY
    chance = runner.evaluate(table, _scores(table, 0.0), detector="chance", resamples=100)
    c = chance["summary"]
    assert abs(c["roc_auc"]["value"] - 0.5) < 0.05
    assert c["macro_tpr_at_1pct_fpr"]["value"] < 0.05
    assert chance["benchmark_version"] == benchmark.VERSION
    by_name = {sl["name"]: sl for sl in chance["slices"]}
    assert by_name["screenshot"]["metric"] == "fpr"
    assert by_name["flux"]["n"] == 300
    assert by_name["veo"]["role"] == "unseen"
    assert c["macro_tpr_seen"]["n"] == 300 + 700  # flux fakes and main-pool reals
    assert "**Macro TPR at 1% FPR**" in runner.to_markdown(chance)


def test_the_result_is_deterministic_and_json_safe() -> None:
    table = slices._table("val", "robust", _rows())
    sc = _scores(table, 0.3)
    a = runner.evaluate(table, sc, detector="x", resamples=50)
    b = runner.evaluate(table, sc, detector="x", resamples=50)
    assert a == b
    json.dumps(a)


def test_missing_scores_are_an_error() -> None:
    table = slices._table("val", "robust", _rows())
    sc = _scores(table, 0.3)
    sc.pop(table.image_id[0])
    with pytest.raises(ValueError, match="have no score"):
        runner.evaluate(table, sc, detector="x", resamples=10)


def test_excluded_datasets_are_left_out_everywhere() -> None:
    table = slices._table("val", "robust", _rows())
    res = runner.evaluate(
        table, _scores(table, 0.3), detector="x", exclude_datasets=["ds-b"], resamples=20
    )
    names = {sl["name"] for sl in res["slices"]}
    assert "veo" not in names
    assert "docci (unseen)" not in names
    assert res["macro_families"] == ["flux"]
    assert res["excluded_datasets"] == ["ds-b"]


def test_test_sealed_is_refused_outside_the_release_workflow(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv(slices.RELEASE_ENV_VAR, raising=False)
    for split in ("test_sealed", "fresh"):
        with pytest.raises(PermissionError, match="release workflow"):
            slices.load(REPO / "manifests", split, "metadata")


def test_the_committed_val_table_loads() -> None:
    table = slices.load(REPO / "manifests", "val", "robust")
    assert table.n > 30_000
    assert len(set(table.image_id)) == table.n
    names = {sl.name for sl in table.slices if sl.kind == "family"}
    assert {"nano-banana", "gpt-image", "flux"} <= names
    assert any(sl.kind == "degradation" for sl in table.slices)
    metadata = slices.load(REPO / "manifests", "val", "metadata")
    assert metadata.n > table.n
    assert not any(sl.kind == "degradation" for sl in metadata.slices)


def test_tri_state_verdicts_are_reported_only_when_given() -> None:
    table = slices._table("val", "robust", _rows())
    scores = _scores(table, 0.7)
    plain = runner.evaluate(table, scores, detector="p", resamples=20)
    assert "tri_state" not in plain
    # fakes: called AI; real images: half called real, half inconclusive; one real called AI
    verdicts: dict[str, str] = {}
    first_real = True
    for i, (image_id, label) in enumerate(zip(table.image_id, table.labels, strict=True)):
        if label == 1:
            verdicts[image_id] = "ai"
        elif first_real and table.main[i]:
            verdicts[image_id] = "ai"
            first_real = False
        else:
            verdicts[image_id] = "real" if i % 2 else "inconclusive"
    fused = runner.evaluate(table, scores, detector="f", resamples=20, verdicts=verdicts)
    tri = fused["tri_state"]
    main = table.main.astype(bool)
    fake = (table.labels == 1) & main
    real = ~(table.labels == 1) & main
    assert tri["ai_rate_fake"]["value"] == 1.0
    assert tri["real_rate_fake"]["value"] == 0.0
    assert tri["ai_rate_real"]["value"] == pytest.approx(1 / real.sum())
    assert tri["ai_rate_real"]["n"] == real.sum()
    decided = sum(
        verdicts[i] != "inconclusive" for i, m in zip(table.image_id, main, strict=True) if m
    )
    assert tri["coverage"]["value"] == pytest.approx(decided / main.sum())
    assert tri["accuracy_decided"]["value"] == pytest.approx((decided - 1) / decided)
    assert tri["accuracy_decided"]["n"] == decided
    assert fake.sum() == tri["ai_rate_fake"]["n"]
    assert "Tri-state verdicts" in runner.to_markdown(fused)
    # the scores' numbers are the same with or without verdicts
    assert fused["summary"] == plain["summary"]


def test_every_image_needs_a_valid_verdict() -> None:
    table = slices._table("val", "robust", _rows())
    scores = _scores(table, 0.7)
    verdicts = dict.fromkeys(table.image_id, "ai")
    with pytest.raises(ValueError, match="unknown verdicts"):
        runner.evaluate(
            table,
            scores,
            detector="f",
            resamples=0,
            verdicts={**verdicts, table.image_id[0]: "maybe"},
        )
    del verdicts[table.image_id[0]]
    with pytest.raises(ValueError, match="have no verdict"):
        runner.evaluate(table, scores, detector="f", resamples=0, verdicts=verdicts)


def test_sealed_pixel_tracks_are_read_from_the_data_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(DATA_ROOT_ENV_VAR, str(tmp_path))
    record = slices.tracks_record(REPO / "manifests", "test_sealed")
    assert record == tmp_path / "derived" / "test_sealed-tracks.parquet"
    assert slices.tracks_record(REPO / "manifests", "val") == REPO / "manifests" / "tracks.parquet"
    monkeypatch.setenv(slices.RELEASE_ENV_VAR, "1")
    with pytest.raises(FileNotFoundError, match="not built"):
        slices.load(REPO / "manifests", "test_sealed", "robust")
