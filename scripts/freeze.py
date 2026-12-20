"""Record the files that define the current benchmark version, or check them.

Usage (from the repository root):

    uv run python scripts/freeze.py record    # add the current version to manifests/benchmark.json
    uv run python scripts/freeze.py check     # exit 1 if the defining files changed

``manifests/benchmark.json`` maps each benchmark version (``mpaid.benchmark.VERSION``) to the
SHA-256 of the files that define it: the splits, the tracks and the leakage test result. A
version's entry is never rewritten: if those files change, the change is a harness change and
needs a new version (``CLAUDE.md`` rule 2).
"""

from __future__ import annotations

import argparse
import collections
import datetime
import json
import sys
from pathlib import Path
from typing import Any

from mpaid import benchmark
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent
RECORD = REPO / "manifests" / "benchmark.json"
DEFINING = ("manifests/splits.parquet", "manifests/tracks.parquet", "results/leakage.json")
SPLITS = ("train", "calib", "val", "test_sealed", "fresh")


def digests() -> dict[str, str]:
    return {path: mf.sha256_file(REPO / path) for path in DEFINING}


def images() -> dict[str, int]:
    """Images per split (rows counted; no image is read)."""
    _pa, pq = mf.arrow()
    split = pq.read_table(REPO / "manifests" / "splits.parquet", columns=["split"]).column(0)
    counts = collections.Counter(split.to_pylist())
    return {s: counts[s] for s in SPLITS}


def load() -> dict[str, Any]:
    if not RECORD.exists():
        return {"versions": {}}
    return json.loads(RECORD.read_text())


def problems() -> list[str]:
    """Why the defining files do not match the record of the current version, if they don't."""
    entry = load()["versions"].get(benchmark.VERSION)
    if entry is None:
        return [f"benchmark {benchmark.VERSION} is not recorded: run `scripts/freeze.py record`"]
    current = digests()
    return [
        f"{path} changed since benchmark {benchmark.VERSION} was recorded: bump the version"
        for path, digest in entry["sha256"].items()
        if current.get(path) != digest
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("command", choices=["record", "check"])
    args = parser.parse_args(argv)
    record = load()
    if args.command == "record" and benchmark.VERSION not in record["versions"]:
        record["versions"][benchmark.VERSION] = {
            "recorded": datetime.date.today().isoformat(),
            "images": images(),
            "sha256": digests(),
        }
        RECORD.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
        print(f"recorded benchmark {benchmark.VERSION} in {RECORD.relative_to(REPO)}")
    issues = problems()
    for issue in issues:
        print(issue)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
