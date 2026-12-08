"""Download the weights of registered passes into the data root, checked against their SHA-256.

Usage (from the repository root):

    uv run python scripts/fetch_weights.py [ID ...]

Each ID is a pass id or a model id from ``registry/models.yaml``; without IDs it fetches the
weights of every registered pass. Files already in place are verified, not downloaded again;
an interrupted download resumes. Weights land in ``<data root>/models/<model id>/``.
"""

from __future__ import annotations

import argparse
import sys

from mpaid.passes import registry
from mpaid.weights import WeightFile, fetch_weights, models_dir


def _wanted(ids: list[str]) -> list[WeightFile]:
    known = {pass_id: registry.weights_of(pass_id) for pass_id in registry.PASSES}
    if not ids:
        return [w for files in known.values() for w in files]
    out: list[WeightFile] = []
    for item in ids:
        files = known.get(item) or tuple(
            w for ws in known.values() for w in ws if w.model_id == item
        )
        if not files:
            raise SystemExit(f"{item}: not a registered pass, nor a model one of them loads")
        out.extend(w for w in files if w not in out)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args(argv)
    files = _wanted(list(args.ids))
    if not files:
        print("no weights to fetch: no registered pass declares any")
        return 0
    total = sum(w.size for w in files)
    print(f"{len(files)} file(s), {total / 1e9:.2f} GB, into {models_dir()}")
    for w in files:
        path = fetch_weights(w)
        print(f"  ok {w.model_id}/{w.filename} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
