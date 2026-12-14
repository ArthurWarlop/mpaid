"""Run the merge gate: compare a candidate's scores with the baseline's on val.

Usage (from the repository root):

    uv run python scripts/gate.py --baseline BASE.parquet --candidate CAND.parquet
        [--clean-baseline BASE.parquet --clean-candidate CAND.parquet]
        [--runtime BASE_MS CAND_MS] [--runtime-justified] [--exclude DATASET ...]
        [--out results/gate]
    uv run python scripts/gate.py --fusion --baseline ... --candidate ... --clean-baseline ...
        --clean-candidate ... --metadata-baseline ... --metadata-candidate ... [...]

Each scores file has ``image_id`` and ``score`` for every image of ``val`` on the robust track
(the ``--clean-*`` files on the clean track: the secondary metric, reported but not gated; the
``--metadata-*`` files on the original files). ``--fusion`` applies the fusion rule, which gates
all three tracks and asks for a gain on the robust track or the original files
(``mpaid.eval.gate.compare_fusion``). ``--exclude`` leaves out the datasets a
detector on either side was trained on. Writes ``<out>/gate.json`` and ``gate.md`` (the table
posted on the pull request) and exits 1 when the gate fails (``mpaid.eval.gate``).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mpaid.data import manifest as mf
from mpaid.eval import gate, slices

REPO = Path(__file__).resolve().parent.parent


def _scores(path: Path) -> dict[str, float]:
    _pa, pq = mf.arrow()
    return {
        r["image_id"]: float(r["score"])
        for r in pq.read_table(path, columns=["image_id", "score"]).to_pylist()
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--clean-baseline", type=Path)
    parser.add_argument("--clean-candidate", type=Path)
    parser.add_argument("--metadata-baseline", type=Path)
    parser.add_argument("--metadata-candidate", type=Path)
    parser.add_argument("--fusion", action="store_true", help="apply the fusion rule")
    parser.add_argument("--exclude", nargs="*", default=[])
    parser.add_argument("--runtime", type=float, nargs=2, metavar=("BASE", "CAND"))
    parser.add_argument("--runtime-justified", action="store_true")
    parser.add_argument("--out", type=Path, default=REPO / "results" / "gate")
    args = parser.parse_args(argv)
    runtime = tuple(args.runtime) if args.runtime else None

    if args.fusion:
        files = {
            "robust": (args.baseline, args.candidate),
            "clean": (args.clean_baseline, args.clean_candidate),
            "metadata": (args.metadata_baseline, args.metadata_candidate),
        }
        missing = [t for t, pair in files.items() if None in pair]
        if missing:
            parser.error(f"--fusion needs baseline and candidate scores of: {', '.join(missing)}")
        result = gate.compare_fusion(
            {t: slices.load(REPO / "manifests", "val", t) for t in files},
            {t: _scores(b) for t, (b, _c) in files.items()},
            {t: _scores(c) for t, (_b, c) in files.items()},
            runtime=runtime,
            runtime_justified=args.runtime_justified,
            exclude_datasets=args.exclude,
        )
        text = gate.fusion_markdown(result)
    else:
        table = slices.load(REPO / "manifests", "val", "robust")
        result = gate.compare(
            table,
            _scores(args.baseline),
            _scores(args.candidate),
            runtime=runtime,
            runtime_justified=args.runtime_justified,
            exclude_datasets=args.exclude,
        )
        if args.clean_baseline and args.clean_candidate:
            clean = slices.load(REPO / "manifests", "val", "clean")
            secondary = gate.compare(
                clean,
                _scores(args.clean_baseline),
                _scores(args.clean_candidate),
                exclude_datasets=args.exclude,
            )
            result["secondary"] = {"track": "clean", "rules": secondary["rules"][:1]}
        text = gate.to_markdown(result, result.get("secondary"))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "gate.json").write_text(json.dumps(result, indent=1) + "\n")
    (args.out / "gate.md").write_text(text)
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
