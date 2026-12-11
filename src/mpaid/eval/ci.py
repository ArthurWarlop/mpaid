"""The pieces of the detection check that CI runs on the reference Mac (``docs/PLAN.md`` §6).

``scripts/ci_detection.py`` runs it on a pull request that changes detection: it finds the
passes whose version differs from the base branch's, re-evaluates them on ``val`` through the
score cache, checks that the reports committed in the pull request are the ones the cache gives,
runs the merge gate of each changed pass against its version on the base branch, and writes the
comment posted on the pull request. This module holds the parts that need no data root.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Final, cast

COMMENT_MARKER: Final = "<!-- mpaid-detection-check -->"
"""The first line of the pull-request comment, so that a rerun edits it instead of adding one."""

MEASUREMENTS: Final = frozenset({"runtime_ms_median"})
"""Report keys that measure the machine, not the detector: not compared between reports."""

DETECTION_PATHS: Final = ("src/mpaid/passes/", "src/mpaid/fusion/", "src/mpaid/image.py")
"""Files whose change can change a score: the passes, the fusion and the image loader."""


@dataclass(frozen=True)
class Change:
    """A pass or fusion whose version differs between the base branch and the pull request."""

    pass_id: str
    base: str | None
    """The version on the base branch, or None for a pass the base branch does not evaluate."""
    head: str


def changes_detection(paths: Sequence[str]) -> bool:
    """Whether a pull request touching ``paths`` changes detection and so needs the Mac check."""
    return any(path.startswith(DETECTION_PATHS) or path in DETECTION_PATHS for path in paths)


def changed_passes(base: Mapping[str, str], head: Mapping[str, str]) -> list[Change]:
    """The passes of ``head`` (id -> version, in order) that are new or have another version."""
    return [
        Change(pass_id, base.get(pass_id), version)
        for pass_id, version in head.items()
        if base.get(pass_id) != version
    ]


def report_differences(committed: object, fresh: object, path: str = "") -> list[str]:
    """Where two evaluation reports differ, as ``key.path: committed != fresh`` lines."""
    if isinstance(committed, dict) and isinstance(fresh, dict):
        left = cast(dict[str, object], committed)
        right = cast(dict[str, object], fresh)
        found: list[str] = []
        for key in sorted((set(left) | set(right)) - MEASUREMENTS):
            where = f"{path}.{key}" if path else key
            if key not in left:
                found.append(f"{where}: missing from the committed report")
            elif key not in right:
                found.append(f"{where}: missing from the fresh report")
            else:
                found += report_differences(left[key], right[key], where)
        return found
    if isinstance(committed, list) and isinstance(fresh, list):
        a, b = cast(list[object], committed), cast(list[object], fresh)
        if len(a) != len(b):
            return [f"{path}: {len(a)} items committed, {len(b)} fresh"]
        return [
            d
            for i, (x, y) in enumerate(zip(a, b, strict=True))
            for d in report_differences(x, y, f"{path}[{i}]")
        ]
    return [] if committed == fresh else [f"{path}: {committed!r} != {fresh!r}"]


@dataclass(frozen=True)
class Outcome:
    """What the check found for one changed pass."""

    change: Change
    differences: tuple[str, ...]
    """Where the committed reports differ from the cache's, per track (empty when they match)."""
    gate_markdown: str | None
    """The gate's table, or None for a new pass (nothing on the base branch to compare with)."""
    gate_passed: bool | None

    @property
    def passed(self) -> bool:
        return not self.differences and self.gate_passed is not False


def _demote(markdown: str) -> str:
    """Headings two levels down, so that the gate's table sits under its pass's heading."""
    return "\n".join(
        "##" + line if line.startswith("#") else line for line in markdown.splitlines()
    )


def comment(outcomes: Sequence[Outcome], *, base_ref: str, commit: str) -> str:
    """The pull-request comment: one section per changed pass."""
    lines = [COMMENT_MARKER, "## Detection check (reference Mac)"]
    if not outcomes:
        lines += [
            "",
            f"No pass or fusion of `{base_ref}`'s default lists changed version, so there is "
            "nothing to evaluate. A change to a pass's weights, logic or preprocessing, or to a "
            "fusion's parameters or components, must bump its `version` (`CLAUDE.md`, Code).",
        ]
    for outcome in outcomes:
        change = outcome.change
        old = f"`{change.base}`" if change.base is not None else "none"
        verdict = "passed" if outcome.passed else "**failed**"
        lines += ["", f"### `{change.pass_id}`: version {old} -> `{change.head}` ({verdict})", ""]
        if outcome.differences:
            lines += [
                "The reports committed in this pull request differ from what the score cache "
                "gives for this version. Rerun `make eval` and commit its reports:",
                "",
                *(f"- `{d}`" for d in outcome.differences[:20]),
            ]
            if len(outcome.differences) > 20:
                lines.append(f"- ... and {len(outcome.differences) - 20} more")
        else:
            lines.append("The committed reports match the score cache on every track.")
        lines.append("")
        if outcome.gate_markdown is None:
            lines.append(
                f"`{base_ref}` does not evaluate this pass, so there is no baseline to gate "
                "against: it enters as a new baseline."
            )
        else:
            lines.append(_demote(outcome.gate_markdown).strip())
    lines += ["", f"Commit `{commit[:7]}`, benchmark split `val`, score cache variant as reported."]
    return "\n".join(lines) + "\n"
