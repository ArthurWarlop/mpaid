"""Score passes on a split through the score cache and write their reports (``make eval``).

Usage (from the repository root):

    uv run python scripts/run_eval.py [--pass ID[@VERSION] ...] [--split val]
        [--track robust clean metadata] [--variant TEXT] [--abstain-as SCORE]
        [--exclude DATASET ...] [--out results/eval] [--scores] [--scores-dir DIR]

Without ``--pass`` it evaluates ``mpaid.passes.registry.DEFAULT``, then
``mpaid.fusion.registry.DEFAULT``. Each pass is scored on every image of the split and track
(cached results are reused, misses are run and cached), then reported with ``mpaid.eval.runner``:
``<out>/<pass>/<split>-<track>.json`` and ``.md``. A fusion id is evaluated from its components'
cached results (``mpaid.eval.scoring.fuse``): score its passes first. Its report adds the
tri-state verdicts and the components it read.
``--variant`` names what the cache key must tell apart besides the pass version (for example
``mps-bf16``); ``--abstain-as`` is the score that stands in for an abstention, recorded in the
report. ``test_sealed`` is refused outside the release workflow.

``ID@VERSION`` names a version other than the current code's (the baseline side of a gate run,
after the pull request bumped the pass): it is read from the score cache only, never run, and
any image it has no cached result for is an error. Its report goes to ``<out>/ID@VERSION/``.

``--scores`` also writes, per pass and track, the scores the report used (abstentions replaced
by ``--abstain-as``) as ``<scores-dir>/<split>/<ID>@<VERSION>[+<variant>]/<track>.parquet``,
with the columns ``image_id`` and ``score`` for every image of the split and track: the files
``scripts/gate.py`` reads. ``--scores-dir`` defaults to ``$MPAID_DATA_ROOT/scores``.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from collections.abc import Callable
from pathlib import Path

from mpaid import benchmark
from mpaid.cache import ScoreCache
from mpaid.eval import runner, scoring, slices
from mpaid.fusion import registry as fusions
from mpaid.fusion.base import Fusion
from mpaid.passes import registry
from mpaid.passes.base import Pass, PassResult
from mpaid.paths import data_root

REPO = Path(__file__).resolve().parent.parent


def _progress(label: str) -> Callable[[int, int], None]:
    start = time.time()

    def report(done: int, total: int) -> None:
        if done % 500 == 0 or done == total:
            rate = done / max(time.time() - start, 1e-9)
            print(f"  {label}: {done:,}/{total:,} ({rate:.1f}/s)", flush=True)

    return report


def scores_path(
    scores_dir: Path, split: str, pass_id: str, version: str, variant: str, track: str
) -> Path:
    """Where ``--scores`` writes the scores of one pass version, variant, split and track."""
    name = f"{pass_id}@{version}"
    if variant:
        name += "+" + re.sub(r"[^A-Za-z0-9._-]", "_", variant)
    return scores_dir / split / name / f"{track}.parquet"


def _shown(path: Path) -> str:
    return str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--pass", dest="passes", nargs="*", default=None, metavar="ID[@VERSION]")
    parser.add_argument("--split", default="val", choices=slices.SPLITS)
    parser.add_argument("--track", nargs="*", default=["robust", "clean"], choices=slices.TRACKS)
    parser.add_argument("--variant", default="")
    parser.add_argument("--abstain-as", type=float, default=None)
    parser.add_argument("--exclude", nargs="*", default=[])
    parser.add_argument("--out", type=Path, default=REPO / "results" / "eval")
    parser.add_argument("--scores", action="store_true", help="also write the gate's parquets")
    parser.add_argument("--scores-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    default = [*registry.DEFAULT, *fusions.DEFAULT]
    passes = list(args.passes) if args.passes is not None else default
    if not passes:
        print("no passes to evaluate: mpaid.passes.registry.DEFAULT is empty (Phase 3 baselines)")
        return 0
    scores_dir: Path = args.scores_dir if args.scores_dir is not None else data_root() / "scores"
    with ScoreCache() as cache:
        for spec in passes:
            pass_id, _, wanted = str(spec).partition("@")
            fusion: Fusion | None = None
            detector: Pass | None = None
            if fusions.is_fusion(pass_id):
                fusion = fusions.load_fusion(pass_id)
                current = fusion.meta.version
            else:
                detector = registry.load_pass(pass_id)
                current = detector.meta.version
            version = wanted or current
            run = version == current
            label = pass_id if run else f"{pass_id}@{version}"
            for track in args.track:
                table = slices.load(REPO / "manifests", args.split, track)
                results: list[PassResult]
                if run and fusion is not None:
                    results = scoring.fuse(
                        fusion,
                        table,
                        cache,
                        variant=args.variant,
                        progress=_progress(f"{pass_id} {track}"),
                    )
                elif run and detector is not None:
                    results = scoring.score_pass(
                        detector,
                        table,
                        cache,
                        variant=args.variant,
                        progress=_progress(f"{pass_id} {track}"),
                    )
                else:
                    results = scoring.cached_results(
                        pass_id, version, table, cache, variant=args.variant
                    )
                scores, abstained = scoring.report_scores(table, results, args.abstain_as)
                verdicts = scoring.verdicts(table, results) if fusion is not None else None
                result = runner.evaluate(
                    table,
                    scores,
                    detector=label,
                    exclude_datasets=args.exclude,
                    verdicts=verdicts,
                )
                runtime = sorted(r.runtime_ms for r in results)[len(results) // 2]
                result.update(
                    pass_version=version,
                    variant=args.variant,
                    abstentions=abstained,
                    abstain_as=args.abstain_as,
                    runtime_ms_median=runtime,
                )
                if fusion is not None and run:
                    result["components"] = [
                        {"pass_id": c.pass_id, "version": c.version, "variant": c.variant}
                        for c in fusion.meta.components
                    ]
                path = runner.write_report(result, args.out)
                primary = result["summary"]["macro_tpr_at_1pct_fpr"]
                print(
                    f"{label} {args.split}-{track}: macro TPR at 1% FPR"
                    f" {100 * primary['value']:.1f}% [{100 * primary['low']:.1f},"
                    f" {100 * primary['high']:.1f}] -> {_shown(path)}"
                )
                if args.scores:
                    written = scoring.write_scores(
                        scores_path(scores_dir, args.split, pass_id, version, args.variant, track),
                        table,
                        scores,
                        {
                            "pass_id": pass_id,
                            "pass_version": version,
                            "variant": args.variant,
                            "abstain_as": str(args.abstain_as),
                            "benchmark_version": benchmark.VERSION,
                            "runtime_ms_median": f"{runtime:.3f}",
                        },
                    )
                    print(f"  scores -> {_shown(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
