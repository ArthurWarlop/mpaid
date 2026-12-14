"""The README's figures, drawn as SVG in a light and a dark version (docs/PLAN.md section 6).

Both are rendered from data by :mod:`mpaid.eval.readme`, so they change with the reports:

- :func:`results_chart`: the primary metric with its 95% interval, on the robust track and on the
  original files, for the detectors the README shows;
- :func:`pipeline`: how an image goes through the passes and the fusion.

Plain SVG text, no plotting library: the files are small, diff well and render on GitHub.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Final
from xml.sax.saxutils import escape

Estimate = tuple[float, float, float]
"""A value with its 95% interval, in percent: value, low, high."""

THEMES: Final[Mapping[str, Mapping[str, str]]] = {
    "light": {
        "ink": "#191919",
        "soft": "#666666",
        "grid": "#e7e7e7",
        "axis": "#c2c2c2",
        "accent": "#257de0",
        "other": "#b4b8be",
    },
    "dark": {
        "ink": "#efefef",
        "soft": "#9c9c9c",
        "grid": "#303030",
        "axis": "#474747",
        "accent": "#338ced",
        "other": "#62676e",
    },
}
"""GitHub shows the light file on a light page and the dark one on a dark page."""
PANELS: Final = (
    ("robust", "Robust track (primary)", "256 px copies, re-compressed, blurred or cropped"),
    ("metadata", "Original files", "As published; format and size also carry signal"),
)
WIDTH: Final = 880
LABELS: Final = 172
PANEL: Final = 300
GAP: Final = 64
TOP: Final = 112
ROW: Final = 36
BAR: Final = 18
FONT: Final = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
BOLD: Final = ' font-weight="600"'


def _text(
    theme: Mapping[str, str],
    x: float,
    y: float,
    s: str,
    *,
    size: int = 13,
    ink: str = "ink",
    extra: str = "",
) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{theme[ink]}"{extra}>'
        f"{escape(s)}</text>"
    )


def _bar(x: float, y: float, w: float, fill: str) -> str:
    """A bar that is square at the baseline and rounded at its end."""
    r = min(4.0, w / 2)
    return (
        f'<path d="M{x:.1f} {y:.1f}h{w - r:.1f}a{r:.1f} {r:.1f} 0 0 1 {r:.1f} {r:.1f}'
        f'v{BAR - 2 * r:.1f}a{r:.1f} {r:.1f} 0 0 1 -{r:.1f} {r:.1f}h-{w - r:.1f}z" fill="{fill}"/>'
    )


def results_chart(
    theme: Mapping[str, str],
    names: Sequence[str],
    scores: Mapping[str, Sequence[Estimate | None]],
    benchmark_version: str,
) -> str:
    """Horizontal bars per detector, one panel per track of :data:`PANELS`.

    ``names`` are the detectors' display names, the fusion first; ``scores[track]`` holds one
    estimate per name, or None where a detector has no report on that track.
    """
    bottom = TOP + ROW * len(names)
    height = bottom + 62
    end, middle = ' text-anchor="end"', ' text-anchor="middle"'
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}"'
        f' height="{height}" role="img" font-family="{FONT}">',
        "<title>AI images detected at a 1% false-positive rate</title>",
        _text(theme, 0, 20, "AI images detected at a 1% false-positive rate", size=17, extra=BOLD),
        _text(
            theme,
            0,
            42,
            "Macro TPR at 1% FPR over generator families. Lines show 95% confidence intervals.",
            ink="soft",
        ),
    ]
    for i, name in enumerate(names):
        y = TOP + ROW * i + ROW / 2 + 4.5
        out.append(_text(theme, LABELS - 14, y, name, extra=end + (BOLD if i == 0 else "")))
    for p, (track, title, note) in enumerate(PANELS):
        x0 = LABELS + p * (PANEL + GAP)
        out.append(_text(theme, x0, TOP - 34, title, size=14, extra=BOLD))
        out.append(_text(theme, x0, TOP - 15, note, size=12, ink="soft"))
        for tick in range(0, 101, 25):
            x = x0 + PANEL * tick / 100
            stroke = theme["axis"] if tick == 0 else theme["grid"]
            out.append(f'<path d="M{x:.1f} {TOP}V{bottom}" stroke="{stroke}"/>')
            out.append(_text(theme, x, bottom + 18, f"{tick}%", size=12, ink="soft", extra=middle))
        for i, estimate in enumerate(scores[track]):
            if estimate is None:
                continue
            value, low, high = estimate
            y = TOP + ROW * i + (ROW - BAR) / 2
            mid = y + BAR / 2
            x_low, x_high = x0 + PANEL * low / 100, x0 + PANEL * high / 100
            if value > 0:
                fill = theme["accent"] if i == 0 else theme["other"]
                out.append(_bar(x0, y, PANEL * value / 100, fill))
            out.append(
                f'<path d="M{x_low:.1f} {mid:.1f}H{x_high:.1f}M{x_low:.1f} {mid - 4:.1f}v8'
                f'M{x_high:.1f} {mid - 4:.1f}v8" stroke="{theme["ink"]}" stroke-width="1.5"'
                ' fill="none"/>'
            )
            label = _text(
                theme, x_high + 7, mid + 4.5, f"{value:.1f}", extra=BOLD if i == 0 else ""
            )
            out.append(label)
    source = (
        f"Validation split, benchmark {benchmark_version}."
        " The sealed test split is scored only at releases."
    )
    out += [_text(theme, 0, height - 8, source, size=12, ink="soft"), "</svg>"]
    return "\n".join(out) + "\n"


def pipeline(theme: Mapping[str, str], pixel_detectors: Sequence[str]) -> str:
    """The flow from an image to a verdict, left to right, naming the fusion's pixel detectors."""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} 212" width="{WIDTH}"'
        f' height="212" role="img" font-family="{FONT}">',
        "<title>An image goes through provenance and watermark checks and pixel detectors. The"
        " fusion combines their results into one verdict: AI, inconclusive or real.</title>",
    ]

    def box(x: int, y: int, w: int, h: int, title: str, *notes: str, accent: bool = False) -> None:
        stroke, width = (theme["accent"], 2) if accent else (theme["axis"], 1)
        out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none"'
            f' stroke="{stroke}" stroke-width="{width}"/>'
        )
        first = y + h / 2 + 5 - 9 * len(notes)
        for i, line in enumerate((title, *notes)):
            style = 'font-size="12"' if i else 'font-size="14" font-weight="600"'
            ink = theme["soft" if i else "ink"]
            out.append(
                f'<text x="{x + w / 2:.1f}" y="{first + 19 * i:.1f}" {style} fill="{ink}"'
                f' text-anchor="middle">{escape(line)}</text>'
            )

    def arrow(x0: int, y0: int, x1: int, y1: int) -> None:
        mid = (x0 + x1) // 2
        out.append(
            f'<path d="M{x0} {y0}H{mid}V{y1}H{x1}M{x1 - 6} {y1 - 4}L{x1} {y1}L{x1 - 6} {y1 + 4}"'
            f' stroke="{theme["soft"]}" stroke-width="1.5" fill="none" stroke-linejoin="round"/>'
        )

    detectors = ", ".join(pixel_detectors)
    if len(detectors) > 40:
        detectors = f"{len(pixel_detectors)} published detectors"
    box(1, 78, 104, 56, "Image")
    box(
        157,
        8,
        270,
        84,
        "Provenance and watermarks",
        "C2PA manifests, metadata labels,",
        "public watermarks",
    )
    box(157, 120, 270, 84, "Pixel detectors", detectors)
    box(479, 64, 170, 84, "Fusion", "calibrated probability,", "decision rules", accent=True)
    for y, verdict in ((8, "AI"), (82, "Inconclusive"), (156, "Real")):
        box(701, y, 178, 48, verdict)
        arrow(653, 106, 697, y + 24)
    for y in (50, 162):
        arrow(109, 106, 153, y)
        arrow(431, y, 475, 106)
    return "\n".join([*out, "</svg>"]) + "\n"
