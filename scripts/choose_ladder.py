"""Choose the rungs of the fusion size ladder on calib (``mpaid.fusion.ladder``).

Usage (from the repository root):

    uv run python scripts/choose_ladder.py [PASS ...] [--out FILE]

Applies the rules written down in ``EXPERIMENTS.md`` on 2026-12-18 ("A ladder of fusion sizes"),
before the scores they read were complete, with MPAID's own fitting code (``mpaid.fusion.fit``):

- every row is a ``calib`` image of one of the three tracks, GenImage SD v1.4 left out; a rung's
  score is its stacking fusion's out-of-fold score, combined with the provenance, watermark and
  metadata passes as the fusion does (the highest score), an abstention scored 0.5;
- the measure is the mean over the tracks of the TPR over all fakes at the 1% FPR threshold of
  the main pool's real images;
- rung 1 is the pair from two quorum groups with the highest measure per GB among pairs where
  each pass adds at least 1 point to the other alone; each next rung adds the candidate with the
  highest gain per added GB among those that add at least 1 point with a paired 95% interval
  (500 group resamples) above 0; the ladder stops when none does, or at six rungs.

The candidates default to the eight of the rules; name fewer to try the script. Reads only the
score cache; writes the rungs and every measure to ``--out`` (JSON) and prints them.
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from mpaid.cache import ScoreCache
from mpaid.eval import scoring, slices
from mpaid.fusion import fit
from mpaid.fusion import stacker as st
from mpaid.passes.registry import weights_of

REPO = Path(__file__).resolve().parent.parent
CANDIDATES = (
    "community_forensics",
    "cure",
    "dda",
    "smaug",
    "fiser",
    "nonescape_mini",
    "bfree",
    "patchcraft",
)
VERSION = {"fiser": "2"}
TRACKS = ("robust", "clean", "metadata")
OTHER = (*st.SHORT_CIRCUIT, st.DECLARED)
MAX_RUNGS = 6
RESAMPLES = 500

Floats = NDArray[np.float64]


class Rows:
    """The calib rows: every pass's score, labels, weights, groups and tracks."""

    def __init__(self, candidates: Sequence[str]) -> None:
        prob: dict[str, list[float]] = {p: [] for p in candidates}
        other: list[float] = []
        y: list[int] = []
        w: list[float] = []
        g: list[int] = []
        small: list[bool] = []
        track_of: list[str] = []
        main: list[bool] = []
        with ScoreCache() as cache:
            for track in TRACKS:
                t = slices.load(REPO / "manifests", "calib", track)
                keep = np.flatnonzero(~np.isin(t.datasets, st.EXCLUDED))
                res = {
                    p: scoring.cached_results(
                        p, VERSION.get(p, "1"), t, cache, variant=st.PIXEL_VARIANT
                    )
                    for p in candidates
                }
                oth = {p: scoring.cached_results(p, "1", t, cache) for p in OTHER}
                dda = scoring.cached_results("dda", "1", t, cache, variant=st.PIXEL_VARIANT)
                n = {lab: int((t.labels[keep] == lab).sum()) for lab in (0, 1)}
                for i in keep.tolist():
                    for p in candidates:
                        s = res[p][i].score
                        prob[p].append(np.nan if s is None else s)
                    found = [s for p in OTHER if (s := oth[p][i].score) is not None]
                    other.append(max(found, default=np.nan))
                    label = int(t.labels[i])
                    y.append(label)
                    w.append(1 / n[label])
                    g.append(int(t.groups[i]))
                    small.append(st.STACKER.regime_of({"dda": dda[i]}) == "small")
                    track_of.append(track)
                    main.append(bool(t.main[i]))
        self.prob = {p: np.array(v, dtype=np.float64) for p, v in prob.items()}
        self.z = {
            p: np.array([st.logit(float(v)) if v == v else np.nan for v in a])
            for p, a in self.prob.items()
        }
        self.other = np.array(other, dtype=np.float64)
        self.y = np.array(y, dtype=np.int64)
        self.w = np.array(w, dtype=np.float64)
        self.g = np.array(g, dtype=np.int64)
        self.small = np.array(small, dtype=np.bool_)
        self.track = np.array(track_of)
        self.main = np.array(main, dtype=np.bool_)
        self.fold = fit.folds(self.g.tolist())
        self._scores: dict[tuple[str, ...], Floats] = {}

    def score(self, passes: Sequence[str]) -> Floats:
        """Each row's out-of-fold fused score for a rung reading ``passes``."""
        key = tuple(sorted(passes, key=CANDIDATES.index))
        if key in self._scores:
            return self._scores[key]
        design = st.Design("ladder_tmp", "0", key, routed="dda" in key)
        out = np.full(len(self.y), np.nan)
        for name in design.regimes:
            if name == "small":
                rows = self.small
            elif name == "large":
                rows = ~self.small
            else:
                rows = np.ones(len(self.y), dtype=np.bool_)
            _, oof = fit.regime_out_of_fold(
                name,
                {p: self.z[p][rows] for p in key},
                {p: self.prob[p][rows] for p in key},
                self.y[rows],
                self.w[rows],
                self.fold[rows],
                design,
            )
            out[rows] = oof
        out = np.fmax(out, self.other)  # the provenance, watermark and metadata passes
        out = np.where(np.isnan(out), 0.5, out)  # as the evaluation scores an abstention
        self._scores[key] = out
        return out

    def measure(self, score: Floats, rows: NDArray[np.int64] | None = None) -> list[float]:
        """The mean over the tracks, then each track's TPR at 1% FPR, in percent."""
        idx = np.arange(len(self.y)) if rows is None else rows
        per: list[float] = []
        for t in TRACKS:
            m = idx[self.track[idx] == t]
            s, yy, mm = score[m], self.y[m], self.main[m]
            threshold = np.quantile(s[(yy == 0) & mm], 0.99, method="higher")
            per.append(100 * float((s[yy == 1] > threshold).mean()))
        return [float(np.mean(per)), *per]


def size(passes: Sequence[str]) -> float:
    """The download of the passes' distinct weight files, in GB."""
    files = {(wf.model_id, wf.filename): wf.size for p in passes for wf in weights_of(p)}
    return sum(files.values()) / 1e9


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("passes", nargs="*", default=list(CANDIDATES))
    parser.add_argument("--out", type=Path, default=Path("ladder.json"))
    args = parser.parse_args(argv)
    candidates: tuple[str, ...] = tuple(args.passes)

    rows = Rows(candidates)
    groups, inverse = np.unique(rows.g, return_inverse=True)
    order = np.argsort(inverse, kind="stable")
    by_group = np.split(order, np.cumsum(np.bincount(inverse))[:-1])
    rng = np.random.default_rng(0)
    draws = [
        np.concatenate([by_group[j] for j in rng.integers(0, len(groups), len(groups))])
        for _ in range(RESAMPLES)
    ]

    def gain_ci(before: Floats, after: Floats) -> list[float]:
        d = [rows.measure(after, r)[0] - rows.measure(before, r)[0] for r in draws]
        return [round(float(x), 2) for x in np.percentile(d, [2.5, 97.5])]

    def entry(k: int, passes: list[str], **extra: Any) -> dict[str, Any]:
        m = rows.measure(rows.score(passes))
        return {
            "rung": k,
            "passes": passes,
            "gb": round(size(passes), 3),
            "measure": round(m[0], 2),
            "tracks": [round(v, 2) for v in m[1:]],
            **extra,
        }

    single = {p: rows.measure(rows.score([p]))[0] for p in candidates}
    print("singles", {p: round(v, 2) for p, v in single.items()}, flush=True)
    pairs: list[tuple[float, float, str, str]] = []
    for a, b in itertools.combinations(candidates, 2):
        if st.GROUPS[a] == st.GROUPS[b]:
            continue
        m = rows.measure(rows.score([a, b]))[0]
        admissible = m - single[a] >= 1 and m - single[b] >= 1
        gb = size([a, b])
        print(f"  pair {a}+{b}: {m:.2f} at {gb:.3f} GB, {m / gb:.1f} per GB, "
              f"each adds a point: {admissible}", flush=True)  # fmt: skip
        if admissible:
            pairs.append((m / gb, m, a, b))
    if not pairs:
        print("no admissible first rung")
        return 1
    _, _, a, b = max(pairs)
    ladder = [[a, b]]
    log = [entry(1, ladder[0])]
    print("rung 1:", log[-1], flush=True)
    while len(ladder) < MAX_RUNGS:
        base = ladder[-1]
        before = rows.score(base)
        base_measure = rows.measure(before)[0]
        best: tuple[float, str, float, list[float]] | None = None
        for p in candidates:
            if p in base:
                continue
            after = rows.score([*base, p])
            gain = rows.measure(after)[0] - base_measure
            extra = size([*base, p]) - size(base)
            ci = gain_ci(before, after) if gain >= 1 else None
            admissible = ci is not None and ci[0] > 0
            print(f"  +{p}: {gain:+.2f} {ci} for {extra:.3f} GB, admissible {admissible}",
                  flush=True)  # fmt: skip
            if ci is not None and admissible:
                per_gb = gain / max(extra, 1e-3)
                if best is None or per_gb > best[0]:
                    best = (per_gb, p, gain, ci)
        if best is None:
            print("no candidate adds a point: the ladder stops", flush=True)
            break
        ladder.append([*base, best[1]])
        log.append(entry(len(ladder), ladder[-1], gain=round(best[2], 2), gain_ci=best[3]))
        print(f"rung {len(ladder)}:", log[-1], flush=True)
    result = {"candidates": list(candidates), "singles": single, "ladder": log}
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print("wrote", args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
