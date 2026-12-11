"""The leaderboard: every pass's ``val`` reports in one table per track (docs/PLAN.md section 6).

It is built from the reports ``make eval`` writes (``results/eval/<pass>/val-<track>.json``) and
nothing else, so each number keeps the benchmark version, split, track, sample count and 95%
interval of the report it comes from. ``results/leaderboard.json`` holds the rows; the README
section between ``<!-- LEADERBOARD:START -->`` and ``<!-- LEADERBOARD:END -->`` is rendered from
them, and ``make test`` checks that both match the reports.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any, Final

SPLIT: Final = "val"
TRACKS: Final = ("robust", "clean", "metadata")
"""Leaderboard order: robust is primary (merge gate and "best"), clean is the reference table."""
TRACK_TITLES: Final = {
    "robust": "Robust track (primary)",
    "clean": "Clean-normalized track",
    "metadata": "With-metadata track (original files)",
}
START: Final = "<!-- LEADERBOARD:START -->"
END: Final = "<!-- LEADERBOARD:END -->"
METRICS: Final = (
    "macro_tpr_at_1pct_fpr",
    "macro_tpr_seen",
    "macro_tpr_unseen",
    "macro_tpr_at_0.1pct_fpr",
    "roc_auc",
    "balanced_accuracy",
    "ece",
)
TRACK_NOTES: Final = {
    "metadata": (
        "The original files keep their formats, sizes and metadata, which tell many fakes from"
        " real photos on their own (`docs/datasets/leakage.md`): not comparable with the tracks"
        " above."
    ),
}
EMPTY: Final = "No results yet."


def reports(results: Path, split: str = SPLIT) -> list[tuple[Path, dict[str, Any]]]:
    """Every ``<results>/eval/<pass>/<split>-<track>.json``, sorted by path."""
    found: list[tuple[Path, dict[str, Any]]] = []
    for path in sorted((results / "eval").glob(f"*/{split}-*.json")):
        found.append((path, json.loads(path.read_text())))
    return found


def _estimate(e: Mapping[str, Any]) -> dict[str, float | None]:
    def num(x: Any) -> float | None:
        return None if x is None or x != x else float(x)

    return {"value": num(e["value"]), "low": num(e["low"]), "high": num(e["high"])}


def rows(found: Sequence[tuple[Path, Mapping[str, Any]]], repo: Path) -> list[dict[str, Any]]:
    """One row per report, in track order, best primary metric first."""
    out: list[dict[str, Any]] = []
    for path, r in found:
        summary = r["summary"]
        main = summary["roc_auc"]
        out.append(
            {
                "detector": r["detector"],
                "pass_version": r.get("pass_version"),
                "variant": r.get("variant", ""),
                "benchmark_version": r["benchmark_version"],
                "split": r["split"],
                "track": r["track"],
                "n": main["n"],
                "groups": main["groups"],
                "families": len(r["macro_families"]),
                "excluded_datasets": list(r["excluded_datasets"]),
                "abstentions": r.get("abstentions", 0),
                "abstain_as": r.get("abstain_as"),
                "resamples": r["resamples"],
                "report": path.relative_to(repo).with_suffix(".md").as_posix(),
                "metrics": {m: _estimate(summary[m]) for m in METRICS},
            }
        )

    def order(row: Mapping[str, Any]) -> tuple[int, float, str]:
        track = TRACKS.index(row["track"]) if row["track"] in TRACKS else len(TRACKS)
        primary = row["metrics"]["macro_tpr_at_1pct_fpr"]["value"]
        return track, -(primary if primary is not None else -1.0), row["detector"]

    return sorted(out, key=order)


def _pct(e: Mapping[str, float | None]) -> str:
    if e["value"] is None:
        return "-"
    return f"{100 * e['value']:.1f} [{100 * (e['low'] or 0):.1f}, {100 * (e['high'] or 0):.1f}]"


def _num(e: Mapping[str, float | None]) -> str:
    if e["value"] is None:
        return "-"
    return f"{e['value']:.3f} [{e['low'] or 0:.3f}, {e['high'] or 0:.3f}]"


def to_markdown(table: Sequence[Mapping[str, Any]], licenses: Mapping[str, str]) -> str:
    """The README section: one table per track, then what every number means."""
    if not table:
        return EMPTY + "\n"
    lines: list[str] = []
    for track in [t for t in TRACKS if any(r["track"] == t for r in table)]:
        here = [r for r in table if r["track"] == track]
        first = here[0]
        lines += [
            f"**{TRACK_TITLES[track]}**: benchmark {first['benchmark_version']}, `{first['split']}`,"
            f" {first['n']:,} images in {first['groups']:,} groups, {first['families']} families."
            + (f" {TRACK_NOTES[track]}" if track in TRACK_NOTES else ""),
            "",
            "| Detector | Macro TPR at 1% FPR, % | Seen, % | Unseen, % | TPR at 0.1% FPR, %"
            " | ROC-AUC | Balanced acc. | ECE | License |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for r in here:
            m = r["metrics"]
            name = f"[{r['detector']}]({r['report']})"
            if r["excluded_datasets"]:
                name += " (excl. " + ", ".join(r["excluded_datasets"]) + ")"
            lines.append(
                f"| {name} | **{_pct(m['macro_tpr_at_1pct_fpr'])}** | {_pct(m['macro_tpr_seen'])}"
                f" | {_pct(m['macro_tpr_unseen'])} | {_pct(m['macro_tpr_at_0.1pct_fpr'])}"
                f" | {_num(m['roc_auc'])} | {_num(m['balanced_accuracy'])} | {_num(m['ece'])}"
                f" | {licenses.get(r['detector'], '?')} |"
            )
        lines.append("")
    resamples = table[0]["resamples"]
    lines += [
        "Every pass is a published detector run as released, on its own; a fusion combines the"
        " passes its report lists, fitted on `calib` and scored from their cached results. Each"
        " number is a point estimate with its 95% interval from"
        f" {resamples:,} resamples of whole groups (prompt siblings and near-duplicates). The"
        " threshold is set per detector and track at 1% FPR on the main pool's real photos;"
        " macro TPR averages the generator families with at least 100 images, and seen and"
        " unseen are relative to MPAID's `train` split, not to each detector's training data."
        " A detector's datasets in `registry/models.yaml` (`trained_on`) are excluded from its"
        " row when they are in the benchmark; possible overlaps are flagged there. Each"
        " detector name links to its full report, with every slice.",
    ]
    return "\n".join(lines) + "\n"


def replace_section(readme: str, section: str) -> str:
    """``readme`` with the text between the leaderboard markers replaced by ``section``."""
    pattern = re.compile(re.escape(START) + r"\n.*?" + re.escape(END), re.DOTALL)
    if len(pattern.findall(readme)) != 1:
        raise ValueError("the README must contain the leaderboard markers exactly once")
    return pattern.sub(lambda _: f"{START}\n{section}{END}", readme)


def to_json(table: Sequence[Mapping[str, Any]]) -> str:
    return json.dumps({"split": SPLIT, "rows": list(table)}, indent=2) + "\n"
