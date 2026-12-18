"""Profiles: the fusions people can choose between, by download size and accuracy.

A profile names a fusion: ``default`` is the default fusion (stacker v2), and each rung of the size
ladder (:mod:`mpaid.fusion.ladder`) is another. ``mpaid profiles`` lists them with their download
size and their accuracy on the benchmark's ``val`` split; ``mpaid fetch --profile NAME`` downloads
one and ``mpaid scan --profile NAME`` uses it.

The accuracy comes from the committed ``val`` reports, copied by ``scripts/leaderboard.py write``
into :data:`ACCURACY`, a file that ships with the package (``make test`` checks it is current).
Listing profiles imports no heavy dependency.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Final

from mpaid.fusion import ladder
from mpaid.fusion import registry as fusions
from mpaid.passes.base import Family
from mpaid.passes.registry import load_pass, weights_of
from mpaid.weights import WeightFile

DEFAULT: Final = "default"
ACCURACY: Final = Path(__file__).resolve().parent / "fusion" / "params" / "profiles.json"
TRACKS: Final = ("robust", "clean", "metadata")
TRACK_TITLES: Final = {
    "robust": "robust",
    "clean": "clean",
    "metadata": "original files",
}


@dataclass(frozen=True, slots=True)
class Profile:
    name: str
    fusion_id: str
    summary: str

    def passes(self) -> list[str]:
        """The fusion's pixel passes (not provenance, watermark or metadata, which download nothing)."""
        meta = fusions.load_fusion(self.fusion_id).meta
        origin = (Family.PROVENANCE, Family.WATERMARK)
        return [
            c.pass_id for c in meta.components if load_pass(c.pass_id).meta.family not in origin
        ]

    def weights(self) -> tuple[WeightFile, ...]:
        """Every file the profile downloads, each once."""
        out: list[WeightFile] = []
        for c in fusions.load_fusion(self.fusion_id).meta.components:
            out.extend(w for w in weights_of(c.pass_id) if w not in out)
        return tuple(out)

    def download_bytes(self) -> int:
        return sum(w.size for w in self.weights())

    def missing_bytes(self) -> int:
        """What is still to download (files already in the data root count as done)."""
        return sum(w.size for w in self.weights() if not w.path.is_file())


def profiles() -> tuple[Profile, ...]:
    """Every profile, smallest download first, the default among them."""
    found = [Profile(DEFAULT, fusions.DEFAULT[0], "the default fusion")]
    found += [Profile(r.profile, r.design.id, r.summary) for r in ladder.RUNGS]
    return tuple(sorted(found, key=lambda p: (p.download_bytes(), p.name != DEFAULT)))


def get(name: str) -> Profile:
    for p in profiles():
        if p.name == name:
            return p
    known = ", ".join(p.name for p in profiles())
    raise KeyError(f"no profile {name!r}; known: {known}")


def accuracy(path: Path = ACCURACY) -> dict[str, Any]:
    """The ``val`` numbers of every profile's fusion, by fusion id (empty if none yet)."""
    if not path.is_file():
        return {}
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def summarize(reports: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """One fusion's ``val`` reports (one per track) reduced to what a profile shows."""
    out: dict[str, Any] = {}
    for r in reports:
        tri: Mapping[str, Any] = r.get("tri_state") or {}
        out[str(r["track"])] = {
            "macro_tpr_at_1pct_fpr": r["summary"]["macro_tpr_at_1pct_fpr"],
            "ai_rate_fake": tri.get("ai_rate_fake"),
            "ai_rate_real": tri.get("ai_rate_real"),
            "runtime_ms_median": r.get("runtime_ms_median"),
            "version": r.get("pass_version"),
        }
        out["benchmark_version"] = r["benchmark_version"]
        out["split"] = r["split"]
    return out


def to_json(found: Mapping[str, Mapping[str, Any]]) -> str:
    return json.dumps(dict(sorted(found.items())), indent=1, sort_keys=True) + "\n"


def _pct(e: Mapping[str, Any] | None) -> str:
    if not e or e.get("value") is None:
        return "n/a"
    return f"{100 * e['value']:.1f} [{100 * e['low']:.1f}, {100 * e['high']:.1f}]"


def _gb(n: int) -> str:
    return f"{n / 1e9:.2f} GB"


def table(numbers: Mapping[str, Any] | None = None) -> str:
    """The profiles as a Markdown table: size, then ``val`` accuracy per track."""
    numbers = accuracy() if numbers is None else numbers
    head = (
        "| Profile | Download | Pixel detectors | Robust, % | Clean, % | Original files, % "
        "| AI originals called AI, % | Real originals called AI, % |\n"
        "|---|---|---|---|---|---|---|---|\n"
    )
    lines: list[str] = []
    for p in profiles():
        n: Mapping[str, Any] = numbers.get(p.fusion_id) or {}
        per: dict[str, Mapping[str, Any]] = {t: n.get(t) or {} for t in TRACKS}
        tpr = [_pct(per[t].get("macro_tpr_at_1pct_fpr")) for t in TRACKS]
        meta = per["metadata"]
        name = f"`{p.name}`" + (" (default)" if p.name == DEFAULT else "")
        lines.append(
            f"| {name} | {_gb(p.download_bytes())} | {', '.join(p.passes())} | "
            f"{' | '.join(tpr)} | {_pct(meta.get('ai_rate_fake'))} "
            f"| {_pct(meta.get('ai_rate_real'))} |"
        )
    return head + "\n".join(lines) + "\n"
