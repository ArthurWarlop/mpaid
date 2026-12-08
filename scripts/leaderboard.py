"""Build the leaderboard from the committed ``val`` reports (``results/eval``).

Usage (from the repository root):

    uv run python scripts/leaderboard.py write|check

``write`` rewrites ``results/leaderboard.json`` and the README section between the leaderboard
markers; ``check`` (run by ``make test``) fails when either is out of date with the reports.
The license column comes from each pass and the registry entries of the weights it loads.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mpaid.eval import leaderboard as lb
from mpaid.passes import registry as passes
from mpaid.registry import load_registry

REPO = Path(__file__).resolve().parent.parent
README = REPO / "README.md"
JSON = REPO / "results" / "leaderboard.json"


def licenses(detectors: set[str]) -> dict[str, str]:
    """Each pass's license, with the flags its weights carry in ``registry/models.yaml``."""
    models = {str(e["id"]): e for e in load_registry(REPO / "registry")["models"]}
    out: dict[str, str] = {}
    for detector in sorted(detectors):
        if detector not in passes.PASSES:
            out[detector] = "?"
            continue
        flags: list[str] = []
        for w in passes.weights_of(detector):
            raw = models.get(w.model_id, {}).get("license_flags", [])
            flags += [str(f) for f in raw if str(f) not in flags] if isinstance(raw, list) else []
        license_ = passes.load_pass(detector).meta.license
        out[detector] = license_ + (f" ({', '.join(flags)})" if flags else "")
    return out


def rendered() -> dict[Path, str]:
    table = lb.rows(lb.reports(REPO / "results"), REPO)
    section = lb.to_markdown(table, licenses({r["detector"] for r in table}))
    files = {README: lb.replace_section(README.read_text(), section)}
    if table or JSON.exists():
        files[JSON] = lb.to_json(table)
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
