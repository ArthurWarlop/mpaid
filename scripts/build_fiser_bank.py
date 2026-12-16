"""Embed the ``train`` split with FiSeR into the bank its kNN vote searches (``mpaid.passes.fiser``).

Usage (from the repository root):

    uv run python scripts/build_fiser_bank.py [--out PATH]

Reads every image of ``train``'s clean track, embeds it with the FiSeR encoder exactly as the pass
does, and writes ``<data root>/derived/fiser-bank/train-clean-<benchmark>.npz`` with the
normalized embeddings, the labels (0 real, 1 AI), the image ids and the bank's recipe, which the
pass checks when it reads the bank. Only ``train`` is ever read: never ``calib``, ``val`` or
``test_sealed`` (``CLAUDE.md`` rules 1, 3 and 12). About 10 minutes on MPS.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np

from mpaid import benchmark
from mpaid.eval import scoring, slices
from mpaid.image import ImageLoadError, load_image
from mpaid.passes import fiser

REPO = Path(__file__).resolve().parent.parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    if benchmark.VERSION != fiser.BANK_BENCHMARK:
        print(
            f"the benchmark is {benchmark.VERSION} but the pass's bank is {fiser.BANK_BENCHMARK}: "
            "bump the pass version and BANK_BENCHMARK first",
            file=sys.stderr,
        )
        return 1
    out: Path = args.out or fiser.bank_path()
    table = slices.load(REPO / "manifests", fiser.BANK_SPLIT, fiser.BANK_TRACK)
    detector = fiser.FiSeR()
    rows: list[np.ndarray] = []
    labels: list[int] = []
    ids: list[str] = []
    start = time.time()
    for done, (i, data) in enumerate(scoring.image_bytes(table, range(table.n)), start=1):
        try:
            image = load_image(data)
        except ImageLoadError as exc:
            print(f"  skipped {table.image_id[i]}: {exc}", file=sys.stderr)
            continue
        rows.append(detector.embedding(image))
        labels.append(int(table.labels[i]))
        ids.append(str(table.image_id[i]))
        if done % 500 == 0:
            print(f"  {done:,}/{table.n:,} ({done / (time.time() - start):.1f}/s)", flush=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    partial = out.with_name(out.name + ".partial.npz")
    np.savez(
        partial,
        embeddings=np.stack(rows).astype(np.float32),
        labels=np.array(labels, dtype=np.int8),
        image_ids=np.array(ids),
        recipe=np.array(fiser.recipe_id()),
    )
    partial.replace(out)
    real = labels.count(0)
    print(f"{len(rows):,} embeddings ({real:,} real, {len(rows) - real:,} AI) -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
