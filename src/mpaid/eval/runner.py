"""Evaluate one detector's scores on one split and track (docs/PLAN.md section 5).

Every number comes with the benchmark version, split, track, sample count and a 95% bootstrap
interval over groups (``CLAUDE.md`` rule 4). One operating threshold is used throughout: the one
that gives :data:`FPR_BUDGET` false positives on the real images of the main pool. At it:

- **Primary metric:** the macro-average over generator families of TPR at 1% FPR; only families
  with at least :data:`MIN_FAMILY` images in the track enter the average (smaller ones are still
  reported as slices). Also reported for the seen and unseen families separately, and at 0.1% FPR.
- **Main pool:** ROC-AUC, balanced accuracy at the threshold, ECE and Brier score.
- **Reference sets** (NTIRE, RRDataset): their own ROC-AUC, real against fake within the set.
- **Slices:** TPR of every fake slice and FPR of every real slice (families, seen/unseen,
  datasets, real sources, hard-negative categories, reference sets, degradations of the robust
  track). Slices with at least :data:`GATE_MIN` images are the ones the merge gate checks.

Every image of the table needs a score: a missing one is an error, never a silent drop, since
dropping the hard cases would flatter a detector. ``exclude_datasets`` removes whole datasets,
for the contamination ledger (a detector trained on a dataset is not scored on it).
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

import dataclasses
import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid import benchmark
from mpaid.eval import bootstrap as bs
from mpaid.eval import metrics as mt
from mpaid.eval.slices import Table

FPR_BUDGET: Final = 0.01
STRICT_FPR: Final = 0.001
MIN_FAMILY: Final = 100
GATE_MIN: Final = 500

SUMMARY: Final = (
    "macro_tpr_at_1pct_fpr",
    "macro_tpr_seen",
    "macro_tpr_unseen",
    "macro_tpr_at_0.1pct_fpr",
    "roc_auc",
    "balanced_accuracy",
    "ece",
    "brier",
    "threshold",
)


def aligned(table: Table, scores: Mapping[str, float]) -> NDArray[np.float64]:
    """The scores in the table's order; every image must have one."""
    missing = [i for i in table.image_id if i not in scores]
    if missing:
        raise ValueError(
            f"{len(missing):,} of {table.n:,} images have no score (first: {missing[0]})"
        )
    return np.array([scores[i] for i in table.image_id], dtype=np.float64)


def slice_masks(table: Table) -> NDArray[np.float64]:
    """One row per slice of ``table``: 1.0 for its images, 0.0 elsewhere."""
    return np.array([sl.mask for sl in table.slices], dtype=np.float64).reshape(
        len(table.slices), table.n
    )


def macro_families(table: Table, sizes: NDArray[np.float64]) -> list[int]:
    """Indices of the family slices that enter the macro-average (``sizes``: images per slice)."""
    return [
        i for i, sl in enumerate(table.slices) if sl.kind == "family" and sizes[i] >= MIN_FAMILY
    ]


def nanmean(values: NDArray[np.float64]) -> float:
    return float(np.nanmean(values)) if len(values) and not np.all(np.isnan(values)) else np.nan


def evaluate(
    table: Table,
    scores: Mapping[str, float],
    *,
    detector: str,
    exclude_datasets: Iterable[str] = (),
    resamples: int = bs.RESAMPLES,
) -> dict[str, Any]:
    """Every number of one report, as a JSON-serializable dict."""
    s = aligned(table, scores)
    excluded = sorted(set(exclude_datasets))
    base = (~np.isin(table.datasets, excluded)).astype(np.float64)
    sc = mt.Scored(s, table.labels)
    rs = bs.GroupResampler(table.groups, table.labels)
    main = table.main.astype(np.float64)
    fake = table.labels == mt.FAKE

    masks = slice_masks(table)
    families = macro_families(table, masks @ base)
    seen = [i for i in families if table.slices[i].role == "seen"]
    unseen = [i for i in families if table.slices[i].role == "unseen"]
    references = sorted({str(d) for d in table.datasets[~table.main]} - set(excluded))
    references = [
        d
        for d in references
        if any(sl.kind == "reference" and sl.name.startswith(d + " ") for sl in table.slices)
    ]
    ref_masks = [(table.datasets == d).astype(np.float64) for d in references]

    def statistic(w: NDArray[np.float64]) -> NDArray[np.float64]:
        wm = w * main
        t1 = sc.threshold_at_fpr(FPR_BUDGET, wm)
        t01 = sc.threshold_at_fpr(STRICT_FPR, wm)
        total = masks @ w
        with np.errstate(invalid="ignore", divide="ignore"):
            rate1 = (masks @ (w * (s > t1))) / total
            rate01 = (masks @ (w * (s > t01))) / total
        summary = [
            nanmean(rate1[families]),
            nanmean(rate1[seen]),
            nanmean(rate1[unseen]),
            nanmean(rate01[families]),
            sc.roc_auc(wm),
            sc.balanced_accuracy(t1, wm),
            sc.ece(wm),
            sc.brier(wm),
            t1,
        ]
        refs = [sc.roc_auc(w * m) for m in ref_masks]
        return np.array([*summary, *refs, *rate1.tolist()], dtype=np.float64)

    estimates = bs.interval(statistic, rs, resamples, base=base)

    def counted(est: bs.Estimate, mask: NDArray[np.bool_]) -> bs.Estimate:
        used = mask & (base > 0)
        return dataclasses.replace(
            est, n=int(used.sum()), groups=len(np.unique(table.groups[used]))
        )

    main_b = table.main.astype(bool)
    reals = main_b & ~fake

    def union(indices: list[int]) -> NDArray[np.bool_]:
        m = np.zeros(table.n, dtype=bool)
        for i in indices:
            m |= table.slices[i].mask
        return m | reals

    every = union(families)
    summary_masks = [every, union(seen), union(unseen), every] + [main_b] * 4 + [reals]
    out: dict[str, Any] = {
        "benchmark_version": benchmark.VERSION,
        "split": table.split,
        "track": table.track,
        "detector": detector,
        "excluded_datasets": excluded,
        "fpr_budget": FPR_BUDGET,
        "min_family": MIN_FAMILY,
        "resamples": resamples,
        "seed": bs.SEED,
        "macro_families": [table.slices[i].name for i in families],
        "summary": {
            name: counted(est, m).to_dict()
            for name, est, m in zip(SUMMARY, estimates[: len(SUMMARY)], summary_masks, strict=True)
        },
        "reference_auc": {
            d: counted(est, table.datasets == d).to_dict()
            for d, est in zip(
                references, estimates[len(SUMMARY) : len(SUMMARY) + len(references)], strict=True
            )
        },
        "slices": [],
    }
    for sl, est in zip(table.slices, estimates[len(SUMMARY) + len(references) :], strict=True):
        e = counted(est, sl.mask)
        if e.n == 0:
            continue
        out["slices"].append(
            {
                "kind": sl.kind,
                "name": sl.name,
                "label": sl.label,
                "role": sl.role,
                "metric": "tpr" if sl.label == "fake" else "fpr",
                "gate": e.n >= GATE_MIN,
                **e.to_dict(),
            }
        )
    return out


def _pct(e: Mapping[str, Any]) -> str:
    if e["value"] != e["value"]:
        return "-"
    return f"{100 * e['value']:.1f} [{100 * e['low']:.1f}, {100 * e['high']:.1f}]"


def _num(e: Mapping[str, Any]) -> str:
    if e["value"] != e["value"]:
        return "-"
    return f"{e['value']:.3f} [{e['low']:.3f}, {e['high']:.3f}]"


def to_markdown(result: Mapping[str, Any]) -> str:
    """A readable report of :func:`evaluate`'s result."""
    s = result["summary"]
    lines = [
        f"## {result['detector']}: {result['split']}, {result['track']} track",
        "",
        f"Benchmark {result['benchmark_version']}; 95% intervals from {result['resamples']:,}"
        " group resamples; threshold at"
        f" {100 * result['fpr_budget']:g}% FPR on the main pool's real images."
        + (
            f" Excluded (contamination): {', '.join(result['excluded_datasets'])}."
            if result["excluded_datasets"]
            else ""
        ),
        "",
        "| Metric | Value [95% CI] | n | Groups |",
        "|---|---|---:|---:|",
    ]
    labels = {
        "macro_tpr_at_1pct_fpr": "**Macro TPR at 1% FPR** (primary), %",
        "macro_tpr_seen": "Macro TPR at 1% FPR, seen families, %",
        "macro_tpr_unseen": "Macro TPR at 1% FPR, unseen families, %",
        "macro_tpr_at_0.1pct_fpr": "Macro TPR at 0.1% FPR, %",
        "roc_auc": "ROC-AUC (main pool)",
        "balanced_accuracy": "Balanced accuracy at the threshold",
        "ece": "ECE",
        "brier": "Brier score",
        "threshold": "Threshold",
    }
    for key, label in labels.items():
        e = s[key]
        cell = _pct(e) if key.startswith("macro") else _num(e)
        lines.append(f"| {label} | {cell} | {e['n']:,} | {e['groups']:,} |")
    for d, e in result["reference_auc"].items():
        lines.append(f"| ROC-AUC, {d} | {_num(e)} | {e['n']:,} | {e['groups']:,} |")
    lines += [
        "",
        f"Families in the macro-average (at least {result['min_family']} images): "
        + ", ".join(result["macro_families"])
        + ".",
        "",
        "| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |",
        "|---|---|---|---|---:|---:|:---:|",
    ]
    for sl in result["slices"]:
        name = sl["name"] + (f" ({sl['role']})" if sl["role"] else "")
        lines.append(
            f"| {name} | {sl['kind']} | {sl['metric'].upper()} | {_pct(sl)} | {sl['n']:,} |"
            f" {sl['groups']:,} | {'yes' if sl['gate'] else ''} |"
        )
    return "\n".join(lines) + "\n"


def write_report(result: Mapping[str, Any], out: Path) -> Path:
    """Write ``<out>/<detector>/<split>-<track>.json`` and ``.md``; returns the JSON path."""
    folder = out / str(result["detector"])
    folder.mkdir(parents=True, exist_ok=True)
    stem = f"{result['split']}-{result['track']}"
    path = folder / f"{stem}.json"
    path.write_text(json.dumps(result, indent=1) + "\n")
    (folder / f"{stem}.md").write_text(to_markdown(result))
    return path
