"""Fit the stacker fusion on ``calib`` and write its parameters (``mpaid.fusion.stacker``).

Usage (from the repository root):

    uv run python scripts/fit_fusion.py [--out PATH]

Reads the cached results of the stacker's pixel passes on every image of ``calib``, on the
robust, clean and metadata tracks (score them first with ``scripts/run_eval.py --split calib``),
leaves out the datasets a component was trained on (:data:`mpaid.fusion.stacker.EXCLUDED`),
weights each track's real and fake images equally, routes each image to its input regime
(:func:`mpaid.fusion.stacker.regime_of`), raises each regime's AI threshold for the real sets of
:data:`mpaid.fusion.stacker.MARGIN_SETS` held out in turn, and writes
``src/mpaid/fusion/params/stacker-<version>.json``. Only ``calib`` is ever read: never ``val``
or ``test_sealed`` (``CLAUDE.md`` rules 1 and 3).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from mpaid import benchmark
from mpaid.cache import ScoreCache
from mpaid.eval import scoring, slices
from mpaid.fusion import fit
from mpaid.fusion import stacker as st

REPO = Path(__file__).resolve().parent.parent
SPLIT = "calib"
TRACKS = ("robust", "clean", "metadata")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--out", type=Path, default=st.PARAMS_DIR / f"stacker-{st.VERSION}.json")
    args = parser.parse_args(argv)

    pixel = {c.pass_id: c for c in st.COMPONENTS if c.pass_id in st.PIXEL}
    scores: dict[str, list[float]] = {p: [] for p in st.PIXEL}
    labels: list[int] = []
    weights: list[float] = []
    groups: list[int] = []
    small: list[bool] = []
    held_out: dict[str, list[bool]] = {name: [] for name in st.MARGIN_SETS}
    images: dict[str, dict[str, int]] = {}
    with ScoreCache() as cache:
        for track in TRACKS:
            table = slices.load(REPO / "manifests", SPLIT, track)
            keep = ~np.isin(table.datasets, st.EXCLUDED)
            results = {
                p: scoring.cached_results(p, c.version, table, cache, variant=c.variant)
                for p, c in pixel.items()
            }
            masks = {s.name: s.mask for s in table.slices}
            fake = table.labels == 1
            counts = {"real": int((keep & ~fake).sum()), "fake": int((keep & fake).sum())}
            images[track] = counts
            for i in np.flatnonzero(keep).tolist():
                for p in st.PIXEL:
                    score = results[p][i].score
                    scores[p].append(np.nan if score is None else score)
                label = int(table.labels[i])
                labels.append(label)
                weights.append(1.0 / counts["fake" if label == 1 else "real"])
                groups.append(int(table.groups[i]))
                small.append(st.regime_of({p: results[p][i] for p in st.PIXEL}) == "small")
                for name in st.MARGIN_SETS:
                    held_out[name].append(bool(masks[name][i]) if name in masks else False)
    params = fit.fit(
        {p: np.array(v, dtype=np.float64) for p, v in scores.items()},
        np.array(labels, dtype=np.int64),
        np.array(weights, dtype=np.float64),
        groups,
        np.array(small, dtype=np.bool_),
        {name: np.array(v, dtype=np.bool_) for name, v in held_out.items()},
    )
    params["fitted_on"] = {
        "benchmark_version": benchmark.VERSION,
        "split": SPLIT,
        "tracks": list(TRACKS),
        "excluded_datasets": list(st.EXCLUDED),
        "images": images,
    }
    st.Params.from_json(params)  # the file must load
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(params, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {args.out}")
    for name, regime in params["regimes"].items():
        t, n = regime["thresholds"], regime["images"]
        print(
            f"  {name}: {n['real']:,} real and {n['fake']:,} fake images;"
            f" AI above {t['ai']:.4f}, real below {t['real']:.4f}"
            f" (usual AI threshold {t['usual_ai']:.4f}; held out: {t['margin']})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
