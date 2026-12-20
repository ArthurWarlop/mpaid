"""Choose stacker v7's design on calib (``EXPERIMENTS.md``, 2026-12-20, rules).

Usage (from the repository root):

    uv run python scripts/choose_stacker_v7.py [--out FILE]

Applies the rules written down before any fit of this version (tag
``rules/stacker-v7-2026-12-20``), with MPAID's own fitting code (``mpaid.fusion.fit``):

- every row is a ``calib`` image of one of the three tracks, GenImage SD v1.4 left out; a design's
  score is its stacking fusion's out-of-fold score, combined with the provenance, watermark and
  metadata passes as the fusion does (the highest score), an abstention scored 0.5. The regime
  under test uses the candidate; the other regime keeps version 2's design;
- the hard real sets (human art, phone photos, RRDataset's reals) weigh ``m`` times an ordinary
  real image in the fit, the real class rescaled per track to weigh as much as the fakes;
- TPR over all fakes and FPR of each hard real set at each design's own 1% FPR threshold on the
  main pool's real images, per track; held out: the regime is refitted without the set, which is
  scored by the refit and read at the refit's threshold;
- paired 95% intervals from 500 group resamples against version 2's design.

Reads only the score cache; writes every measure to ``--out`` (JSON) and prints the choice.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from mpaid.cache import ScoreCache
from mpaid.eval import scoring, slices
from mpaid.fusion import fit
from mpaid.fusion import stacker as st

REPO = Path(__file__).resolve().parent.parent
PASSES = ("community_forensics", "cure", "dda", "fiser", "smaug")
VERSION = {"fiser": "2"}
TRACKS = ("robust", "clean", "metadata")
OTHER = (*st.SHORT_CIRCUIT, st.DECLARED)
HARD = ("human-art", "phone-photo", "rrdataset real")
WEIGHTS = (1.0, 4.0, 16.0)
RESAMPLES = 500
V2 = {"small": ("cure",), "large": ("community_forensics", "cure", "dda")}
SETS = {
    "small": [("cure",), ("cure", "fiser"), ("cure", "smaug"), ("cure", "fiser", "smaug")],
    "large": [
        V2["large"],
        (*V2["large"], "fiser"),
        (*V2["large"], "smaug"),
        (*V2["large"], "fiser", "smaug"),
    ],
}
GAIN = {"small": 1.0, "large": 0.5}
MEASURED = {"small": ("robust", "clean"), "large": ("metadata",)}
FPR_TRACK = {"small": "robust", "large": "metadata"}
CHOICE_TRACK = {"small": "robust", "large": "metadata"}
TIE = 0.5

Floats = NDArray[np.float64]
Bools = NDArray[np.bool_]


@dataclass(frozen=True)
class Candidate:
    regime: str
    passes: tuple[str, ...]
    m: float

    @property
    def name(self) -> str:
        return f"{self.regime}:{'+'.join(self.passes)}:m{self.m:g}"


class Rows:
    """The calib rows: every pass's score, labels, groups, tracks and the hard real sets."""

    def __init__(self) -> None:
        prob: dict[str, list[float]] = {p: [] for p in PASSES}
        other: list[float] = []
        y: list[int] = []
        g: list[int] = []
        small: list[bool] = []
        track_of: list[str] = []
        main: list[bool] = []
        dataset: list[str] = []
        hard: dict[str, list[bool]] = {h: [] for h in HARD}
        with ScoreCache() as cache:
            for track in TRACKS:
                t = slices.load(REPO / "manifests", "calib", track)
                keep = np.flatnonzero(~np.isin(t.datasets, st.EXCLUDED))
                masks = {
                    s.name: np.asarray(s.mask)
                    for s in t.slices
                    if s.label == "real" and s.name in HARD
                }
                res = {
                    p: scoring.cached_results(
                        p, VERSION.get(p, "1"), t, cache, variant=st.PIXEL_VARIANT
                    )
                    for p in PASSES
                }
                oth = {p: scoring.cached_results(p, "1", t, cache) for p in OTHER}
                for i in keep.tolist():
                    for p in PASSES:
                        s = res[p][i].score
                        prob[p].append(np.nan if s is None else s)
                    found = [s for p in OTHER if (s := oth[p][i].score) is not None]
                    other.append(max(found, default=np.nan))
                    y.append(int(t.labels[i]))
                    g.append(int(t.groups[i]))
                    small.append(st.STACKER.regime_of({"dda": res["dda"][i]}) == "small")
                    track_of.append(track)
                    main.append(bool(t.main[i]))
                    dataset.append(str(t.datasets[i]))
                    for h in HARD:
                        hard[h].append(bool(masks[h][i]))
        self.prob = {p: np.array(v, dtype=np.float64) for p, v in prob.items()}
        self.z = {
            p: np.array([st.logit(float(v)) if v == v else np.nan for v in a])
            for p, a in self.prob.items()
        }
        self.other = np.array(other, dtype=np.float64)
        self.y = np.array(y, dtype=np.int64)
        self.g = np.array(g, dtype=np.int64)
        self.small = np.array(small, dtype=np.bool_)
        self.track = np.array(track_of)
        self.main = np.array(main, dtype=np.bool_)
        self.dataset = np.array(dataset)
        self.hard = {h: np.array(v, dtype=np.bool_) for h, v in hard.items()}
        self.any_hard = np.any(np.stack(list(self.hard.values())), axis=0)
        self.fold = fit.folds(self.g.tolist())

    def weights(self, m: float, rows: Bools) -> Floats:
        """Class-balanced weights per track, hard reals weighing ``m``; zero outside ``rows``."""
        w = np.zeros(len(self.y))
        for t in TRACKS:
            for label in (0, 1):
                sel = rows & (self.track == t) & (self.y == label)
                raw = np.where(self.any_hard[sel] & (label == 0), m, 1.0)
                if raw.size:
                    w[sel] = raw / raw.sum()
        return w


def _design(regime: str, passes: Sequence[str]) -> st.Design:
    if regime == "small":
        pixel = tuple(dict.fromkeys((*V2["large"], *passes)))
        return st.Design("v7_tmp", "0", pixel, small_first=tuple(passes), versions=VERSION)
    return st.Design("v7_tmp", "0", tuple(passes), versions=VERSION)


def _regime_scores(
    rows: Rows, regime: str, passes: Sequence[str], m: float, fit_rows: Bools, score_rows: Bools
) -> Floats:
    """P(AI) of the regime's rows: out of fold on ``fit_rows``, by the full fit on the others."""
    design = _design(regime, passes)
    in_regime = rows.small if regime == "small" else ~rows.small
    f = in_regime & fit_rows
    w = rows.weights(m, fit_rows)
    params, oof = fit.regime_out_of_fold(
        regime,
        {p: v[f] for p, v in rows.z.items() if p in design.pixel},
        {p: v[f] for p, v in rows.prob.items() if p in design.pixel},
        rows.y[f],
        w[f],
        rows.fold[f],
        design,
    )
    out = np.full(len(rows.y), np.nan)
    out[f] = oof
    rest = in_regime & score_rows & ~fit_rows
    if rest.any():
        out[rest] = fit._probabilities(
            regime, params, {p: v[rest] for p, v in rows.z.items() if p in design.pixel}, design
        )
    return out


def fused(rows: Rows, c: Candidate, held: Bools | None = None) -> Floats:
    """Every row's fused score; with ``held``, both regimes refitted without those rows."""
    fit_rows = np.ones(len(rows.y), dtype=np.bool_) if held is None else ~held
    score_rows = np.ones(len(rows.y), dtype=np.bool_)
    out = np.full(len(rows.y), np.nan)
    for regime in ("small", "large"):
        passes, m = (c.passes, c.m) if regime == c.regime else (V2[regime], 1.0)
        part = _regime_scores(rows, regime, passes, m, fit_rows, score_rows)
        sel = ~np.isnan(part)
        out[sel] = part[sel]
    out = np.fmax(out, rows.other)
    return np.where(np.isnan(out), 0.5, out)


def tpr(rows: Rows, score: Floats, track: str, idx: NDArray[np.int64], keep: Bools) -> float:
    m = idx[(rows.track[idx] == track) & keep[idx]]
    s, y, main = score[m], rows.y[m], rows.main[m]
    threshold = np.quantile(s[(y == 0) & main], 0.99, method="higher")
    return 100 * float((s[y == 1] > threshold).mean())


def fpr(
    rows: Rows, score: Floats, track: str, idx: NDArray[np.int64], hard: str, threshold_from: Floats
) -> float:
    """FPR of a hard set (scored by ``score``) at the 1% threshold of ``threshold_from``."""
    m = idx[rows.track[idx] == track]
    reals = m[(rows.y[m] == 0) & rows.main[m]]
    threshold = np.quantile(threshold_from[reals], 0.99, method="higher")
    h = m[rows.hard[hard][m]]
    return 100 * float((score[h] > threshold).mean())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--out", type=Path, default=Path("stacker-v7-calib.json"))
    args = parser.parse_args(argv)

    rows = Rows()
    _, inverse = np.unique(rows.g, return_inverse=True)
    order = np.argsort(inverse, kind="stable")
    by_group = np.split(order, np.cumsum(np.bincount(inverse))[:-1])
    rng = np.random.default_rng(0)
    n_groups = len(by_group)
    draws = [
        np.concatenate([by_group[j] for j in rng.integers(0, n_groups, n_groups)])
        for _ in range(RESAMPLES)
    ]
    every = np.arange(len(rows.y))
    all_rows = np.ones(len(rows.y), dtype=np.bool_)
    not_openfake_fake = ~((rows.dataset == "openfake-core-v2") & (rows.y == 1))
    print(f"{len(rows.y)} rows; hard reals per set:",
          {h: int(v.sum()) for h, v in rows.hard.items()}, flush=True)  # fmt: skip

    def interval(values: Sequence[float]) -> list[float]:
        return [round(float(x), 2) for x in np.percentile(values, [2.5, 97.5])]

    def measures(c: Candidate) -> dict[str, Any]:
        score = fused(rows, c)
        held = {h: fused(rows, c, rows.hard[h]) for h in HARD}
        return {"score": score, "held": held}

    results: dict[str, Any] = {"rules": "rules/stacker-v7-2026-12-20", "regimes": {}}
    for regime in ("small", "large"):
        base_c = Candidate(regime, V2[regime], 1.0)
        base = measures(base_c)
        ft = FPR_TRACK[regime]
        log: list[dict[str, Any]] = []
        for passes in SETS[regime]:
            for m in WEIGHTS:
                c = Candidate(regime, passes, m)
                if c == base_c:
                    continue
                cand = measures(c)
                entry: dict[str, Any] = {"name": c.name, "passes": list(passes), "m": m}
                ok = True
                for t in MEASURED[regime]:
                    before = tpr(rows, base["score"], t, every, all_rows)
                    after = tpr(rows, cand["score"], t, every, all_rows)
                    d = [
                        tpr(rows, cand["score"], t, r, all_rows)
                        - tpr(rows, base["score"], t, r, all_rows)
                        for r in draws
                    ]
                    ci = interval(d)
                    passed = after - before >= GAIN[regime] and ci[0] > 0
                    ok &= passed
                    entry[f"tpr {t}"] = [round(before, 2), round(after, 2), ci, passed]
                for h in HARD:
                    for kind, s_c, s_b, thr_c, thr_b in (
                        ("in-sample", cand["score"], base["score"], cand["score"], base["score"]),
                        ("held-out", cand["held"][h], base["held"][h],
                         cand["held"][h], base["held"][h]),
                    ):  # fmt: skip
                        before = fpr(rows, s_b, ft, every, h, thr_b)
                        after = fpr(rows, s_c, ft, every, h, thr_c)
                        d = [
                            fpr(rows, s_c, ft, r, h, thr_c) - fpr(rows, s_b, ft, r, h, thr_b)
                            for r in draws
                        ]
                        ci = interval(d)
                        passed = not ci[0] > 0
                        ok &= passed
                        entry[f"fpr {kind} {h}"] = [round(before, 2), round(after, 2), ci, passed]
                if ok and "smaug" in passes:
                    for t in MEASURED[regime]:
                        keep = not_openfake_fake
                        # Rule 3: OpenFake's fakes left out of fit and measure.
                        c_no = _without_openfake(rows, c, keep)
                        b_no = _without_openfake(rows, base_c, keep)
                        before = tpr(rows, b_no, t, every, keep)
                        after = tpr(rows, c_no, t, every, keep)
                        d = [
                            tpr(rows, c_no, t, r, keep) - tpr(rows, b_no, t, r, keep) for r in draws
                        ]
                        ci = interval(d)
                        passed = after - before >= GAIN[regime] and ci[0] > 0
                        ok &= passed
                        entry[f"tpr {t} without openfake"] = [
                            round(before, 2), round(after, 2), ci, passed
                        ]  # fmt: skip
                entry["admitted"] = bool(ok)
                print(json.dumps(entry), flush=True)
                log.append(entry)
        admitted = [e for e in log if e["admitted"]]
        chosen: dict[str, Any] | None = None
        if admitted:
            key = f"tpr {CHOICE_TRACK[regime]}"
            best = max(e[key][1] for e in admitted)
            near = [e for e in admitted if e[key][1] >= best - TIE]
            chosen = min(near, key=lambda e: (len(e["passes"]), e["m"]))
        results["regimes"][regime] = {
            "version 2": base_c.name,
            "candidates": log,
            "chosen": chosen["name"] if chosen else base_c.name,
        }
        print(f"{regime}: chosen {results['regimes'][regime]['chosen']}", flush=True)
    args.out.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
    print("wrote", args.out)
    return 0


def _without_openfake(rows: Rows, c: Candidate, keep: Bools) -> Floats:
    """The fused score with OpenFake's fakes left out of the fit (they are left out of measures)."""
    out = np.full(len(rows.y), np.nan)
    score_rows = np.ones(len(rows.y), dtype=np.bool_)
    for regime in ("small", "large"):
        passes, m = (c.passes, c.m) if regime == c.regime else (V2[regime], 1.0)
        part = _regime_scores(rows, regime, passes, m, keep, score_rows)
        sel = ~np.isnan(part)
        out[sel] = part[sel]
    out = np.fmax(out, rows.other)
    return np.where(np.isnan(out), 0.5, out)


if __name__ == "__main__":
    raise SystemExit(main())
