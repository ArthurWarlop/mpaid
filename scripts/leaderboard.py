"""Build the leaderboard from the committed ``val`` reports (``results/eval``).

Usage (from the repository root):

    uv run python scripts/leaderboard.py write|check

``write`` rewrites ``results/leaderboard.json``, the leaderboard page (``docs/LEADERBOARD.md``),
the README's generated blocks (between ``<!-- NAME:START -->`` and ``<!-- NAME:END -->``) and its
figures (``docs/assets/``); ``check`` (run by ``make test``) fails when any of them is out of date
with the reports. The license column comes from each pass and the registry entries of the weights
it loads (for a fusion, its own license and the flags of its components' weights).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from mpaid import profiles
from mpaid.data.manifest import arrow
from mpaid.eval import leaderboard as lb
from mpaid.eval import readme
from mpaid.fusion import ladder
from mpaid.fusion import registry as fusions
from mpaid.passes import registry as passes
from mpaid.passes.base import Family
from mpaid.registry import load_registry

REPO = Path(__file__).resolve().parent.parent
README = REPO / "README.md"
JSON = REPO / "results" / "leaderboard.json"
PAGE = REPO / lb.PAGE
SPLITS = REPO / "manifests" / "splits.parquet"
EVALUATED = ("train", "calib", "val", "test_sealed", "fresh")


def licenses(detectors: set[str]) -> dict[str, str]:
    """Each pass's license, with the flags its weights carry in ``registry/models.yaml``.

    A fusion's row gives the fusion's own license and the flags of every component's weights.
    """
    models = {str(e["id"]): e for e in load_registry(REPO / "registry")["models"]}

    def flags_of(pass_id: str, flags: list[str]) -> None:
        for w in passes.weights_of(pass_id):
            raw = models.get(w.model_id, {}).get("license_flags", [])
            flags += [str(f) for f in raw if str(f) not in flags] if isinstance(raw, list) else []

    out: dict[str, str] = {}
    for detector in sorted(detectors):
        flags: list[str] = []
        if fusions.is_fusion(detector):
            fusion = fusions.load_fusion(detector)
            for c in fusion.meta.components:
                if c.pass_id in passes.PASSES:
                    flags_of(c.pass_id, flags)
            license_ = fusion.meta.license
        elif detector in passes.PASSES:
            flags_of(detector, flags)
            license_ = passes.load_pass(detector).meta.license
        else:
            out[detector] = "?"
            continue
        out[detector] = license_ + (f" ({', '.join(flags)})" if flags else "")
    return out


def pixel_passes(fusion_id: str) -> list[str]:
    """The fusion's components that look at pixels (not the provenance and watermark passes)."""
    origin = (Family.PROVENANCE, Family.WATERMARK)
    return [
        c.pass_id
        for c in fusions.load_fusion(fusion_id).meta.components
        if passes.load_pass(c.pass_id).meta.family not in origin
    ]


def benchmark_datasets() -> int:
    """How many datasets have images in the benchmark's splits."""
    _, pq = arrow()
    table = pq.read_table(SPLITS, columns=["dataset", "split"])
    pairs = zip(table.column("dataset").to_pylist(), table.column("split").to_pylist(), strict=True)
    return len({dataset for dataset, split in pairs if split in EVALUATED})


def profile_numbers(found: list[tuple[Path, dict[str, Any]]]) -> dict[str, Any]:
    """Each profile's fusion's ``val`` numbers, from its reports (:mod:`mpaid.profiles`)."""
    wanted = {p.fusion_id for p in profiles.profiles()}
    by_fusion: dict[str, list[dict[str, Any]]] = {}
    for _, report in found:
        if report["detector"] in wanted:
            by_fusion.setdefault(str(report["detector"]), []).append(report)
    return {f: profiles.summarize(reports) for f, reports in by_fusion.items()}


def rendered() -> dict[Path, str]:
    found = lb.reports(REPO / "results")
    table = lb.rows(found, REPO)
    numbers = profile_numbers(found)
    files_profiles = {profiles.ACCURACY: profiles.to_json(numbers)}
    files = {PAGE: lb.to_page(table, licenses({r["detector"] for r in table}))}
    if table or JSON.exists():
        files[JSON] = lb.to_json(table)
    fusion_id = fusions.DEFAULT[0]
    tri = {r["track"]: r["tri_state"] for _, r in found if r["detector"] == fusion_id}
    if tri:
        # The profiles' fusions have their own table in the README (PROFILES), not this one.
        singles = [r for r in table if r["detector"] not in ladder.BY_ID]
        view = readme.View(singles, fusion_id, pixel_passes(fusion_id))
        generated = readme.blocks(view, tri, benchmark_datasets())
        text = readme.render(README.read_text(), generated)
        files[README] = readme.replace_block(text, "PROFILES", profiles.table(numbers))
        files.update({REPO / path: svg for path, svg in readme.figure_files(view).items()})
    files.update(files_profiles)
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("command", choices=["write", "check"])
    args = parser.parse_args(argv)
    stale: list[Path] = []
    for path, text in rendered().items():
        if not path.exists() or path.read_text() != text:
            stale.append(path)
            if args.command == "write":
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
    verb = "rewrote" if args.command == "write" else "out of date:"
    for path in stale:
        print(f"{verb} {path.relative_to(REPO)}")
    return 1 if stale and args.command == "check" else 0


if __name__ == "__main__":
    sys.exit(main())
