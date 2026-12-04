"""Generate docs/CHECKLIST.md from the GitHub issues labelled `technique` (docs/PLAN.md section 7).

Usage::

    uv run python scripts/gen_checklist.py                      # fetch with `gh`, write the file
    uv run python scripts/gen_checklist.py --check              # exit 1 if the file is out of date
    uv run python scripts/gen_checklist.py --issues issues.json  # read issues from a JSON file

Technique issues are created from the Technique issue form
(`.github/ISSUE_TEMPLATE/technique.yml`); GitHub renders each answer as a `### <label>` section of
the issue body. The status is the issue's `status:*` label, so it changes without editing the body.
The order is the number in each issue's "Rank" section (docs/PLAN.md section 7), within each status;
unranked issues come last, by issue number.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "docs" / "CHECKLIST.md"
TITLE_PREFIX = "[technique]"
NO_RESPONSE = "_No response_"
# Display order of the statuses; anything else sorts last.
STATUSES = ("in-progress", "backlog", "merged", "rejected")
# The public GitHub Project board that holds the same issues.
PROJECT_URL = "https://github.com/users/ArthurWarlop/projects/3"

HEADER = f"""# Technique checklist

_Generated from the GitHub Issues labelled `technique` by `scripts/gen_checklist.py`; do not edit
by hand. Status is the issue's `status:*` label; within each status, issues follow the Rank section
of their body (unranked ones last). See [`docs/survey/top15.md`](survey/top15.md) for the ranking
and [`docs/PLAN.md`](PLAN.md) section 7 for the process. The same issues are on the
[Project board]({PROJECT_URL})._
"""


@dataclass(frozen=True, slots=True)
class Technique:
    """One technique issue, reduced to what the checklist shows."""

    number: int
    rank: int | None
    title: str
    url: str
    status: str
    family: str
    license: str
    result: str


def parse_form(body: str) -> dict[str, str]:
    """Split an issue-form body into {section label: answer}; unanswered sections map to ""."""
    sections: dict[str, str] = {}
    label: str | None = None
    lines: list[str] = []
    for line in body.splitlines():
        if line.startswith("### "):
            if label is not None:
                sections[label] = _answer(lines)
            label, lines = line[4:].strip(), []
        elif label is not None:
            lines.append(line)
    if label is not None:
        sections[label] = _answer(lines)
    return sections


def _answer(lines: Sequence[str]) -> str:
    text = "\n".join(lines).strip()
    return "" if text == NO_RESPONSE else text


def status_of(labels: Sequence[str]) -> str:
    """The issue's `status:*` label without its prefix: "unlabelled" if none, "a/b" if several."""
    statuses = sorted(name.removeprefix("status:") for name in labels if name.startswith("status:"))
    return "/".join(statuses) if statuses else "unlabelled"


def rank_of(answer: str) -> int | None:
    """The checklist rank in an issue's "Rank" section, or None if it holds no positive integer."""
    text = answer.strip().lstrip("#")
    return int(text) if text.isdigit() and int(text) > 0 else None


def technique_from_issue(issue: Mapping[str, Any]) -> Technique:
    """Build a Technique from one issue as `gh issue list --json` returns it."""
    form = parse_form(str(issue.get("body") or ""))
    labels = [str(label["name"]) for label in issue.get("labels") or []]
    title = str(issue["title"]).strip()
    if title.lower().startswith(TITLE_PREFIX):
        title = title[len(TITLE_PREFIX) :].strip()
    return Technique(
        number=int(issue["number"]),
        rank=rank_of(form.get("Rank", "")),
        title=title,
        url=str(issue["url"]),
        status=status_of(labels),
        family=form.get("Family", ""),
        license=form.get("License", ""),
        result=form.get("Result link", ""),
    )


def _cell(text: str) -> str:
    """Make text safe for one Markdown table cell."""
    return " ".join(text.split()).replace("|", "\\|")


def _sort_key(technique: Technique) -> tuple[int, bool, int, int]:
    status = STATUSES.index(technique.status) if technique.status in STATUSES else len(STATUSES)
    rank = technique.rank
    return status, rank is None, rank if rank is not None else 0, technique.number


def render(issues: Sequence[Mapping[str, Any]]) -> str:
    """Render docs/CHECKLIST.md from issues as `gh issue list --json` returns them."""
    techniques = sorted((technique_from_issue(issue) for issue in issues), key=_sort_key)
    if not techniques:
        return HEADER + "\nNo technique issues yet.\n"
    counts: dict[str, int] = {}
    for technique in techniques:
        counts[technique.status] = counts.get(technique.status, 0) + 1
    summary = ", ".join(f"{count} {status}" for status, count in counts.items())
    rows = [
        "| Rank | Issue | Technique | Family | Status | License | Result |",
        "|---|---|---|---|---|---|---|",
    ]
    rows += [
        f"| {t.rank if t.rank is not None else '-'} | [#{t.number}]({t.url}) | {_cell(t.title)} "
        f"| {_cell(t.family)} | {t.status} | {_cell(t.license)} | {_cell(t.result)} |"
        for t in techniques
    ]
    return HEADER + f"\n{len(techniques)} techniques: {summary}.\n\n" + "\n".join(rows) + "\n"


def fetch_issues(repo: str | None) -> list[dict[str, Any]]:
    """Every issue labelled `technique` (open and closed), through the GitHub CLI."""
    gh = shutil.which("gh")
    if gh is None:
        raise SystemExit("gen_checklist: the GitHub CLI `gh` is not on PATH")
    command = [gh, "issue", "list", "--label", "technique", "--state", "all", "--limit", "1000"]
    command += ["--json", "number,title,url,labels,body"]
    if repo:
        command += ["--repo", repo]
    # Fixed arguments, no shell: the only input is the optional --repo value.
    completed = subprocess.run(command, capture_output=True, text=True, check=True)  # noqa: S603
    issues: list[dict[str, Any]] = json.loads(completed.stdout)
    return issues


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate docs/CHECKLIST.md from technique issues."
    )
    parser.add_argument("--issues", type=Path, help="read issues from this JSON file, not `gh`")
    parser.add_argument("--repo", help="OWNER/REPO for `gh` (default: the current repository)")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="file to write")
    parser.add_argument("--check", action="store_true", help="exit 1 if the file is out of date")
    args = parser.parse_args(argv)

    if args.issues is not None:
        issues: list[dict[str, Any]] = json.loads(args.issues.read_text(encoding="utf-8"))
    else:
        issues = fetch_issues(args.repo)
    text = render(issues)
    output: Path = args.output
    if args.check:
        current = output.read_text(encoding="utf-8") if output.is_file() else ""
        if current != text:
            print(f"{output} is out of date: run scripts/gen_checklist.py", file=sys.stderr)
            return 1
        return 0
    output.write_text(text, encoding="utf-8")
    print(f"wrote {output} ({len(issues)} issues)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
