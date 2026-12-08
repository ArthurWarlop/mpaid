"""Write the split statistics: what each split holds per track, and how precise its numbers can be.

Usage (from the repository root):

    uv run python scripts/split_stats.py write    # rewrite docs/datasets/split-stats.md
    uv run python scripts/split_stats.py check    # exit 1 if the page is out of date

It reads the dataset manifests, ``manifests/splits.parquet`` and ``manifests/tracks.parquet``;
nothing here reads images. ``train``, ``calib`` and ``val`` are described in full.
``test_sealed`` is only counted in ``docs/datasets/splits.md``: none of its image properties are
read here (``CLAUDE.md`` rule 1).
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import sys
import textwrap
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import Any

from mpaid import benchmark
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
DOC = REPO / "docs" / "datasets" / "split-stats.md"
LOCATION = ("dataset", "container", "member", "row")
SPLITS = ("train", "calib", "val")
ROLES = ("seen", "unseen", "reference", "hard-negative")
GATE_MIN = 500  # docs/PLAN.md section 5: gate rules 2 and 3 apply to slices this large
Z = 1.96
FPR = 0.01


def _n(value: int) -> str:
    return f"{value:,}"


def _key(r: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(r[k] for k in LOCATION)


def load() -> list[dict[str, Any]]:
    """One row per image of train, calib and val, with its manifest, split and track facts."""
    _pa, pq = mf.arrow()
    splits = {
        _key(r): r
        for r in pq.read_table(
            MANIFESTS / "splits.parquet", columns=[*LOCATION, "split", "role", "family", "group"]
        ).to_pylist()
        if r["split"] in SPLITS
    }
    tracks = {
        _key(r): r
        for r in pq.read_table(
            MANIFESTS / "tracks.parquet", columns=[*LOCATION, "status", "robust_plan"]
        ).to_pylist()
    }
    columns = [*LOCATION, "label", "generator", "source", "hard_negative", "format", "width"]
    columns += ["height"]
    rows: list[dict[str, Any]] = []
    for path in sorted(MANIFESTS.glob("*.parquet")):
        if path.stem in mf.NOT_DATASETS:
            continue
        for r in pq.read_table(path, columns=columns).to_pylist():
            s = splits.get(_key(r))
            if s is None:
                continue
            t = tracks[_key(r)]
            r.update(
                split=s["split"],
                role=s["role"],
                family=s["family"],
                group=s["group"],
                pixels=t["status"] == "ok",
                plan=json.loads(t["robust_plan"]) if t["status"] == "ok" else [],
            )
            rows.append(r)
    return rows


def effective_n(groups: Iterable[int]) -> float:
    """Kish's effective sample size of a slice whose images share groups.

    The bootstrap resamples whole groups (duplicate clusters and prompt siblings), so when the
    images of a group score alike a slice counts for fewer independent images than it holds.
    ``n**2 / sum(size**2)`` is that count when they score identically: the worst case.
    """
    sizes = collections.Counter(groups)
    total = sum(sizes.values())
    return total * total / sum(v * v for v in sizes.values()) if total else 0.0


def half_width(p: float, n: float) -> float:
    """Normal-approximation 95% half-width of a proportion ``p`` measured on ``n`` images, points."""
    return 100 * Z * math.sqrt(p * (1 - p) / n) if n else math.inf


def _range(p: float, n: int, n_eff: float) -> str:
    if not n:
        return "-"
    lo, hi = half_width(p, n), half_width(p, n_eff)
    if f"{lo:.1f}" == f"{hi:.1f}":
        return f"{lo:.1f}"
    return f"{lo:.1f}-{hi:.1f}"


def _quantiles(values: list[int]) -> str:
    if not values:
        return "-"
    values = sorted(values)
    q = [values[min(len(values) - 1, int(len(values) * p))] for p in (0.1, 0.5, 0.9)]
    return f"{q[0]:,} / {q[1]:,} / {q[2]:,}"


def _slice_table(
    rows: list[dict[str, Any]], key: Callable[[dict[str, Any]], str | None], label: str
) -> list[str]:
    """Slices of ``val`` on both kinds of track; ``label`` is real (FPR) or fake (TPR)."""
    every: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for r in rows:
        k = key(r)
        if k is not None and r["split"] == "val" and r["label"] == label:
            every[k].append(r)
    metric = "FPR at 1%" if label == "real" else "TPR at 50%"
    p = FPR if label == "real" else 0.5
    out = [
        f"| Slice | With metadata | Pixels-only | Groups | Effective n | ± {metric}, points |"
        " >= 500 |",
        "|---|---:|---:|---:|---:|---:|:---:|",
    ]
    for k in sorted(every, key=lambda k: (-sum(r["pixels"] for r in every[k]), k)):
        pix = [r for r in every[k] if r["pixels"]]
        n_eff = effective_n(r["group"] for r in pix)
        groups = len({r["group"] for r in pix})
        gate = "yes" if len(pix) >= GATE_MIN else "no"
        out.append(
            f"| {k} | {_n(len(every[k]))} | {_n(len(pix))} | {_n(groups)} | {n_eff:,.0f} |"
            f" {_range(p, len(pix), n_eff)} | {gate} |"
        )
    return out


def _robust_ops(plan: list[dict[str, Any]]) -> list[str]:
    ops = sorted({p["op"] for p in plan} - {"jpeg"})
    jpegs = [p for p in plan if p["op"] == "jpeg"]
    last = int(jpegs[-1]["quality"])
    band = "50-64" if last < 65 else "65-79" if last < 80 else "80-95"
    return [*ops, f"{len(jpegs)} JPEG", f"last JPEG q{band}"]


def render(rows: list[dict[str, Any]]) -> str:
    out = [
        "# Split statistics",
        "",
        "_Generated by `uv run python scripts/split_stats.py write`; do not edit by hand. Sources:"
        " the dataset manifests, `manifests/splits.parquet` and `manifests/tracks.parquet`;"
        " `make test` fails when this page is out of date._",
        "",
        f"Benchmark **{benchmark.VERSION}**. What `train`, `calib` and `val` hold on each track,"
        " and how precisely `val` can measure each slice the merge gate looks at (`docs/PLAN.md`"
        " §5). The split rules and the counts of every split, `test_sealed` included, are in"
        " [`splits.md`](splits.md); `test_sealed` is only counted there, and none of its image"
        " properties is read here (`CLAUDE.md` rule 1). **Pixels-only** counts are the same for the"
        " clean and robust tracks: both are built from the same images"
        " ([`tracks.md`](tracks.md)). **With metadata** is the original files.",
        "",
        "## Images per split and track",
        "",
        "| Split | Role | With metadata: real | fake | Pixels-only: real | fake | Groups |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    tally: collections.Counter[tuple[str, str, str, bool]] = collections.Counter()
    groups: dict[tuple[str, str], set[int]] = collections.defaultdict(set)
    for r in rows:
        tally[(r["split"], r["role"], r["label"], False)] += 1
        if r["pixels"]:
            tally[(r["split"], r["role"], r["label"], True)] += 1
            groups[(r["split"], r["role"])].add(r["group"])
    for split in SPLITS:
        for role in ROLES:
            cells = [tally[(split, role, lab, pix)] for pix in (False, True) for lab in mf.LABELS]
            if any(cells):
                out.append(
                    f"| {split} | {role} | "
                    + " | ".join(_n(c) for c in cells)
                    + f" | {_n(len(groups[(split, role)]))} |"
                )
        cells = [
            sum(tally[(split, role, lab, pix)] for role in ROLES)
            for pix in (False, True)
            for lab in mf.LABELS
        ]
        n_groups = sum(len(groups[(split, role)]) for role in ROLES)
        out.append(
            f"| **{split}** | all | "
            + " | ".join(f"**{_n(c)}**" for c in cells)
            + f" | **{_n(n_groups)}** |"
        )
    out += [
        "",
        "A **group** is a duplicate cluster or a set of images sharing a prompt; a group is never"
        " split across splits, and confidence intervals resample whole groups. Pixels-only leaves"
        " out images with a short side below 288 px ([`tracks.md`](tracks.md)), mostly small real"
        " photos, so its real-to-fake balance differs a little from the original files'.",
        "",
        "## How precise `val` can be",
        "",
        "Every number carries a 95% bootstrap confidence interval (`CLAUDE.md` rule 4). Before any"
        " detector has run, the width of that interval can be bounded from the slice sizes alone."
        " The tables below give the normal-approximation half-width, in percentage points:",
        "",
        "- of a **TPR** on each fake slice, at 50% (where it is widest; a TPR of 90% or 10% gives"
        " 60% of it);",
        "- of an **FPR** on each real slice, at the 1% budget of gate rule 3.",
        "",
        "Each half-width is a range. The first figure assumes every image is independent; the"
        " second assumes the images of a group score identically and uses Kish's **effective n**"
        " (`n^2 / sum(group size^2)`). The truth lies between. Both ignore the noise of the"
        " threshold itself, so the harness's bootstrap intervals (Phase 3) will be somewhat wider."
        " A slice with **>= 500** pixels-only images is one that gate rules 2 and 3 check.",
        "",
    ]
    reals = [
        r
        for r in rows
        if r["split"] == "val"
        and r["label"] == "real"
        and r["role"] in ("seen", "unseen")
        and r["pixels"]
    ]
    n_real = len(reals)
    out += [
        f"`val` has {_n(n_real)} pixels-only real images in its main pool (seen and unseen"
        " sources). If the operating threshold for TPR at 1% FPR is set on them, it rests on the"
        f" {_n(round(n_real * 0.01))} real images that score above it; at 0.1% FPR, on"
        f" {_n(round(n_real * 0.001))}. TPR at 0.1% FPR is therefore reported but too noisy to gate"
        " on.",
        "",
        "### Fakes by generator family",
        "",
        "On a slice of 500 images a loss of 2.0 points of TPR, the limit of gate rule 2, is well"
        " inside the noise of a single measurement: the rule can only work on paired differences"
        " (the same images scored before and after a change), as rule 1 does. The harness"
        " (Phase 3) defines it that way.",
        "",
        *_slice_table(
            rows,
            lambda r: f"{r['family']} ({r['role']})" if r["role"] in ("seen", "unseen") else None,
            "fake",
        ),
        "",
        "### Fakes by seen and unseen, and reference sets",
        "",
        *_slice_table(
            rows,
            lambda r: (
                f"{r['dataset']} (reference)" if r["role"] == "reference" else f"all {r['role']}"
            ),
            "fake",
        ),
        "",
        "### Real images by source, hard-negative category and reference set",
        "",
        *_slice_table(
            rows,
            lambda r: (
                f"{r['hard_negative']} (hard negative)"
                if r["role"] == "hard-negative"
                else f"{r['dataset']} (reference)"
                if r["role"] == "reference"
                else f"{r['source']} ({r['role']})"
            ),
            "real",
        ),
        "",
    ]
    out += _groups(rows)
    out += _degradations(rows)
    out += _originals(rows)
    out += [
        "## Gaps",
        "",
        "- **Content type.** `docs/PLAN.md` §5 asks for slices by content type (people, scenes,"
        " text, art...), but no dataset here labels content per image, so there are none yet.",
        "- **`phone-photo`** hard negatives wait on batch C or Wikimedia Commons (open question 0"
        " in `STATUS.md`).",
        "- **Qwen-Image and HunyuanImage** arrive with batch C as unseen families.",
        *[
            f"- **{fam}** has no image in the pixels-only tracks: all {_n(n)} of its `val` images"
            " have a short side below 288 px. It is measured on the with-metadata track only."
            for fam, n in _absent(rows)
        ],
        "",
    ]
    wrapped = [
        textwrap.fill(
            line, 100, break_on_hyphens=False, subsequent_indent="  " * line.startswith("- ")
        )
        if len(line) > 100 and not line.startswith("|")
        else line
        for line in out
    ]
    return "\n".join(wrapped)


def _absent(rows: list[dict[str, Any]]) -> list[tuple[str, int]]:
    every: collections.Counter[str] = collections.Counter()
    pixels: collections.Counter[str] = collections.Counter()
    for r in rows:
        if r["split"] == "val" and r["family"]:
            every[r["family"]] += 1
            pixels[r["family"]] += r["pixels"]
    return [(f, n) for f, n in sorted(every.items()) if not pixels[f]]


def _groups(rows: list[dict[str, Any]]) -> list[str]:
    by: dict[tuple[str, str], list[int]] = collections.defaultdict(list)
    for r in rows:
        if r["split"] == "val" and r["pixels"]:
            by[(r["dataset"], r["label"])].append(r["group"])
    out = [
        "### Groups by dataset (`val`, pixels-only)",
        "",
        "Where a dataset's effective n is far below its image count, its images come in large"
        " groups: many images of one prompt (several seeds, several generators on the same"
        " prompt), or near-duplicate clusters that chain several prompts into one group (in"
        " Synthbuster, near-identical pictures from different prompts).",
        "",
        "| Dataset | Label | Images | Groups | Largest group | Effective n |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for (dataset, label), gs in sorted(by.items()):
        sizes = collections.Counter(gs)
        out.append(
            f"| {dataset} | {label} | {_n(len(gs))} | {_n(len(sizes))} |"
            f" {_n(max(sizes.values()))} | {effective_n(gs):,.0f} |"
        )
    out.append("")
    return out


def _degradations(rows: list[dict[str, Any]]) -> list[str]:
    tally: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    totals: collections.Counter[str] = collections.Counter()
    for r in rows:
        if r["split"] != "val" or not r["pixels"]:
            continue
        totals[r["label"]] += 1
        for op in _robust_ops(r["plan"]):
            tally[op][r["label"]] += 1
    out = [
        "## Degradation slices of the robust track (`val`)",
        "",
        "Each image's degradation chain is drawn from a seed made from its image id, so a"
        " degradation is as likely on a real image as on a fake one. The shares below check that;"
        " the counts say which degradation slices are large enough to gate on.",
        "",
        "| Degradation | Real | Fake | Real share | Fake share | >= 500 of each |",
        "|---|---:|---:|---:|---:|:---:|",
    ]
    for op in sorted(tally, key=lambda o: (o[0].isdigit() or o.startswith("last"), o)):
        real, fake = tally[op]["real"], tally[op]["fake"]
        gate = "yes" if min(real, fake) >= GATE_MIN else "no"
        out.append(
            f"| {op} | {_n(real)} | {_n(fake)} | {real / totals['real']:.1%} |"
            f" {fake / totals['fake']:.1%} | {gate} |"
        )
    out += [
        "",
        "Real images include the hard negatives and the reference sets' real images, so the"
        " counts are larger for real than for fake.",
        "",
    ]
    return out


def _originals(rows: list[dict[str, Any]]) -> list[str]:
    sides: dict[tuple[str, str, str], list[int]] = collections.defaultdict(list)
    png: collections.Counter[tuple[str, str, str]] = collections.Counter()
    for r in rows:
        k = (r["split"], r["role"], r["label"])
        if r["width"] and r["height"]:
            sides[k].append(min(int(r["width"]), int(r["height"])))
        if r["format"] in ("PNG", "TIFF", "WEBP", "GIF"):
            png[k] += 1
    out = [
        "## The original files",
        "",
        "The with-metadata track uses the files as published, so these differences between real"
        " and fake are visible to a detector there; the pixels-only tracks remove them, which the"
        " leakage test checks ([`leakage.md`](leakage.md)).",
        "",
        "| Split | Role | Label | Images | Short side, px (10th / 50th / 90th percentile) |"
        " Not JPEG |",
        "|---|---|---|---:|---|---:|",
    ]
    for split in SPLITS:
        for role in ROLES:
            for label in mf.LABELS:
                k = (split, role, label)
                if sides[k]:
                    out.append(
                        f"| {split} | {role} | {label} | {_n(len(sides[k]))} |"
                        f" {_quantiles(sides[k])} | {png[k] / len(sides[k]):.0%} |"
                    )
    out.append("")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("command", choices=["write", "check"])
    args = parser.parse_args(argv)
    text = render(load())
    current = DOC.read_text() if DOC.exists() else ""
    if text == current:
        return 0
    if args.command == "write":
        DOC.write_text(text)
        print(f"wrote {DOC.relative_to(REPO)}")
        return 0
    print(f"out of date: {DOC.relative_to(REPO)}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
