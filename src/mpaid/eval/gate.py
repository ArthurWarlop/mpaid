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
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

from collections.abc import Mapping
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


def compare(
    table: Table,
    baseline: Mapping[str, float],
    candidate: Mapping[str, float],
    *,
    runtime: tuple[float, float] | None = None,
    runtime_justified: bool = False,
    resamples: int = bs.RESAMPLES,
) -> dict[str, Any]:
    """The gate's verdict and every number behind it, as a JSON-serializable dict.

    ``runtime`` is (baseline, candidate), in any one unit, for the ``standard`` profile.
    """
    s_base = runner.aligned(table, baseline)
    s_cand = runner.aligned(table, candidate)
    base_sc = mt.Scored(s_base, table.labels)
    cand_sc = mt.Scored(s_cand, table.labels)
    rs = bs.GroupResampler(table.groups, table.labels)
    main = table.main.astype(np.float64)
    masks = runner.slice_masks(table)
    sizes = masks.sum(axis=1)
    families = runner.macro_families(table, sizes)
    k = len(table.slices)

    def measure(
        sc: mt.Scored, s: NDArray[np.float64], w: NDArray[np.float64]
    ) -> tuple[float, float, NDArray[np.float64]]:
        wm = w * main
        t = sc.threshold_at_fpr(runner.FPR_BUDGET, wm)
        with np.errstate(invalid="ignore", divide="ignore"):
            rates = (masks @ (w * (s > t))) / (masks @ w)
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
    rules.append(
        {
            "rule": 1,
            "check": "macro TPR at 1% FPR improves (paired 95% CI above 0)",
            "baseline": macro_b.value,
            "candidate": macro_c.value,
            "change": macro_d.to_dict(),
            "passed": macro_d.low > 0,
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
        "n": table.n,
        "passed": all(r["passed"] for r in rules),
        "rules": rules,
        "slices": slices,
    }


def _pts(x: float) -> str:
    return f"{100 * x:+.1f}" if x == x else "-"


def to_markdown(result: Mapping[str, Any], secondary: Mapping[str, Any] | None = None) -> str:
    """The gate table, as posted on a pull request."""
    verdict = "**PASSED**" if result["passed"] else "**FAILED**"
    lines = [
        f"## Merge gate: {verdict}",
        "",
        f"Benchmark {result['benchmark_version']}, {result['split']}, {result['track']} track,"
        f" {result['n']:,} images; paired 95% intervals from {result['resamples']:,} group"
        " resamples.",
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
