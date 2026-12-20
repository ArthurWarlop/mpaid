"""Assign every manifest row to a split (docs/PLAN.md section 4.3).

Usage (from the repository root):

    uv run python scripts/make_splits.py run   # writes manifests/splits.parquet and the doc

It reads the dataset manifests and ``manifests/dedupe.parquet``, groups duplicates and prompt
siblings, and assigns each group to train, calib, val, test_sealed or reserve with the rules of
``mpaid.data.splits``; see ``docs/datasets/splits.md``. Nothing here reads images.
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

from mpaid import benchmark
from mpaid.data import manifest as mf
from mpaid.data import splits as sp

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
DEDUPE = MANIFESTS / "dedupe.parquet"
FACES = MANIFESTS / "faces.parquet"
RESULT = MANIFESTS / "splits.parquet"
DOC = REPO / "docs" / "datasets" / "splits.md"
COLUMNS = [
    "image_id",
    "dataset",
    "container",
    "member",
    "row",
    "label",
    "generator",
    "source",
    "hard_negative",
    "prompt_key",
    "format",
]
SHOWN = ("train", "calib", "val", "test_sealed", "fresh", "reserve")


def _datasets() -> list[str]:
    return sorted(p.stem for p in MANIFESTS.glob("*.parquet") if p.stem not in mf.NOT_DATASETS)


def _location(row: dict[str, Any]) -> tuple[str, str, str, int]:
    return (row["dataset"], row["container"], row["member"] or "", row["row"] or -1)


def run() -> None:
    _pa, pq = mf.arrow()
    rows: list[dict[str, Any]] = []
    for dataset_id in _datasets():
        rows += pq.read_table(MANIFESTS / f"{dataset_id}.parquet", columns=COLUMNS).to_pylist()
    dedupe = {
        _location(r): r
        for r in pq.read_table(
            DEDUPE, columns=["dataset", "container", "member", "row", "cluster", "keep"]
        ).to_pylist()
    }
    faces = {
        _location(r)
        for r in pq.read_table(
            FACES, columns=["dataset", "container", "member", "row", "faces"]
        ).to_pylist()
        if r["faces"] > 0
    }

    # a near-duplicate of a photo with a face shows the face too: exclude its whole cluster (a
    # fresh dataset's faces reach only fresh rows, so that adding one moves no other image)
    def fresh(dataset: str) -> bool:
        return dataset in sp.FRESH_DATASETS

    face_clusters = {
        d["cluster"]
        for loc, d in dedupe.items()
        if loc in faces and d["cluster"] is not None and not fresh(loc[0])
    }
    fresh_face_clusters = {
        d["cluster"] for loc, d in dedupe.items() if loc in faces and d["cluster"] is not None
    }
    clusters: list[str | None] = []
    items: list[sp.Item] = []
    reasons: list[str | None] = []
    for row in rows:
        d = dedupe.get(_location(row))
        clusters.append(d["cluster"] if d else None)
        clustered_faces = fresh_face_clusters if fresh(row["dataset"]) else face_clusters
        face = _location(row) in faces or (d is not None and d["cluster"] in clustered_faces)
        duplicate = d is not None and not d["keep"]
        reasons.append("face" if face else "duplicate" if duplicate else None)
        r = sp.role(
            row["dataset"], row["label"], row["generator"], row["source"], row["hard_negative"]
        )
        items.append(
            sp.Item(
                label=row["label"],
                role=r,
                stratum=sp.stratum(row["dataset"], row["label"], row["generator"], row["source"]),
                kept=reasons[-1] is None,
            )
        )
    main = [i for i, r in enumerate(rows) if not fresh(r["dataset"])]
    new = [i for i, r in enumerate(rows) if fresh(r["dataset"])]
    keys = [r["image_id"] for r in rows]
    prompts = [r["prompt_key"] for r in rows]
    group = [0] * len(rows)
    split: list[sp.Split] = ["excluded"] * len(rows)
    main_group = sp.groups([clusters[i] for i in main], [prompts[i] for i in main])
    main_split = sp.assign([items[i] for i in main], main_group, [keys[i] for i in main])
    for j, i in enumerate(main):
        group[i], split[i] = int(main_group[j]), main_split[j]
    # fresh: its own groups, numbered after the others; a duplicate of another dataset's image
    # is excluded
    known = {clusters[i] for i in main if clusters[i] is not None}
    seen_before = [clusters[i] is not None and clusters[i] in known for i in new]
    fresh_group = sp.groups([clusters[i] for i in new], [prompts[i] for i in new])
    offset = max(group, default=-1) + 1
    fresh_split = sp.assign_fresh(
        [items[i] for i in new], fresh_group, [keys[i] for i in new], seen_before
    )
    for j, i in enumerate(new):
        group[i], split[i] = offset + int(fresh_group[j]), fresh_split[j]
        if seen_before[j] and reasons[i] is None:
            reasons[i] = "duplicate"

    out = [
        {
            "dataset": row["dataset"],
            "container": row["container"],
            "member": row["member"],
            "row": row["row"],
            "split": split[i],
            "role": items[i].role,
            "family": sp.family(row["generator"])
            if row["label"] == "fake" and row["generator"] and items[i].role != "reference"
            else None,
            "group": int(group[i]),
            "excluded_by": reasons[i],
        }
        for i, row in enumerate(rows)
    ]
    pa, pq = mf.arrow()
    digests = {d: mf.sha256_file(MANIFESTS / f"{d}.parquet") for d in _datasets()}
    digests["dedupe"] = mf.sha256_file(DEDUPE)
    digests["faces"] = mf.sha256_file(FACES)
    schema = pa.schema(
        [
            ("dataset", pa.string()),
            ("container", pa.string()),
            ("member", pa.string()),
            ("row", pa.int64()),
            ("split", pa.string()),
            ("role", pa.string()),
            ("family", pa.string()),
            ("group", pa.int32()),
            ("excluded_by", pa.string()),
        ]
    ).with_metadata(
        {
            "mpaid_benchmark_version": benchmark.VERSION,
            "parameters": json.dumps(sp.parameters(), sort_keys=True),
            "inputs": json.dumps(digests, sort_keys=True),
        }
    )
    table = pa.Table.from_pylist(out, schema=schema)
    pq.write_table(table, RESULT, compression="zstd", compression_level=19)
    print(f"wrote {RESULT.relative_to(REPO)}: {len(out):,} rows")
    _write_doc(rows, items, out)


def _table(
    title: str,
    keys: list[str],
    count: Callable[[str, str], int],
    first: str,
    extra: Callable[[str], str] | None = None,
    extra_name: str = "Role",
) -> list[str]:
    head = (
        f"| {first} |" + (f" {extra_name} |" if extra else "") + "".join(f" `{s}` |" for s in SHOWN)
    )
    lines = [title, "", head, "|---|" + ("---|" if extra else "") + "---:|" * len(SHOWN)]
    for k in keys:
        cells = "".join(f" {count(k, s):,} |" for s in SHOWN)
        lines.append(f"| {k} |" + (f" {extra(k)} |" if extra else "") + cells)
    total = "".join(f" **{sum(count(k, s) for k in keys):,}** |" for s in SHOWN)
    lines.append("| **Total** |" + (" |" if extra else "") + total)
    return [*lines, ""]


METHOD = """# Splits

_Generated by `uv run python scripts/make_splits.py run`; do not edit by hand. The result is
`manifests/splits.parquet`: one row per manifest row, keyed like the manifests by dataset,
container, member and row, with its `split`, `role`, generator `family`, duplicate `group` and
`excluded_by`._

Benchmark version **{version}**. Split definitions are part of the benchmark: any change here is
a harness change in its own PR and bumps the version (`CLAUDE.md` rule 2).

## Rules

- **Families.** Every generator belongs to a family, its model line (all Nano Banana versions,
  all Midjourney versions). A **seen** family may appear in every split; an **unseen** family
  appears only in `val` and `test_sealed`, so those measure generalization to generators the
  fusion never saw. Real-image sources are seen or unseen the same way.
- **Their own slices.** Hard negatives (`docs/PLAN.md` 4.6) and the references without per-image
  generators ({references}) are outside the main pool, in `val` and `test_sealed`. NTIRE may feed a
  fit (decision of 2026-12-09), but stays out of `calib` so that `val` keeps it as unseen.
- **Hard cases for `calib`** (since 2.0.0). Three fusions in a row gained on `val` and failed the
  gate on human art, degraded photos and good-quality JPEGs, of which `calib` held none. So
  {calib_sets} also give `calib` whole groups that `val` and
  `test_sealed` leave over. `val` keeps, for each kind, a source that `calib` never holds:
  WikiArt for art, the Commons photos for phones, NTIRE and AIGI-26 for degraded images. Reports
  show art per dataset for that reason.
- **Groups.** Duplicate clusters (`docs/datasets/dedupe.md`) and images sharing a prompt are
  merged into groups; a group goes to one split as a whole. A group with any member that is not
  seen is evaluation-only.
- **One image per group and stratum.** A split takes at most {cap} image of a group per stratum
  (one generator, or one real source, of one dataset): the one with the smallest image id. The
  group's other images of that stratum go to `reserve`. Several seeds of one prompt from one
  generator are nearly one measurement; without the cap, EvalGEN (20 seeds of each prompt per
  generator) put each of its generators' 260 `val` images on 12 prompts
  ([`split-stats.md`](split-stats.md)).
- **Hashing.** A group's number in [0, 1) comes from the SHA-256 of
  `{salt}:<smallest image id>`. Groups of seen images go to `train` below {train}, `calib`
  below {calib}, `val` below {val}, and `test_sealed` above; evaluation-only groups go to `val`
  below {eval_val}, else `test_sealed`. This does not depend on other datasets: adding batch C
  moves no existing group to another split (unless a new image joins its duplicate cluster),
  though it can change which real images of the main pool are used, as those balance the fakes.
  DomainNet is the exception: 2.0.0 samples more of it, so some of its 1.x images moved to `calib`.
- **Quotas.** Per split, each stratum (one generator, or one real source, of one dataset) takes
  groups in hash order up to its quota (table below); the groups left over go to `reserve`, which
  this version does not use. A later version that uses `reserve` keeps each group's images out of
  every split but the group's own. Real images of the main pool (seen and unseen sources) are taken in
  proportion to what each source has in the split, up to the number of fakes of the main pool.
- Images dropped by deduplication (`docs/datasets/dedupe.md`) and photos with a detected face,
  with their near duplicates (`docs/datasets/faces.md`, `CLAUDE.md` rule 9), are `excluded`;
  `excluded_by` says which.

The families held out were chosen so that `val` and `test_sealed` judge the 2025-26 commercial
generators (Nano Banana, GPT-Image, Seedream and the others below) as unseen, while `calib` still
holds some 2025-26 open generators (Z-Image, Illustrious, HiDream, Lumina) and newer versions of
seen lines (FLUX.2, Midjourney 7, Imagen 4, Ideogram 3). Qwen-Image, HunyuanImage and LongCat-Image
are unseen families too.

In OpenFake, several 2025 generators were run on the same prompts. A seen generator that shares
prompts with an unseen one (Ideogram 2 and Lumina in OpenFake) therefore has most of its OpenFake
images in `val` and `test_sealed`: the prompt group is evaluation-only as a whole. Treasure's generators share
numbered prompts the same way.
"""


def _write_doc(rows: list[dict[str, Any]], items: list[sp.Item], out: list[dict[str, Any]]) -> None:
    split = [o["split"] for o in out]
    by: collections.Counter[tuple[str, str]] = collections.Counter()

    def tally(key: Callable[[int], str | None]) -> collections.Counter[tuple[str, str]]:
        c: collections.Counter[tuple[str, str]] = collections.Counter()
        for i in range(len(rows)):
            k = key(i)
            if k is not None:
                c[k, split[i]] += 1
        return c

    lines = METHOD.format(
        version=benchmark.VERSION,
        references=", ".join(f"`{d}`" for d in sorted(sp.REFERENCE_DATASETS)),
        calib_sets=", ".join(f"`{d}`" for d in sorted(sp.CALIB_QUOTAS)),
        salt=sp.SALT,
        train=sp.SEEN_RANGES[0][1],
        calib=sp.SEEN_RANGES[1][1],
        val=sp.SEEN_RANGES[2][1],
        eval_val=sp.EVALUATION_RANGES[0][1],
        cap=sp.GROUP_CAP,
    ).splitlines()
    lines += [
        "",
        "Quotas, in images per stratum:",
        "",
        "| Role | Label |" + "".join(f" `{s}` |" for s in SHOWN[:4]),
        "|---|---|" + "---:|" * 4,
    ]
    for label, quotas in (("fake", sp.FAKE_QUOTAS), ("real", sp.REAL_QUOTAS)):
        for r in sp.ROLES:
            cells = [quotas.get((s, r)) for s in SHOWN[:4]]
            if any(cells):
                lines.append(
                    f"| {r} | {label} |" + "".join(f" {c:,} |" if c else " - |" for c in cells)
                )
    lines += ["", "Quotas of single datasets, in images per stratum:", ""]
    lines += ["| Dataset | `calib` | `val` and `test_sealed`, each |", "|---|---:|---:|"]
    for d in sorted({*sp.CALIB_QUOTAS, *sp.EVALUATION_QUOTAS}):
        evaluation = sp.EVALUATION_QUOTAS.get(d)
        lines.append(
            f"| `{d}` | {sp.CALIB_QUOTAS.get(d, 0):,} |"
            f" {'as its role' if evaluation is None else f'{evaluation:,}'} |"
        )
    lines += [
        "",
        "Real images of seen and unseen sources have no fixed quota: they are balanced"
        " against the fakes",
        "of the main pool.",
        "",
    ]

    def kind(i: int) -> str:
        r = items[i].role
        if r == "reference":
            return f"reference {rows[i]['label']}"
        if r == "hard-negative":
            return "hard negative"
        return f"{r} {rows[i]['label']}"

    by = tally(kind)
    kinds = [
        "seen fake",
        "unseen fake",
        "seen real",
        "unseen real",
        "hard negative",
        "reference fake",
        "reference real",
    ]
    lines += [
        "## Sizes",
        "",
        f"{len(rows):,} manifest rows; {split.count('excluded'):,} excluded"
        f" ({sum(o['excluded_by'] == 'duplicate' for o in out):,} by deduplication,"
        f" {sum(o['excluded_by'] == 'face' for o in out):,} by the face filter).",
        "",
    ]
    lines += _table("Images by role and label:", kinds, lambda k, s: by[k, s], "Images")
    label = tally(lambda i: rows[i]["label"])
    lines += _table("All images by label:", ["real", "fake"], lambda k, s: label[k, s], "Label")

    fam = tally(lambda i: out[i]["family"])
    unseen = sorted(sp.UNSEEN_FAMILIES)
    seen = sorted(set(sp.FAMILIES) - sp.UNSEEN_FAMILIES)
    lines += _table(
        "## Generator families",
        [f for f in seen + unseen if any(fam[f, s] for s in SHOWN)],
        lambda k, s: fam[k, s],
        "Family",
        lambda k: "unseen" if k in sp.UNSEEN_FAMILIES else "seen",
    )
    gens = tally(
        lambda i: f"{rows[i]['generator']} ({rows[i]['dataset']})" if out[i]["family"] else None
    )
    lines += _table(
        "Fakes by generator and dataset:",
        sorted({k for k, _ in gens}, key=lambda k: (sp.family(k.split(" ")[0]), k)),
        lambda k, s: gens[k, s],
        "Generator (dataset)",
        lambda k: sp.family(k.split(" ")[0]),
        "Family",
    )
    src = tally(
        lambda i: (
            f"{rows[i]['source']} ({rows[i]['dataset']})"
            if items[i].role in ("seen", "unseen") and rows[i]["label"] == "real"
            else None
        )
    )
    lines += _table(
        "## Real sources",
        sorted({k for k, _ in src}),
        lambda k, s: src[k, s],
        "Source (dataset)",
        lambda k: "unseen" if k.split(" ")[0] in sp.UNSEEN_SOURCES else "seen",
    )
    hn = tally(lambda i: rows[i]["hard_negative"] if items[i].role == "hard-negative" else None)
    lines += _table(
        "## Hard negatives",
        sorted({k for k, _ in hn}),
        lambda k, s: hn[k, s],
        "Category",
    )
    per = tally(
        lambda i: (
            f"{rows[i]['hard_negative']} ({rows[i]['dataset']})"
            if items[i].role == "hard-negative"
            else None
        )
    )
    lines += _table(
        "Hard negatives by dataset:",
        sorted({k for k, _ in per}),
        lambda k, s: per[k, s],
        "Category (dataset)",
    )
    ref = tally(
        lambda i: (
            f"{rows[i]['dataset']} {rows[i]['label']}" if items[i].role == "reference" else None
        )
    )
    lines += _table(
        "## Robustness references",
        sorted({k for k, _ in ref}),
        lambda k, s: ref[k, s],
        "Dataset, label",
    )
    fmt = tally(lambda i: f"{rows[i]['label']} {rows[i]['format']}")
    lines += _table(
        "## File formats\n\nThe original files still give the label away (real images are mostly"
        " JPEG,\nfakes often PNG); the clean-normalized track removes that (`docs/PLAN.md` 4.4).",
        sorted({k for k, _ in fmt}),
        lambda k, s: fmt[k, s],
        "Label, format",
    )
    DOC.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    print(f"wrote {DOC.relative_to(REPO)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("run", help="assign splits and write the result and the doc")
    args = parser.parse_args(argv)
    if args.command == "run":
        run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
