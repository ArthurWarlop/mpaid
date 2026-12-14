"""The merge gate (docs/PLAN.md section 5): may a detection change merge?

The baseline (``main``) and the candidate (the pull request) are scored on the same images of
``val``, robust track, and compared through **paired** bootstrap resamples: both are measured on
the same resampled groups, so the interval of a change only carries the noise of the images on
which the two disagree. Each detector gets its own operating threshold, at 1% FPR on the main
pool's real images, as in its report (``mpaid.eval.runner``). The rules, as implemented:

1. **Primary metric.** The 95% interval of the change in macro TPR at 1% FPR is entirely above 0.
2. **No slice loses much.** A fake slice with at least :data:`~mpaid.eval.runner.GATE_MIN`
   images fails when it loses more than :data:`MAX_SLICE_LOSS` of TPR *and* the loss is real:
   the interval of its change lies entirely below 0. (On 500 images a 2-point change is within
   the noise of a single measurement, so the point estimate alone would fail at random.)
3. **Real-image false positives.** A real slice with at least ``GATE_MIN`` images (a real
   source, a hard-negative category, a reference set's real images) fails when its FPR rises
   significantly (interval of the change entirely above 0) *and* ends above the budget: a slice
   may not cross the 1% budget, and a slice already above it (hard negatives often are) may not
   get worse.
4. **Calibration.** ECE on the main pool rises by at most :data:`MAX_ECE_INCREASE`.
5. **Runtime.** The candidate's runtime is at most :data:`MAX_RUNTIME_RATIO` times the
   baseline's, unless the pull request justifies it. Checked only when both runtimes are given.

The secondary metric (the same on the clean track) is reported, not gated.

A **fusion** is gated by :func:`compare_fusion` (decided on 2026-12-12, before any fusion was
refitted; ``docs/PLAN.md`` decision log). It has two regimes, small and large inputs, and a version
may improve only one of them: small inputs fill the 256 px tracks, large ones the original files.
So, against the system on ``main`` (the fusion's previous version, or the best pass):

- **Gain** (since benchmark 1.4.0, decided on 2026-12-14): macro TPR at 1% FPR improves
  significantly, the interval of its change lying entirely above 0, on at least one of
  :data:`GAIN_TRACKS`, the robust track or the original files. Until then the original files were
  the only ones that counted;
- every track: rule 1 becomes **non-inferiority**, the interval of the change lies above
  ``-NON_INFERIORITY_MARGIN``;
- robust and clean tracks: rules 2-4 hold as above;
- metadata track (the original files): rules 2 and 3 hold since benchmark 1.3.0 (decided on
  2026-12-13), so that a gain on average cannot hide a generator that is lost or a kind of real
  image that is called AI;
- rule 5 on the robust track.

Datasets a detector on either side was trained on are left out of every comparison
(``exclude_datasets``; the contamination ledger, ``docs/PLAN.md`` section 4.3).
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid import benchmark
from mpaid.eval import bootstrap as bs
from mpaid.eval import metrics as mt
from mpaid.eval import runner
from mpaid.eval.slices import Table

MAX_SLICE_LOSS: Final = 0.02
MAX_ECE_INCREASE: Final = 0.01
MAX_RUNTIME_RATIO: Final = 1.25
NON_INFERIORITY_MARGIN: Final = 0.005
"""A fusion may lose at most this much macro TPR (lower bound of the paired interval) on any
track: half a point."""
FUSION_TRACKS: Final = ("robust", "clean", "metadata")
GAIN_TRACKS: Final = ("robust", "metadata")
"""A fusion must gain significantly on at least one of these: the primary metric's track, or the
original files. A gain on the clean track alone is not enough."""
METADATA_RULES: Final = (1, 2, 3)
"""The rules that gate a fusion on the original files."""


def compare(
    table: Table,
    baseline: Mapping[str, float],
    candidate: Mapping[str, float],
    *,
    runtime: tuple[float, float] | None = None,
    runtime_justified: bool = False,
    resamples: int = bs.RESAMPLES,
    exclude_datasets: Iterable[str] = (),
    margin: float = 0.0,
) -> dict[str, Any]:
    """The gate's verdict and every number behind it, as a JSON-serializable dict.

    ``runtime`` is (baseline, candidate), in any one unit, for the ``standard`` profile.
    ``margin`` > 0 makes rule 1 a non-inferiority check: the change's interval lies above
    ``-margin``. Images of ``exclude_datasets`` count for neither side.
    """
    s_base = runner.aligned(table, baseline)
    s_cand = runner.aligned(table, candidate)
    base_sc = mt.Scored(s_base, table.labels)
    cand_sc = mt.Scored(s_cand, table.labels)
    rs = bs.GroupResampler(table.groups, table.labels)
    excluded = sorted(set(exclude_datasets))
    keep = (~np.isin(table.datasets, excluded)).astype(np.float64)
    main = table.main.astype(np.float64) * keep
    masks = runner.slice_masks(table)
    sizes = masks @ keep
    families = runner.macro_families(table, sizes)
    k = len(table.slices)

    def measure(
        sc: mt.Scored, s: NDArray[np.float64], w: NDArray[np.float64]
    ) -> tuple[float, float, NDArray[np.float64]]:
        wm = w * main
        wk = w * keep
        t = sc.threshold_at_fpr(runner.FPR_BUDGET, wm)
        with np.errstate(invalid="ignore", divide="ignore"):
            rates = (masks @ (wk * (s > t))) / (masks @ wk)
        return runner.nanmean(rates[families]), sc.ece(wm), rates

    def statistic(w: NDArray[np.float64]) -> NDArray[np.float64]:
        m_b, e_b, r_b = measure(base_sc, s_base, w)
        m_c, e_c, r_c = measure(cand_sc, s_cand, w)
        return np.array(
            [m_b, m_c, m_c - m_b, e_b, e_c, e_c - e_b, *r_b, *r_c, *(r_c - r_b)],
            dtype=np.float64,
        )

    est = bs.interval(statistic, rs, resamples)
    macro_b, macro_c, macro_d, ece_b, ece_c, ece_d = est[:6]
    rates_b, rates_c, rates_d = est[6 : 6 + k], est[6 + k : 6 + 2 * k], est[6 + 2 * k :]

    rules: list[dict[str, Any]] = []
    check = (
        f"macro TPR at 1% FPR loses at most {100 * margin:.1f} points"
        f" (paired 95% CI above -{100 * margin:.1f})"
        if margin > 0
        else "macro TPR at 1% FPR improves (paired 95% CI above 0)"
    )
    rules.append(
        {
            "rule": 1,
            "check": check,
            "baseline": macro_b.value,
            "candidate": macro_c.value,
            "change": macro_d.to_dict(),
            "passed": macro_d.low > -margin,
        }
    )
    slices: list[dict[str, Any]] = []
    for i, sl in enumerate(table.slices):
        if sizes[i] < runner.GATE_MIN:
            continue
        d = rates_d[i]
        if sl.label == "fake":
            failed = d.value < -MAX_SLICE_LOSS and d.high < 0
            rule = 2
        else:
            failed = d.low > 0 and rates_c[i].value > runner.FPR_BUDGET
            rule = 3
        slices.append(
            {
                "rule": rule,
                "kind": sl.kind,
                "name": sl.name,
                "label": sl.label,
                "metric": "tpr" if sl.label == "fake" else "fpr",
                "n": int(sizes[i]),
                "baseline": rates_b[i].value,
                "candidate": rates_c[i].value,
                "change": d.to_dict(),
                "passed": not failed,
            }
        )
    for rule, label in (
        (2, "no fake slice of 500+ loses over 2 points of TPR (significantly)"),
        (3, "no real slice of 500+ rises significantly above the 1% FPR budget"),
    ):
        mine = [x for x in slices if x["rule"] == rule]
        rules.append(
            {
                "rule": rule,
                "check": label,
                "slices": len(mine),
                "failed": [x["name"] for x in mine if not x["passed"]],
                "passed": all(x["passed"] for x in mine),
            }
        )
    rules.append(
        {
            "rule": 4,
            "check": f"ECE rises by at most {MAX_ECE_INCREASE}",
            "baseline": ece_b.value,
            "candidate": ece_c.value,
            "change": ece_d.to_dict(),
            "passed": ece_d.value <= MAX_ECE_INCREASE,
        }
    )
    if runtime is None:
        rules.append(
            {"rule": 5, "check": "runtime", "passed": True, "note": "not measured: not checked"}
        )
    else:
        ratio = runtime[1] / runtime[0] if runtime[0] > 0 else float("inf")
        rules.append(
            {
                "rule": 5,
                "check": f"standard-profile runtime at most {MAX_RUNTIME_RATIO}x the baseline's",
                "baseline": runtime[0],
                "candidate": runtime[1],
                "ratio": ratio,
                "justified": runtime_justified,
                "passed": ratio <= MAX_RUNTIME_RATIO or runtime_justified,
            }
        )
    return {
        "benchmark_version": benchmark.VERSION,
        "split": table.split,
        "track": table.track,
        "resamples": resamples,
        "seed": bs.SEED,
        "n": int(keep.sum()),
        "excluded_datasets": excluded,
        "passed": all(r["passed"] for r in rules),
        "rules": rules,
        "slices": slices,
    }


def compare_fusion(
    tables: Mapping[str, Table],
    baseline: Mapping[str, Mapping[str, float]],
    candidate: Mapping[str, Mapping[str, float]],
    *,
    runtime: tuple[float, float] | None = None,
    runtime_justified: bool = False,
    resamples: int = bs.RESAMPLES,
    exclude_datasets: Iterable[str] = (),
) -> dict[str, Any]:
    """The gate of a fusion: per track of :data:`FUSION_TRACKS`, scores by image id."""
    out: dict[str, Any] = {}
    for track in FUSION_TRACKS:
        if tables[track].track != track:
            raise ValueError(f"the {track} table is of the {tables[track].track} track")
        result = compare(
            tables[track],
            baseline[track],
            candidate[track],
            runtime=runtime if track == "robust" else None,
            runtime_justified=runtime_justified,
            resamples=resamples,
            exclude_datasets=exclude_datasets,
            margin=NON_INFERIORITY_MARGIN,
        )
        if track == "metadata":
            gated = [r for r in result["rules"] if r["rule"] in METADATA_RULES]
            result = {
                **result,
                "rules": gated,
                "passed": all(r["passed"] for r in gated),
                "not_gated": [r for r in result["rules"] if r["rule"] not in METADATA_RULES],
            }
        out[track] = result
    robust = out["robust"]
    gained = [t for t in GAIN_TRACKS if _change(out[t])["low"] > 0]
    return {
        "kind": "fusion",
        "benchmark_version": robust["benchmark_version"],
        "split": robust["split"],
        "resamples": resamples,
        "seed": bs.SEED,
        "excluded_datasets": robust["excluded_datasets"],
        "passed": bool(gained) and all(out[t]["passed"] for t in FUSION_TRACKS),
        "gain": {
            "check": "macro TPR at 1% FPR improves on the robust track or the original files"
            " (paired 95% CI above 0)",
            "changes": {t: _change(out[t]) for t in GAIN_TRACKS},
            "gained": gained,
            "passed": bool(gained),
        },
        "tracks": out,
    }


def _change(result: Mapping[str, Any]) -> dict[str, Any]:
    """The change in macro TPR at 1% FPR of one comparison, with its interval."""
    return next(r["change"] for r in result["rules"] if r["rule"] == 1)


def _pts(x: float) -> str:
    return f"{100 * x:+.1f}" if x == x else "-"


def to_markdown(
    result: Mapping[str, Any],
    secondary: Mapping[str, Any] | None = None,
    *,
    title: str = "## Merge gate",
) -> str:
    """The gate table, as posted on a pull request."""
    verdict = "**PASSED**" if result["passed"] else "**FAILED**"
    excluded = result.get("excluded_datasets") or []
    left_out = f" Left out (contamination): {', '.join(excluded)}." if excluded else ""
    lines = [
        f"{title}: {verdict}",
        "",
        f"Benchmark {result['benchmark_version']}, {result['split']}, {result['track']} track,"
        f" {result['n']:,} images; paired 95% intervals from {result['resamples']:,} group"
        f" resamples.{left_out}",
        "",
        "| Rule | Check | Baseline | Candidate | Change [95% CI] | Result |",
        "|---:|---|---:|---:|---|:---:|",
    ]
    for r in result["rules"]:
        ok = "pass" if r["passed"] else "**fail**"
        if r["rule"] == 1:
            c = r["change"]
            lines.append(
                f"| 1 | {r['check']} | {100 * r['baseline']:.1f}% | {100 * r['candidate']:.1f}% |"
                f" {_pts(c['value'])} [{_pts(c['low'])}, {_pts(c['high'])}] pts | {ok} |"
            )
        elif r["rule"] in (2, 3):
            failed = ", ".join(r["failed"]) or "none"
            lines.append(
                f"| {r['rule']} | {r['check']} | | | {r['slices']} slices; failed: {failed} | {ok} |"
            )
        elif r["rule"] == 4:
            c = r["change"]
            lines.append(
                f"| 4 | {r['check']} | {r['baseline']:.3f} | {r['candidate']:.3f} |"
                f" {c['value']:+.3f} [{c['low']:+.3f}, {c['high']:+.3f}] | {ok} |"
            )
        elif "ratio" in r:
            just = " (justified)" if r["justified"] else ""
            lines.append(
                f"| 5 | {r['check']} | {r['baseline']:g} | {r['candidate']:g} |"
                f" x{r['ratio']:.2f}{just} | {ok} |"
            )
        else:
            lines.append(f"| 5 | runtime | | | {r['note']} | {ok} |")
    if secondary is not None:
        c = secondary["rules"][0]["change"]
        lines += [
            "",
            f"Secondary (not gated), {secondary['track']} track: macro TPR at 1% FPR"
            f" {100 * secondary['rules'][0]['baseline']:.1f}% ->"
            f" {100 * secondary['rules'][0]['candidate']:.1f}%,"
            f" change {_pts(c['value'])} [{_pts(c['low'])}, {_pts(c['high'])}] pts.",
        ]
    if not result["slices"]:
        return "\n".join(lines) + "\n"
    lines += [
        "",
        "| Slice | Rate | n | Baseline, % | Candidate, % | Change [95% CI], pts | Result |",
        "|---|---|---:|---:|---:|---|:---:|",
    ]
    for x in result["slices"]:
        c = x["change"]
        ok = "pass" if x["passed"] else "**fail**"
        lines.append(
            f"| {x['name']} | {x['metric'].upper()} | {x['n']:,} | {100 * x['baseline']:.1f} |"
            f" {100 * x['candidate']:.1f} | {_pts(c['value'])} [{_pts(c['low'])},"
            f" {_pts(c['high'])}] | {ok} |"
        )
    return "\n".join(lines) + "\n"


def fusion_markdown(result: Mapping[str, Any]) -> str:
    """The gate table of a fusion: one section per track."""
    verdict = "**PASSED**" if result["passed"] else "**FAILED**"
    names = {
        "robust": "Robust track (non-inferiority)",
        "clean": "Clean track (non-inferiority)",
        "metadata": "Original files (non-inferiority; rules 1-3)",
    }
    gain = result["gain"]
    changes = "; ".join(
        f"{label} {_pts(c['value'])} [{_pts(c['low'])}, {_pts(c['high'])}] pts"
        for label, c in (
            ("robust track", gain["changes"]["robust"]),
            ("original files", gain["changes"]["metadata"]),
        )
    )
    parts = [
        f"## Merge gate, fusion rule: {verdict}",
        "",
        "A fusion must improve macro TPR at 1% FPR on the robust track or on the original files"
        f" (paired 95% CI above 0), and may lose at most {100 * NON_INFERIORITY_MARGIN:.1f} points"
        " on any track. Rules 2-4 hold on the robust and clean tracks, rules 2 and 3 on the"
        " original files (`docs/PLAN.md` section 5).",
        "",
        f"Gain: {'pass' if gain['passed'] else '**fail**'} ({changes}).",
    ]
    for track in FUSION_TRACKS:
        parts += ["", to_markdown(result["tracks"][track], title=f"### {names[track]}").strip()]
    return "\n".join(parts) + "\n"
