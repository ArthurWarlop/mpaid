"""The generated parts of the README (docs/PLAN.md section 6).

The README is written by hand, except for the blocks between ``<!-- NAME:START -->`` and
``<!-- NAME:END -->`` and the figures in ``docs/assets/``. Those are rendered here from the ``val``
reports, so the numbers a visitor reads first are the reports' numbers, each with its 95%
interval. ``scripts/leaderboard.py write`` rewrites them together with the leaderboard, and
``make test`` fails when one is out of date.

Every generated sentence is a template that stays true whatever the results are: it states the
numbers and leaves the interpretation to the hand-written text around it.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from typing import Any, Final

from mpaid.eval import figures

PRIMARY: Final = "macro_tpr_at_1pct_fpr"
TRACKS: Final = ("robust", "clean", "metadata")
TRACK_NAMES: Final = {
    "robust": "Robust track (primary)",
    "clean": "Clean track",
    "metadata": "Original files",
}
BLOCKS: Final = ("PIPELINE", "RESULTS", "FINDINGS", "VERDICTS")
"""The README's generated blocks, in the order they appear."""
TOP: Final = 3
"""Next to the fusion and its pixel detectors, the README shows the best single detectors of
the robust track and of the original files: this many of each."""
FPR_TARGET: Final = 0.01
ASSETS: Final = "docs/assets"
NAMES: Final[Mapping[str, str]] = {
    "stacker": "MPAID",
    "aeroblade": "AEROBLADE",
    "aligned": "Aligned + Stay-Positive",
    "bfree": "B-Free",
    "clide": "CLIDE",
    "community_forensics": "Community Forensics",
    "cure": "CuRe",
    "fiser": "FiSeR",
    "dda": "DDA",
    "fsd": "FSD",
    "nonescape_mini": "nonescape mini",
    "omniaid": "OmniAID",
    "patchcraft": "PatchCraft",
    "probe_resnet50": "PROBE ResNet-50",
    "qwen3_vl": "Qwen3-VL",
    "rigid": "RIGID",
    "simlbr": "SimLBR",
    "smaug": "Smaug",
    "veritaspp": "Veritas++",
}
"""Display names; a detector without one is shown by its id."""


def name(detector: str) -> str:
    return NAMES.get(detector, detector)


def replace_block(text: str, block: str, body: str) -> str:
    """``text`` with the lines between the markers of ``block`` replaced by ``body``."""
    start, end = f"<!-- {block}:START -->", f"<!-- {block}:END -->"
    pattern = re.compile(re.escape(start) + r"\n.*?" + re.escape(end), re.DOTALL)
    if len(pattern.findall(text)) != 1:
        raise ValueError(f"the README must contain the {block} markers exactly once")
    return pattern.sub(lambda _: f"{start}\n{body}{end}", text)


def _picture(figure: str, alt: str) -> str:
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="{ASSETS}/{figure}-dark.svg">\n'
        f'  <img alt="{alt}" src="{ASSETS}/{figure}-light.svg">\n'
        "</picture>\n"
    )


def _pct(e: Mapping[str, float | None], digits: int = 1) -> str:
    if e["value"] is None:
        return "-"
    return f"{100 * e['value']:.{digits}f}"


def _interval(e: Mapping[str, float | None], unit: str = "") -> str:
    if e["value"] is None:
        return "-"
    return f"{_pct(e)}{unit} [{100 * (e['low'] or 0):.1f}, {100 * (e['high'] or 0):.1f}]"


class View:
    """What the README shows of a leaderboard: the fusion and the detectors next to it."""

    def __init__(
        self, table: Sequence[Mapping[str, Any]], fusion: str, pixel: Sequence[str]
    ) -> None:
        """``table`` is :func:`mpaid.eval.leaderboard.rows`; ``pixel`` the fusion's pixel passes."""
        self.rows = {(r["track"], r["detector"]): r for r in table}
        self.fusion = fusion
        self.pixel = [p for p in pixel if ("robust", p) in self.rows]
        if ("robust", fusion) not in self.rows or ("metadata", fusion) not in self.rows:
            raise ValueError(
                f"no val report of the fusion {fusion!r} on the robust or metadata track"
            )
        self.singles = sorted({d for _, d in self.rows} - {fusion})
        keep = set(self.pixel)
        for track in ("robust", "metadata"):
            keep.update(self.ranked(track)[:TOP])
        self.shown = [fusion, *[d for d in self.ranked("robust") if d in keep]]

    def value(self, track: str, detector: str, metric: str = PRIMARY) -> float:
        row = self.rows.get((track, detector))
        value = None if row is None else row["metrics"][metric]["value"]
        return -1.0 if value is None else float(value)

    def ranked(self, track: str) -> list[str]:
        """The single detectors, best primary metric on ``track`` first."""
        return sorted(self.singles, key=lambda d: (-self.value(track, d), d))

    def estimate(self, track: str, detector: str, metric: str = PRIMARY) -> Mapping[str, Any]:
        row = self.rows.get((track, detector))
        if row is None:
            return {"value": None, "low": None, "high": None}
        estimate: Mapping[str, Any] = row["metrics"][metric]
        return estimate

    @property
    def version(self) -> str:
        return str(self.rows["robust", self.fusion]["benchmark_version"])


def pipeline_block() -> str:
    return _picture(
        "pipeline",
        "Diagram: an image goes through provenance and watermark checks and through pixel"
        " detectors. The fusion combines their results into a verdict: AI, inconclusive or real.",
    )


def results_block(view: View, datasets: int) -> str:
    """The chart, the table of the shown detectors and what the numbers are."""
    fusion_row = view.rows["robust", view.fusion]
    alt = "Bar chart of TPR at 1% FPR. " + " ".join(
        f"{TRACK_NAMES[track].removesuffix(' (primary)')}: "
        + ", ".join(f"{name(d)} {_pct(view.estimate(track, d))}%" for d in view.shown)
        + "."
        for track in ("robust", "metadata")
    )
    lines = [
        f"MPAID is evaluated on its own benchmark, built from {datasets} public datasets and"
        " split so that some image",
        "generators are never seen before evaluation. The results below are on the validation"
        f" split of benchmark {view.version}.",
        "",
        "The headline metric is **TPR at 1% FPR**: the share of AI images detected"
        " (true-positive rate) when",
        "the threshold is set so that 1% of real images are flagged (false-positive rate). It is"
        " averaged over",
        "generator families, so that no single generator dominates.",
        "",
        _picture("results", alt),
        "| Detector | " + " | ".join(TRACK_NAMES[t] for t in TRACKS) + " |",
        "|---|:---:|:---:|:---:|",
    ]
    for detector in view.shown:
        cells = [_interval(view.estimate(track, detector)) for track in TRACKS]
        label = name(detector)
        if detector == view.fusion:
            label = f"**{label}** (fusion `{detector}` v{fusion_row['pass_version']})"
            cells = [re.sub(r"^(\S+)", r"**\1**", c) for c in cells]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    sizes = [int(view.rows[t, d]["n"]) for t in TRACKS for d in view.shown if (t, d) in view.rows]
    detectors = len(view.singles) + 1
    lines += [
        "",
        "<sub>Macro TPR at 1% FPR, in percent, with 95% confidence intervals. Validation split,"
        f" {min(sizes):,} to {max(sizes):,}",
        "images per cell. Datasets a detector is known to have trained on are left out of its"
        " score. The",
        f"[full leaderboard](docs/LEADERBOARD.md) lists all {detectors} detectors with six more"
        " metrics.</sub>",
    ]
    return "\n".join(lines) + "\n"


def findings_block(view: View) -> str:
    """The key comparisons, as sentences that hold whatever the numbers are."""
    f = view.fusion

    def pct(track: str, detector: str, metric: str = PRIMARY) -> str:
        return _pct(view.estimate(track, detector, metric)) + "%"

    best = {track: view.ranked(track)[0] for track in ("robust", "metadata")}
    rival = best["robust"]
    lines = [
        f"- **Robust track.** MPAID detects {pct('robust', f)} of AI images. The best single"
        f" detector, {name(best['robust'])}, detects {pct('robust', best['robust'])}.",
        f"- **Original files.** MPAID detects {pct('metadata', f)}. The best single detector,"
        f" {name(best['metadata'])}, detects {pct('metadata', best['metadata'])}.",
        "- **Unfamiliar generators.** For generator families absent from the data MPAID is fitted"
        f" on, it detects {pct('robust', f, 'macro_tpr_unseen')} on the robust track and"
        f" {pct('metadata', f, 'macro_tpr_unseen')} on original files, against"
        f" {pct('robust', f, 'macro_tpr_seen')} and {pct('metadata', f, 'macro_tpr_seen')} for"
        " the families it was fitted on.",
        "- **Calibration.** On the robust track, MPAID's expected calibration error is"
        f" {view.value('robust', f, 'ece'):.2f} and {name(rival)}'s is"
        f" {view.value('robust', rival, 'ece'):.2f} (lower is better).",
    ]
    return "\n".join(lines) + "\n"


VERDICT_ROWS: Final = (
    ("coverage", "Images that receive a verdict (AI or real)"),
    ("accuracy_decided", "Verdicts that are correct"),
    ("ai_rate_fake", "AI images called AI"),
    ("ai_rate_real", "Real images called AI (target: at most 1%)"),
    ("real_rate_fake", "AI images called real"),
)


def verdicts_block(tri: Mapping[str, Mapping[str, Mapping[str, Any]]]) -> str:
    """The fusion's own verdicts on the original files and on the robust track.

    ``tri`` is the ``tri_state`` section of the fusion's report, by track.
    """
    tracks = ("metadata", "robust")
    lines = [
        "| On the validation split | Original files | Robust track |",
        "|---|:---:|:---:|",
    ]
    for key, label in VERDICT_ROWS:
        lines.append(
            f"| {label} | " + " | ".join(_interval(tri[t][key], "%") for t in tracks) + " |"
        )
    notes: list[str] = []
    for track, where in (("metadata", "On original files"), ("robust", "On the robust track")):
        rate = float(tri[track]["ai_rate_real"]["value"])
        side = "above" if rate > FPR_TARGET else "within"
        undecided = 100 * (1 - float(tri[track]["coverage"]["value"]))
        notes.append(
            f'{where}, {100 * rate:.1f}% of real images receive the verdict "AI", {side} the'
            f" {100 * FPR_TARGET:.0f}% target, and {undecided:.1f}% of all images stay"
            " inconclusive."
        )
    return "\n".join([*lines, "", *notes]) + "\n"


def blocks(
    view: View, tri: Mapping[str, Mapping[str, Mapping[str, Any]]], datasets: int
) -> dict[str, str]:
    """Every generated block of the README, by name (:data:`BLOCKS`)."""
    return {
        "PIPELINE": pipeline_block(),
        "RESULTS": results_block(view, datasets),
        "FINDINGS": findings_block(view),
        "VERDICTS": verdicts_block(tri),
    }


def render(text: str, generated: Mapping[str, str]) -> str:
    """The README ``text`` with every generated block replaced."""
    for block in BLOCKS:
        text = replace_block(text, block, generated[block])
    return text


def figure_files(view: View) -> dict[str, str]:
    """The figures' SVG files, by path relative to the repository."""

    def estimate(track: str, detector: str) -> figures.Estimate | None:
        e = view.estimate(track, detector)
        if e["value"] is None:
            return None
        return (100 * float(e["value"]), 100 * float(e["low"] or 0), 100 * float(e["high"] or 0))

    names = [name(d) for d in view.shown]
    scores = {track: [estimate(track, d) for d in view.shown] for track, _, _ in figures.PANELS}
    files: dict[str, str] = {}
    for theme_name, theme in figures.THEMES.items():
        files[f"{ASSETS}/results-{theme_name}.svg"] = figures.results_chart(
            theme, names, scores, view.version
        )
        files[f"{ASSETS}/pipeline-{theme_name}.svg"] = figures.pipeline(
            theme, [name(p) for p in view.pixel]
        )
    return files
