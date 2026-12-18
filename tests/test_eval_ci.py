"""Tests for mpaid.eval.ci, the detection check CI runs on the reference Mac."""

from __future__ import annotations

import json
from pathlib import Path
from types import ModuleType

import pytest
import yaml

from mpaid.eval import ci

REPO = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("paths", "expected"),
    [
        (["src/mpaid/passes/dda.py"], True),
        (["README.md", "src/mpaid/fusion/stack.py"], True),
        (["src/mpaid/image.py"], True),
        (["src/mpaid/eval/gate.py", "docs/PLAN.md", "tests/test_pass_dda.py"], False),
        (["src/mpaid/image_utils.py"], False),
        ([], False),
    ],
)
def test_detection_changes_are_passes_fusion_and_the_image_loader(
    paths: list[str], expected: bool
) -> None:
    assert ci.changes_detection(paths) is expected


def test_changed_passes_are_new_or_have_another_version() -> None:
    base = {"community_forensics": "1", "dda": "1", "gone": "3"}
    head = {"community_forensics": "1", "dda": "2", "new": "1"}
    assert ci.changed_passes(base, head) == [
        ci.Change("dda", "1", "2"),
        ci.Change("new", None, "1"),
    ]
    assert ci.changed_passes(head, head) == []


def test_report_differences_name_each_path() -> None:
    committed = {"summary": {"auc": {"value": 0.6, "n": 10}}, "slices": [1, 2], "only_here": 1}
    fresh = {"summary": {"auc": {"value": 0.61, "n": 10}}, "slices": [1, 3], "new": 2}
    assert ci.report_differences(committed, fresh) == [
        "new: missing from the committed report",
        "only_here: missing from the fresh report",
        "slices[1]: 2 != 3",
        "summary.auc.value: 0.6 != 0.61",
    ]
    assert ci.report_differences(committed, committed) == []
    timed = {**committed, "runtime_ms_median": 1.0}
    assert ci.report_differences(timed, {**committed, "runtime_ms_median": 2.0}) == []
    assert ci.report_differences({"a": [1]}, {"a": [1, 2]}) == ["a: 1 items committed, 2 fresh"]


GATE_MD = "## Merge gate: **FAILED**\n\n| Rule | Check |\n|---|---|\n"


def test_the_comment_has_one_section_per_changed_pass() -> None:
    outcomes = [
        ci.Outcome(ci.Change("dda", "1", "2"), (), GATE_MD, False),
        ci.Outcome(ci.Change("new", None, "1"), (), None, None),
        ci.Outcome(
            ci.Change("cf", "1", "2"), ("robust: summary.auc.value: 0.6 != 0.7",), "## ok", True
        ),
    ]
    text = ci.comment(outcomes, base_ref="main", commit="0123456789abcdef")
    assert text.startswith(ci.COMMENT_MARKER + "\n")
    assert "### `dda`: version `1` -> `2` (**failed**)" in text
    assert "#### Merge gate: **FAILED**" in text  # the gate's heading sits under the pass's
    assert "### `new`: version none -> `1` (passed)" in text
    assert "enters as a new baseline" in text
    assert "### `cf`: version `1` -> `2` (**failed**)" in text
    assert "- `robust: summary.auc.value: 0.6 != 0.7`" in text
    assert "Commit `0123456`" in text
    assert [o.passed for o in outcomes] == [False, True, False]


def test_the_comment_says_when_no_pass_changed() -> None:
    text = ci.comment([], base_ref="main", commit="abc1234")
    assert "nothing to evaluate" in text


def test_ci_ok_requires_the_mac_job_only_for_detection_changes() -> None:
    workflow = yaml.safe_load((REPO / ".github" / "workflows" / "ci.yml").read_text())
    jobs = workflow["jobs"]
    assert jobs["ci-ok"]["needs"] == ["test", "changes", "detection"]
    detection = jobs["detection"]
    assert "mac-mps" in detection["runs-on"]
    assert "github.event.pull_request.head.repo.full_name == github.repository" in detection["if"]
    assert detection["permissions"] == {"contents": "read", "pull-requests": "write"}
    assert workflow["permissions"] == {"contents": "read"}


def _ci_detection() -> ModuleType:
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ci_detection", REPO / "scripts" / "ci_detection.py"
    )
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_a_new_fusion_is_gated_against_the_best_unchanged_pass(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import json

    script = _ci_detection()
    for pass_id, version, macro in (("a", "1", 0.2), ("b", "2", 0.5), ("c", "1", 0.9)):
        folder = tmp_path / "results" / "eval" / pass_id
        folder.mkdir(parents=True)
        report = {"pass_version": version, "summary": {"macro_tpr_at_1pct_fpr": {"value": macro}}}
        (folder / "val-robust.json").write_text(json.dumps(report))
    monkeypatch.setattr(script, "REPO", tmp_path)
    assert script.best_pass({"a": "1", "b": "2"}) == ("b", "2")
    assert script.best_pass({"a": "1", "b": "2", "c": "2"}) == ("b", "2")  # c's report is v1
    assert script.best_pass({}) is None


def _pass_gate(*failed: int) -> dict[str, object]:
    rules = [{"rule": r, "passed": r not in failed} for r in range(1, 6)]
    return {"passed": not failed, "rules": rules}


def test_failed_checks_name_rules_tracks_and_the_gain() -> None:
    assert ci.failed_checks(_pass_gate()) == set()
    assert ci.failed_checks(_pass_gate(1, 4)) == {"1", "4"}
    fusion = {
        "passed": False,
        "gain": {"passed": False},
        "tracks": {
            "robust": {"rules": [{"rule": 3, "passed": False}, {"rule": 1, "passed": True}]}
        },
    }
    assert ci.failed_checks(fusion) == {"robust:3", "gain"}
    assert ci.failed_checks({"passed": False}) == {"unknown"}


def test_an_exception_covers_only_its_pass_versions_and_checks() -> None:
    e = ci.GateException("fiser", "1", "2", ("1",), "2026-12-18", "why")
    assert e.covers(ci.Change("fiser", "1", "2"), _pass_gate(1))
    assert not e.covers(ci.Change("fiser", "1", "2"), _pass_gate(1, 3))  # another check fails
    assert not e.covers(ci.Change("fiser", "2", "3"), _pass_gate(1))  # another version
    assert not e.covers(ci.Change("cure", "1", "2"), _pass_gate(1))


def test_a_covered_failure_passes_and_the_comment_says_why() -> None:
    e = ci.GateException("fiser", "1", "2", ("1",), "2026-12-18", "Its bank can be shared.")
    change = ci.Change("fiser", "1", "2")
    failing = ci.Outcome(change, (), "## Merge gate: **FAILED**", False)
    covered = ci.Outcome(change, (), "## Merge gate: **FAILED**", False, e)
    assert not failing.passed
    assert covered.passed
    assert not ci.Outcome(change, ("robust: x",), "gate", False, e).passed  # reports still match
    text = ci.comment([covered], base_ref="main", commit="abcdef0")
    assert "passed as a recorded exception" in text
    assert "decided on 2026-12-18" in text
    assert "Its bank can be shared." in text


def test_recorded_exceptions_load_and_need_a_reason(tmp_path: Path) -> None:
    assert ci.load_exceptions(tmp_path / "none.json") == []
    path = tmp_path / "gate-exceptions.json"
    entry = {"pass_id": "fiser", "base": "1", "head": "2", "checks": [1], "decided": "2026-12-18"}
    path.write_text(json.dumps([entry | {"reason": "why"}]))
    assert ci.load_exceptions(path) == [
        ci.GateException("fiser", "1", "2", ("1",), "2026-12-18", "why")
    ]
    path.write_text(json.dumps([entry | {"reason": ""}]))
    with pytest.raises(ValueError, match="reason"):
        ci.load_exceptions(path)
    for e in ci.load_exceptions(REPO / ci.EXCEPTIONS):  # the committed ones are well formed
        assert e.reason
        assert e.decided


def test_the_baseline_reports_are_found_under_either_name(tmp_path: Path) -> None:
    module = _ci_detection()
    (tmp_path / "fiser@1").mkdir()
    assert module.base_report_dir(tmp_path, "fiser", "fiser@1") == tmp_path / "fiser@1"
    (tmp_path / "cure").mkdir()  # the current version of the best pass: run_eval's bare id
    assert module.base_report_dir(tmp_path, "cure", "cure@3") == tmp_path / "cure"
