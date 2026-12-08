"""The leaderboard is built from the val reports and kept current (mpaid.eval.leaderboard)."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from mpaid.eval import leaderboard as lb

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "leaderboard.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("leaderboard_script", SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _estimate(value: float, n: int = 100, groups: int = 90) -> dict[str, Any]:
    return {"value": value, "low": value - 0.01, "high": value + 0.01, "n": n, "groups": groups}


def _report(detector: str, track: str, primary: float) -> dict[str, Any]:
    summary = {m: _estimate(primary) for m in lb.METRICS}
    summary["roc_auc"] = _estimate(0.9, n=31_726, groups=30_000)
    summary["macro_tpr_unseen"] = {"value": float("nan"), "low": None, "high": None, "n": 0}
    return {
        "benchmark_version": "1.0.0",
        "split": "val",
        "track": track,
        "detector": detector,
        "excluded_datasets": ["synthbuster"] if detector == "b" else [],
        "resamples": 1000,
        "macro_families": ["FLUX", "Midjourney"],
        "pass_version": "1",
        "summary": summary,
    }


def _write(results: Path, detector: str, track: str, primary: float) -> None:
    path = results / "eval" / detector / f"val-{track}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_report(detector, track, primary)))


def test_rows_are_ordered_by_track_then_primary_metric(tmp_path: Path) -> None:
    results = tmp_path / "results"
    _write(results, "a", "clean", 0.5)
    _write(results, "a", "robust", 0.3)
    _write(results, "b", "robust", 0.6)
    table = lb.rows(lb.reports(results), tmp_path)
    assert [(r["track"], r["detector"]) for r in table] == [
        ("robust", "b"),
        ("robust", "a"),
        ("clean", "a"),
    ]
    assert table[0]["report"] == "results/eval/b/val-robust.md"
    assert table[0]["metrics"]["macro_tpr_unseen"]["value"] is None
    assert table[0]["metrics"]["roc_auc"]["value"] == 0.9  # full precision: rounding is display
    json.loads(lb.to_json(table))  # NaN never reaches the JSON


def test_the_section_shows_every_number_with_its_interval(tmp_path: Path) -> None:
    results = tmp_path / "results"
    _write(results, "a", "robust", 0.3)
    _write(results, "b", "robust", 0.6)
    text = lb.to_markdown(lb.rows(lb.reports(results), tmp_path), {"a": "MIT"})
    assert "**Robust track (primary)**: benchmark 1.0.0, `val`, 31,726 images" in text
    assert "**60.0 [59.0, 61.0]**" in text
    assert "(excl. synthbuster)" in text
    assert "| MIT |" in text
    assert "| ? |" in text
    assert "Clean" not in text


def test_a_value_on_a_rounding_edge_reads_as_in_its_report(tmp_path: Path) -> None:
    results = tmp_path / "results"
    _write(results, "a", "metadata", 0.0745026)
    text = lb.to_markdown(lb.rows(lb.reports(results), tmp_path), {})
    assert "**7.5 [6.5, 8.5]**" in text
    assert "not comparable" in text


def test_the_readme_section_is_replaced_between_the_markers() -> None:
    readme = f"intro\n{lb.START}\nold\n{lb.END}\noutro\n"
    assert lb.replace_section(readme, "new\n") == f"intro\n{lb.START}\nnew\n{lb.END}\noutro\n"
    with pytest.raises(ValueError, match="exactly once"):
        lb.replace_section("no markers", "x")


def test_no_reports_means_no_results_yet(tmp_path: Path) -> None:
    assert lb.to_markdown(lb.rows(lb.reports(tmp_path), tmp_path), {}) == lb.EMPTY + "\n"


def test_the_committed_leaderboard_matches_the_reports() -> None:
    script = _load()
    stale = [
        str(path.relative_to(REPO))
        for path, text in script.rendered().items()
        if not path.exists() or path.read_text() != text
    ]
    assert not stale, f"rerun `uv run python scripts/leaderboard.py write`: {stale}"
