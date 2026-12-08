"""Evaluate one detector's scores on one split and track.

Usage (from the repository root):

    uv run python scripts/evaluate.py SCORES.parquet --detector NAME [--split val]
        [--track robust] [--exclude DATASET ...] [--out results/eval]

``SCORES.parquet`` has one row per image: ``image_id`` (as in the manifests) and ``score``
(P(AI) in [0, 1]) for the given track. Every image of the split and track needs a score. Writes
``<out>/<detector>/<split>-<track>.json`` and ``.md`` (``mpaid.eval.runner``). ``test_sealed`` is
refused outside the release workflow.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mpaid.data import manifest as mf
from mpaid.eval import runner, slices

REPO = Path(__file__).resolve().parent.parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("scores", type=Path)
    parser.add_argument("--detector", required=True)
    parser.add_argument("--split", default="val", choices=slices.SPLITS)
    parser.add_argument("--track", default="robust", choices=slices.TRACKS)
    parser.add_argument("--exclude", nargs="*", default=[], help="datasets to leave out")
    parser.add_argument("--out", type=Path, default=REPO / "results" / "eval")
    args = parser.parse_args(argv)

    _pa, pq = mf.arrow()
    rows = pq.read_table(args.scores, columns=["image_id", "score"]).to_pylist()
    scores = {r["image_id"]: float(r["score"]) for r in rows}
    table = slices.load(REPO / "manifests", args.split, args.track)
    result = runner.evaluate(table, scores, detector=args.detector, exclude_datasets=args.exclude)
    out = args.out / args.detector
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{args.split}-{args.track}"
    (out / f"{stem}.json").write_text(json.dumps(result, indent=1, allow_nan=True) + "\n")
    (out / f"{stem}.md").write_text(runner.to_markdown(result))
    primary = result["summary"]["macro_tpr_at_1pct_fpr"]
    print(
        f"{args.detector} {stem}: macro TPR at 1% FPR {100 * primary['value']:.1f}%"
        f" [{100 * primary['low']:.1f}, {100 * primary['high']:.1f}], n {primary['n']:,}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
