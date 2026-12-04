"""Tests for scripts/gen_checklist.py, which renders docs/CHECKLIST.md from technique issues."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "gen_checklist.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("gen_checklist", SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up while the class is built
    spec.loader.exec_module(module)
    return module


gen = _load()

FORM_BODY = """### Paper

SimLBR (CVPR 2026), https://arxiv.org/abs/0000.00000

### Code URL

https://github.com/example/simlbr at abc1234

### Weights URL

_No response_

### License

code MIT | weights CC-BY-NC-4.0 (non-commercial)

### Family

vfm

### Compute needs

DINOv3 ViT-L/16,
about 1 GB in bf16

### Expected gain and why

Strong on unseen generators.

### Result link

_No response_
"""


def issue(number: int, title: str, labels: list[str], body: str = FORM_BODY) -> dict[str, Any]:
    return {
        "number": number,
        "title": title,
        "url": f"https://github.com/ArthurWarlop/mpaid/issues/{number}",
        "labels": [{"name": name} for name in labels],
        "body": body,
    }


def test_parse_form_reads_every_section_and_blanks_unanswered_ones() -> None:
    form = gen.parse_form(FORM_BODY)
    assert form["Family"] == "vfm"
    assert form["Weights URL"] == ""
    assert form["Result link"] == ""
    assert form["Compute needs"] == "DINOv3 ViT-L/16,\nabout 1 GB in bf16"


def test_parse_form_of_an_empty_body_is_empty() -> None:
    assert gen.parse_form("") == {}


@pytest.mark.parametrize(
    ("labels", "expected"),
    [
        (["technique", "status:backlog"], "backlog"),
        (["status:rejected", "technique"], "rejected"),
        (["technique"], "unlabelled"),
        (["status:merged", "status:backlog"], "backlog/merged"),
    ],
)
def test_status_comes_from_the_status_label(labels: list[str], expected: str) -> None:
    assert gen.status_of(labels) == expected


def test_render_without_issues_says_so() -> None:
    text = gen.render([])
    assert text.startswith("# Technique checklist\n")
    assert text.endswith("No technique issues yet.\n")


def test_render_links_the_project_board() -> None:
    assert f"[Project board]({gen.PROJECT_URL})" in gen.render([])


def test_render_sorts_by_status_then_number_and_escapes_cells() -> None:
    issues = [
        issue(7, "[technique] Merged one", ["technique", "status:merged"]),
        issue(5, "[technique] Backlog later", ["technique", "status:backlog"]),
        issue(3, "[technique] Backlog first", ["technique", "status:backlog"]),
        issue(9, "[technique] Working on it", ["technique", "status:in-progress"]),
    ]
    text = gen.render(issues)
    rows = [line for line in text.splitlines() if line.startswith("| [#")]
    assert [row.split("]")[0] for row in rows] == ["| [#9", "| [#3", "| [#5", "| [#7"]
    assert "| Backlog first | vfm | backlog |" in rows[1]
    assert "code MIT \\| weights CC-BY-NC-4.0 (non-commercial)" in rows[1]
    assert "4 techniques: 1 in-progress, 2 backlog, 1 merged." in text


def test_check_mode_reports_an_out_of_date_file(tmp_path: Path) -> None:
    issues_file = tmp_path / "issues.json"
    issues_file.write_text(json.dumps([issue(1, "[technique] A", ["status:backlog"])]))
    output = tmp_path / "CHECKLIST.md"
    args = ["--issues", str(issues_file), "--output", str(output)]

    assert gen.main([*args, "--check"]) == 1
    assert gen.main(args) == 0
    assert gen.main([*args, "--check"]) == 0
    assert "[#1](https://github.com/ArthurWarlop/mpaid/issues/1) | A |" in output.read_text()
