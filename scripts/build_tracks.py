"""Build the clean and robust tracks of the split images (``mpaid.data.tracks``).

Usage (from the repository root):

    uv run python scripts/build_tracks.py run [--workers 8]

Every image of ``train``, ``calib`` and ``val`` in ``manifests/splits.parquet`` is made into its
clean and robust files, written to ``$MPAID_DATA_ROOT/derived/<track>/<split>/<dataset>.parquet``
(columns ``image_id`` and ``data``). ``manifests/tracks.parquet`` records, for each image, whether
it entered the tracks, the SHA-256 of both files and its robust chain; ``docs/datasets/tracks.md``
summarizes them. ``test_sealed`` is never built here: only the release workflow builds it.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from mpaid import benchmark, paths
from mpaid.data import download as dl
from mpaid.data import manifest as mf
from mpaid.data import tracks as tr

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
SPLITS = MANIFESTS / "splits.parquet"
RESULT = MANIFESTS / "tracks.parquet"
DOC = REPO / "docs" / "datasets" / "tracks.md"
LOCATION = ["dataset", "container", "member", "row"]
BUILT_SPLITS = ("train", "calib", "val")
CHUNK = 256
READ_BUDGET = 256 * 2**20
"""Most bytes of source images read at once."""


def derived_dir() -> Path:
    return paths.data_root() / "derived"


def _make(job: tuple[str, bytes | None]) -> dict[str, Any]:
    image_id, data = job
    if data is None:
        return {"status": "missing"}
    try:
        im, facts = tr.canonical(data)
    except tr.TrackError as exc:
        return {"status": exc.reason}
    plan = tr.robust_plan(image_id)
    return {
        "status": "ok",
        "icc": facts["icc"],
        "clean": tr.clean(im),
        "robust": tr.robust(im, plan),
        "plan": plan,
    }


def _rows() -> dict[str, list[dict[str, Any]]]:
    _pa, pq = mf.arrow()
    chosen = [
        r
        for r in pq.read_table(SPLITS, columns=[*LOCATION, "split", "role"]).to_pylist()
        if r["split"] in BUILT_SPLITS
    ]
    by_dataset: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for r in chosen:
        by_dataset[r["dataset"]].append(r)
    for dataset_id, rows in by_dataset.items():
        facts = {
            tuple(m[k] for k in LOCATION): m
            for m in pq.read_table(
                MANIFESTS / f"{dataset_id}.parquet",
                columns=[*LOCATION, "image_id", "label", "bytes"],
            ).to_pylist()
        }
        for r in rows:
            m = facts[tuple(r[k] for k in LOCATION)]
            r.update(image_id=m["image_id"], label=m["label"], bytes=m["bytes"])
        rows.sort(key=lambda r: (r["container"], r["row"] or 0, r["member"] or ""))
    return dict(sorted(by_dataset.items()))


def _chunks(rows: list[dict[str, Any]]) -> Iterator[list[dict[str, Any]]]:
    chunk: list[dict[str, Any]] = []
    size = 0
    for r in rows:
        if chunk and (len(chunk) >= CHUNK or size + r["bytes"] > READ_BUDGET):
            yield chunk
            chunk, size = [], 0
        chunk.append(r)
        size += r["bytes"]
    if chunk:
        yield chunk


def _jobs(dataset_id: str, rows: list[dict[str, Any]]) -> Iterator[tuple[str, bytes | None]]:
    root = dl.raw_dir(dataset_id)
    for chunk in _chunks(rows):
        for r, data in zip(chunk, mf.read_images(root, chunk), strict=True):
            yield r["image_id"], data


class _Writers:
    """One Parquet writer per (track, split, dataset), opened on first use."""

    def __init__(self) -> None:
        pa, _pq = mf.arrow()
        self.schema = pa.schema([("image_id", pa.string()), ("data", pa.binary())])
        self.open: dict[tuple[str, str, str], Any] = {}
        self.pending: dict[tuple[str, str, str], list[dict[str, Any]]] = collections.defaultdict(
            list
        )

    def add(self, key: tuple[str, str, str], image_id: str, data: bytes) -> None:
        self.pending[key].append({"image_id": image_id, "data": data})
        if len(self.pending[key]) >= CHUNK:
            self.flush(key)

    def flush(self, key: tuple[str, str, str]) -> None:
        pa, pq = mf.arrow()
        if key not in self.open:
            track, split, dataset_id = key
            path = derived_dir() / track / split / f"{dataset_id}.parquet"
            path.parent.mkdir(parents=True, exist_ok=True)
            self.open[key] = pq.ParquetWriter(path, self.schema, compression="none")
        if self.pending[key]:
            self.open[key].write_table(pa.Table.from_pylist(self.pending[key], schema=self.schema))
            self.pending[key] = []

    def close(self) -> None:
        for key in list(self.pending):
            self.flush(key)
        for writer in self.open.values():
            writer.close()


def run(workers: int) -> None:
    out: list[dict[str, Any]] = []
    writers = _Writers()
    for dataset_id, rows in _rows().items():
        made = mf.map_ordered(
            _make, _jobs(dataset_id, rows), workers=workers, in_flight=4 * workers
        )
        for r, m in zip(rows, made, strict=True):
            record = {k: r[k] for k in LOCATION} | {
                "split": r["split"],
                "image_id": r["image_id"],
                "status": m["status"],
                "icc": m.get("icc"),
                "clean_sha256": None,
                "robust_sha256": None,
                "robust": None,
                "robust_plan": None,
            }
            if m["status"] == "ok":
                for track in tr.TRACKS:
                    writers.add((track, r["split"], dataset_id), r["image_id"], m[track])
                    record[f"{track}_sha256"] = hashlib.sha256(m[track]).hexdigest()
                record["robust"] = tr.summary(m["plan"])
                record["robust_plan"] = json.dumps(m["plan"], separators=(",", ":"))
            out.append(record)
        statuses = collections.Counter(o["status"] for o in out[-len(rows) :])
        print(f"{dataset_id}: {dict(statuses)}", flush=True)
    writers.close()
    _write_result(out)
    _write_doc(out, _rows())


def _write_result(out: list[dict[str, Any]]) -> None:
    pa, pq = mf.arrow()
    schema = pa.schema(
        [
            ("dataset", pa.string()),
            ("container", pa.string()),
            ("member", pa.string()),
            ("row", pa.int64()),
            ("split", pa.string()),
            ("image_id", pa.string()),
            ("status", pa.string()),
            ("icc", pa.string()),
            ("clean_sha256", pa.string()),
            ("robust_sha256", pa.string()),
            ("robust", pa.string()),
            ("robust_plan", pa.string()),
        ]
    ).with_metadata(
        {
            "mpaid_benchmark_version": benchmark.VERSION,
            "parameters": json.dumps(tr.parameters(), sort_keys=True),
            "splits_sha256": mf.sha256_file(SPLITS),
        }
    )
    table = pa.Table.from_pylist(out, schema=schema)
    pq.write_table(table, RESULT, compression="zstd", compression_level=19)
    print(f"wrote {RESULT.relative_to(REPO)}: {len(out):,} rows")


def _write_doc(out: list[dict[str, Any]], rows: dict[str, list[dict[str, Any]]]) -> None:
    info = {tuple(r[k] for k in LOCATION): r for rs in rows.values() for r in rs}
    kept: collections.Counter[tuple[str, str, str]] = collections.Counter()
    dropped: collections.Counter[tuple[str, str, str, str]] = collections.Counter()
    ops: collections.Counter[str] = collections.Counter()
    jpegs: collections.Counter[int] = collections.Counter()
    icc: collections.Counter[str] = collections.Counter()
    for o in out:
        r = info[tuple(o[k] for k in LOCATION)]
        if o["status"] == "ok":
            kept[(o["split"], r["role"], r["label"])] += 1
            plan = json.loads(o["robust_plan"])
            for op in {p["op"] for p in plan} - {"jpeg"}:
                ops[op] += 1
            jpegs[sum(p["op"] == "jpeg" for p in plan)] += 1
            icc[o["icc"]] += 1
        else:
            dropped[(o["split"], o["dataset"], r["label"], o["status"])] += 1
    n_ok = sum(kept.values())
    lines = [
        "# Clean and robust tracks",
        "",
        "_Generated by `uv run python scripts/build_tracks.py run`; do not edit by hand. Per-image",
        "results are in `manifests/tracks.parquet`; the files are in"
        " `$MPAID_DATA_ROOT/derived/<track>/`._",
        "",
        f"Benchmark {benchmark.VERSION}. Method: `mpaid.data.tracks` and `docs/PLAN.md` §4.4-4.5."
        " Every",
        f"image is converted to sRGB, compressed once at JPEG quality {tr.PRE_QUALITY} so that"
        " both classes have a",
        f"JPEG past, center-cropped to a square and downscaled to {tr.SIZE} x {tr.SIZE} (images"
        " with a short side",
        f"below {tr.MIN_SIDE} px are left out) and stripped of metadata. **Clean** stores it once"
        f" as JPEG quality {tr.CLEAN_QUALITY};",
        "**robust** applies a seeded degradation chain and stores its last JPEG. `test_sealed` is"
        " built",
        "only by the release workflow.",
        "",
        "## Images in the tracks",
        "",
        "| Split | Role | Real | Fake |",
        "|---|---|---:|---:|",
    ]
    for split in BUILT_SPLITS:
        for role in ("seen", "unseen", "reference", "hard-negative"):
            real, fake = kept[(split, role, "real")], kept[(split, role, "fake")]
            if real or fake:
                lines.append(f"| {split} | {role} | {real:,} | {fake:,} |")
    lines += [
        "",
        f"## Left out ({sum(dropped.values()):,} images)",
        "",
        "They stay in their split for the with-metadata track.",
        "",
        "| Split | Dataset | Label | Reason | Images |",
        "|---|---|---|---|---:|",
    ]
    for (split, dataset_id, label, status), n in sorted(dropped.items()):
        lines.append(f"| {split} | {dataset_id} | {label} | {status} | {n:,} |")
    lines += [
        "",
        "## Colour",
        "",
        "| Embedded ICC profile | Images |",
        "|---|---:|",
        *(f"| {k} | {v:,} |" for k, v in sorted(icc.items())),
        "",
        "## Robust degradations",
        "",
        "| Degradation | Images | Share |",
        "|---|---:|---:|",
        *(f"| {k} | {v:,} | {v / n_ok:.1%} |" for k, v in sorted(ops.items())),
        *(
            f"| {k} JPEG compression{'s' if k > 1 else ''} | {v:,} | {v / n_ok:.1%} |"
            for k, v in sorted(jpegs.items())
        ),
        "",
    ]
    DOC.write_text("\n".join(lines))
    print(f"wrote {DOC.relative_to(REPO)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_run = sub.add_parser("run", help="build both tracks for train, calib and val")
    p_run.add_argument("--workers", type=int, default=8)
    args = parser.parse_args(argv)
    if args.command == "run":
        run(args.workers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
