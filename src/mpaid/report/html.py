"""The HTML evidence report of ``mpaid scan --report FILE`` (docs/PLAN.md section 3.4).

One self-contained file: styles inline, thumbnails embedded as data URIs, no script and nothing
fetched, so it can be opened offline, attached or archived as it is. Every string that comes from
an image (paths, metadata, a C2PA claim) is escaped, and a Content Security Policy forbids
scripts and any outside request, so a crafted file cannot make the report run or load anything.

The report holds what the JSON report holds (:meth:`mpaid.detect.Detection.to_json`), laid out
for a person: a summary table, then one card per image with its verdict, the fused score, why the
fusion decided as it did, and what each pass found.
"""

from __future__ import annotations

import base64
import html
import io
import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any, Final, cast

from PIL import Image, ImageOps

THUMBNAIL_SIDE: Final = 192
"""Longest side of an embedded thumbnail, in pixels."""

VERDICTS: Final[Mapping[str, str]] = {
    "ai": "AI",
    "real": "Real",
    "inconclusive": "Inconclusive",
    "error": "Unreadable",
}

PASS_NAMES: Final[Mapping[str, str]] = {
    "c2pa": "C2PA Content Credentials",
    "community_forensics": "Community Forensics",
    "cure": "CuRe",
    "dda": "DDA",
    "dwt_dct_watermark": "Invisible watermark (DWT-DCT)",
    "unsigned_metadata": "AI labels in the file's metadata",
}
"""Display names of the default fusion's passes; any other pass is shown by its id."""

PASS_NOTES: Final[Mapping[str, str]] = {
    "c2pa": "A signed declaration of how the file was made. Decides AI on its own when valid.",
    "dwt_dct_watermark": "The public watermark of Stable Diffusion's reference scripts. Decides"
    " AI on its own.",
    "unsigned_metadata": "Labels such as an EXIF Software tag, which anyone can write: one vote,"
    " never a verdict.",
}

READING: Final = (
    "<p><b>AI</b>: the fused score is above the level that only 1% of the real photos used to"
    " calibrate the fusion reach, and at least two independent detectors agree; or the file"
    " carries a valid signed AI declaration or a known watermark. <b>Real</b>: the score is below"
    " the level that only 1% of the calibration AI images fall under, and no declaration or"
    " watermark was found. <b>Inconclusive</b>: in between, or no detector could score the image."
    "</p><p>A verdict is evidence, not proof. Detectors miss generators they have never seen, and"
    " heavy editing, resizing or screenshots weaken the evidence. Metadata can be removed or"
    " forged; only a valid signature is strong evidence. The benchmark numbers of this fusion are"
    " in the project's README.</p>"
)

CSS: Final = """
:root { color-scheme: light dark; --ai: #c0392b; --real: #1e8449; --inc: #9a7d0a;
  --err: #7f8c8d; --line: #8884; --muted: #888; }
body { font: 15px/1.45 system-ui, sans-serif; margin: 2rem auto; max-width: 64rem;
  padding: 0 1rem; }
h1 { margin-bottom: 0.2rem; }
.meta, .muted { color: var(--muted); }
table { border-collapse: collapse; width: 100%; margin: 0.5rem 0 1rem; }
th, td { border-bottom: 1px solid var(--line); padding: 0.3rem 0.5rem; text-align: left;
  vertical-align: top; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.badge { border-radius: 0.3rem; color: #fff; font-weight: 600; padding: 0.05rem 0.45rem;
  white-space: nowrap; }
.ai { background: var(--ai); } .real { background: var(--real); }
.inconclusive { background: var(--inc); } .error { background: var(--err); }
.card { border: 1px solid var(--line); border-radius: 0.5rem; display: flex; gap: 1rem;
  margin: 1rem 0; padding: 1rem; }
.card img { border-radius: 0.3rem; max-height: 192px; max-width: 192px; object-fit: contain; }
.card .body { flex: 1; min-width: 0; }
.path { font-weight: 600; overflow-wrap: anywhere; }
.bar { background: var(--line); border-radius: 0.2rem; height: 0.5rem; margin: 0.3rem 0;
  max-width: 20rem; }
.bar span { background: currentColor; border-radius: 0.2rem; display: block; height: 100%; }
pre { font-size: 12px; overflow-x: auto; white-space: pre-wrap; overflow-wrap: anywhere; }
details summary { cursor: pointer; white-space: nowrap; }
.thumb-small { max-height: 48px; max-width: 48px; }
"""

CSP: Final = "default-src 'none'; img-src data:; style-src 'unsafe-inline'"


def thumbnail(path: str | Path, side: int = THUMBNAIL_SIDE) -> str | None:
    """A small JPEG of the image as a ``data:`` URI, or ``None`` if it cannot be read."""
    try:
        with Image.open(path) as im:
            im.draft("RGB", (side, side))  # fast path for JPEG: decode at a reduced size
            small = ImageOps.exif_transpose(im).convert("RGB")
            small.thumbnail((side, side))
            buffer = io.BytesIO()
            small.save(buffer, "JPEG", quality=80)
    except (OSError, ValueError, Image.DecompressionBombError):
        return None
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def _e(value: object) -> str:
    return html.escape(str(value), quote=True)


def _pct(score: object) -> str:
    return "n/a" if not isinstance(score, int | float) else f"{100 * float(score):.1f}%"


def _badge(verdict: str) -> str:
    cls = verdict if verdict in VERDICTS else "inconclusive"
    return f'<span class="badge {cls}">{_e(VERDICTS.get(verdict, verdict))}</span>'


def _list(value: object) -> list[str]:
    return [str(v) for v in cast(list[object], value)] if isinstance(value, list) else []


def _why(image: Mapping[str, Any]) -> str:
    """The fusion's reasons in plain words."""
    evidence: Mapping[str, Any] = image.get("evidence") or {}
    items: list[str] = []
    regime = evidence.get("regime")
    if regime == "small":
        items.append("Small image (under 336 px): the detectors fitted for small inputs were used.")
    elif regime == "large":
        items.append("Large image: the detectors fitted for large inputs were used.")
    pixel = evidence.get("pixel_p_ai")
    if isinstance(pixel, int | float):
        items.append(f"Pixel detectors together: P(AI) {_pct(pixel)}.")
    short = _list(evidence.get("short_circuit"))
    if short:
        names = ", ".join(PASS_NAMES.get(s, s) for s in short)
        items.append(f"Decided by {_e(names)}, which settles the verdict on its own.")
    votes = _list(evidence.get("votes"))
    if votes:
        items.append(
            f"Independent detector groups voting AI (one per architecture family):"
            f" {_e(', '.join(votes))}."
        )
    elif image.get("verdict") in ("ai", "real", "inconclusive"):
        items.append("No detector voted AI.")
    quorum = evidence.get("quorum")
    if isinstance(quorum, str):
        items.append(f"Quorum: {_e(quorum)}.")
    reason = evidence.get("reason") or evidence.get("abstain_reason")
    if isinstance(reason, str):
        items.append(_e(reason))
    if image.get("error"):
        items.append(f"Could not be read: {_e(image['error'])}.")
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>" if items else ""


def _passes(passes: Mapping[str, Mapping[str, Any]]) -> str:
    if not passes:
        return ""
    rows: list[str] = []
    for pass_id, p in passes.items():
        name = _e(PASS_NAMES.get(pass_id, pass_id))
        note = PASS_NOTES.get(pass_id)
        label = f"{name}<br><small class='muted'>{_e(note)}</small>" if note else name
        if p.get("abstain_reason"):
            found = f"<span class='muted'>abstained: {_e(p['abstain_reason'])}</span>"
        else:
            found = _pct(p.get("score"))
        evidence: object = p.get("evidence") or None
        detail = (
            "<details><summary>evidence</summary><pre>"
            + _e(json.dumps(evidence, indent=1, sort_keys=True, ensure_ascii=False))
            + "</pre></details>"
            if evidence
            else ""
        )
        rows.append(
            f"<tr><td>{label}</td><td class='num'>v{_e(p.get('version', '?'))}</td>"
            f"<td class='num'>{found}</td><td>{detail}</td></tr>"
        )
    return (
        "<table><thead><tr><th>Pass</th><th class='num'>Version</th>"
        "<th class='num'>P(AI)</th><th>Details</th></tr></thead>"
        "<tbody>" + "".join(rows) + "</tbody></table>"
    )


def _small(thumb: str | None) -> str:
    return f'<img class="thumb-small" alt="" src="{_e(thumb)}">' if thumb else ""


def _card(index: int, image: Mapping[str, Any], thumb: str | None) -> str:
    verdict = str(image.get("verdict", "inconclusive"))
    score = image.get("score")
    width = 100 * float(score) if isinstance(score, int | float) else 0.0
    picture = f'<img alt="" src="{_e(thumb)}">' if thumb else ""
    bar = (
        f'<div class="bar {verdict}" style="color: var(--{"ai" if width >= 50 else "real"})">'
        f'<span style="width: {width:.1f}%"></span></div>'
        if isinstance(score, int | float)
        else ""
    )
    sha = image.get("sha256")
    runtime = image.get("runtime_ms")
    took = f" &middot; {float(runtime) / 1000:.1f} s" if isinstance(runtime, int | float) else ""
    return (
        f'<section class="card" id="image-{index}">{picture}<div class="body">'
        f'<div class="path">{_e(image.get("path") or "?")}</div>'
        + (f"<div class='muted'><small>SHA-256 {_e(sha)}</small></div>" if sha else "")
        + f"<p>{_badge(verdict)} fused P(AI) <b>{_pct(score)}</b>"
        f"<span class='muted'>{took}</span></p>{bar}"
        + _why(image)
        + _passes(image.get("passes") or {})
        + "</div></section>"
    )


def render(
    report: Mapping[str, Any],
    *,
    created: str,
    thumbnails: Sequence[str | None] | None = None,
) -> str:
    """The HTML page of a scan ``report`` (the JSON report's structure).

    ``created`` is shown as given (an ISO time, say); ``thumbnails`` holds one data URI or
    ``None`` per image, in order.
    """
    images: list[Mapping[str, Any]] = list(report.get("images") or [])
    thumbs = list(thumbnails) if thumbnails is not None else [None] * len(images)
    if len(thumbs) != len(images):
        raise ValueError("one thumbnail (or None) per image")
    fusion: Mapping[str, Any] = report.get("fusion") or {}
    counts = {v: sum(1 for i in images if i.get("verdict") == v) for v in VERDICTS}
    summary = ", ".join(f"{counts[v]} {VERDICTS[v].lower()}" for v in VERDICTS if counts[v])
    rows = "".join(
        f"<tr><td>{_small(t)}</td>"
        f'<td><a href="#image-{n}">{_e(i.get("path") or "?")}</a></td>'
        f"<td>{_badge(str(i.get('verdict', 'inconclusive')))}</td>"
        f"<td class='num'>{_pct(i.get('score'))}</td></tr>"
        for n, (i, t) in enumerate(zip(images, thumbs, strict=True), start=1)
    )
    cards = "".join(
        _card(n, i, t) for n, (i, t) in enumerate(zip(images, thumbs, strict=True), start=1)
    )
    return (
        "<!DOCTYPE html>\n<html lang='en'><head><meta charset='utf-8'>"
        f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        f"<title>MPAID scan report</title><style>{CSS}</style></head><body>"
        "<h1>MPAID scan report</h1>"
        f"<p class='meta'>{_e(created)} &middot; MPAID {_e(report.get('mpaid', '?'))} &middot;"
        f" fusion {_e(fusion.get('id', '?'))} v{_e(fusion.get('version', '?'))} &middot;"
        f" {len(images)} image(s): {_e(summary or 'none')}</p>"
        f"<h2>How to read it</h2>{READING}"
        "<h2>Images</h2><table><thead><tr><th></th><th>File</th><th>Verdict</th>"
        f"<th class='num'>P(AI)</th></tr></thead><tbody>{rows}</tbody></table>"
        f"{cards}</body></html>\n"
    )
