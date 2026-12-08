"""Score passes on a split through the score cache and write their reports (``make eval``).

Usage (from the repository root):

    uv run python scripts/run_eval.py [--pass ID ...] [--split val]
        [--track robust clean metadata] [--variant TEXT] [--abstain-as SCORE]
        [--exclude DATASET ...] [--out results/eval]

Without ``--pass`` it evaluates ``mpaid.passes.registry.DEFAULT``. Each pass is scored on every
image of the split and track (cached results are reused, misses are run and cached), then
reported with ``mpaid.eval.runner``: ``<out>/<pass>/<split>-<track>.json`` and ``.md``.
``--variant`` names what the cache key must tell apart besides the pass version (for example
``mps-bf16``); ``--abstain-as`` is the score that stands in for an abstention, recorded in the
report. ``test_sealed`` is refused outside the release workflow.
"""

from __future__ import annotations

import argparse
import sys
import time
from collections.abc import Callable
from pathlib import Path

from mpaid.cache import ScoreCache
from mpaid.eval import runner, scoring, slices
from mpaid.passes import registry

REPO = Path(__file__).resolve().parent.parent


def _progress(label: str) -> Callable[[int, int], None]:
    start = time.time()

    def report(done: int, total: int) -> None:
        if done % 500 == 0 or done == total:
            rate = done / max(time.time() - start, 1e-9)
            print(f"  {label}: {done:,}/{total:,} ({rate:.1f}/s)", flush=True)

    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--pass", dest="passes", nargs="*", default=None)
    parser.add_argument("--split", default="val", choices=slices.SPLITS)
    parser.add_argument("--track", nargs="*", default=["robust", "clean"], choices=slices.TRACKS)
    parser.add_argument("--variant", default="")
    parser.add_argument("--abstain-as", type=float, default=None)
    parser.add_argument("--exclude", nargs="*", default=[])
    parser.add_argument("--out", type=Path, default=REPO / "results" / "eval")
    args = parser.parse_args(argv)

    passes = list(args.passes) if args.passes is not None else list(registry.DEFAULT)
    if not passes:
        print("no passes to evaluate: mpaid.passes.registry.DEFAULT is empty (Phase 3 baselines)")
        return 0
    with ScoreCache() as cache:
        for pass_id in passes:
            detector = registry.load_pass(pass_id)
            for track in args.track:
                table = slices.load(REPO / "manifests", args.split, track)
                results = scoring.score_pass(
                    detector,
                    table,
                    cache,
                    variant=args.variant,
                    progress=_progress(f"{pass_id} {track}"),
                )
                scores, abstained = scoring.report_scores(table, results, args.abstain_as)
                result = runner.evaluate(
                    table, scores, detector=pass_id, exclude_datasets=args.exclude
                )
                result.update(
                    pass_version=detector.meta.version,
                    variant=args.variant,
                    abstentions=abstained,
                    abstain_as=args.abstain_as,
                    runtime_ms_median=sorted(r.runtime_ms for r in results)[len(results) // 2],
                )
                path = runner.write_report(result, args.out)
                primary = result["summary"]["macro_tpr_at_1pct_fpr"]
                print(
                    f"{pass_id} {args.split}-{track}: macro TPR at 1% FPR"
                    f" {100 * primary['value']:.1f}% [{100 * primary['low']:.1f},"
                    f" {100 * primary['high']:.1f}] -> {path.relative_to(REPO)}"
                )
    return 0


if __name__ == "__main__":
    sys.exit(main())
