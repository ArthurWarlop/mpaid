"""Exclude images with faces from real photo sets that may show private individuals (rule 9).

Usage (from the repository root, with the ``data`` extra: ``uv sync --extra data``):

    uv run python scripts/face_filter.py fetch-model     # YuNet into $MPAID_DATA_ROOT/models/
    uv run python scripts/face_filter.py run [--workers 8]
    uv run python scripts/face_filter.py sheet <id> kept|found <out dir>   # contact sheets

``run`` checks every image of the datasets in ``mpaid.data.faces.FILTERED_DATASETS`` and writes
``manifests/faces.parquet`` and ``docs/datasets/faces.md``; ``scripts/make_splits.py`` then
excludes the images with a face. ``sheet`` writes small thumbnails, 100 to a page, outside the
repository, to check the filter by eye.
"""

from __future__ import annotations

import argparse
import collections
import io
import json
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

from mpaid.data import download as dl
from mpaid.data import faces as fc
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
RESULT = MANIFESTS / "faces.parquet"
DOC = REPO / "docs" / "datasets" / "faces.md"
LOCATION = ["dataset", "container", "member", "row"]

_detector: fc.Detector | None = None


def _check(job: tuple[str, dict[str, Any]]) -> tuple[int, float, int] | None:
    global _detector
    if _detector is None:
        _detector = fc.Detector(fc.models_dir() / fc.MODEL.path)
    root, row = job
    data = mf.read_images(Path(root), [row])[0]
    found = None if data is None else _detector.detect_bytes(data)
    return None if found is None else (found.count, found.score, found.size)


def _datasets() -> list[str]:
    return sorted(d for d in fc.FILTERED_DATASETS if (MANIFESTS / f"{d}.parquet").exists())


def _rows(dataset_id: str) -> list[dict[str, Any]]:
    _pa, pq = mf.arrow()
    rows = pq.read_table(MANIFESTS / f"{dataset_id}.parquet", columns=[*LOCATION, "label"])
    return [
        {k: r[k] for k in LOCATION}
        for r in rows.to_pylist()
        if dataset_id not in fc.REAL_ONLY or r["label"] == "real"
    ]


def _previous() -> dict[tuple[Any, ...], dict[str, Any]]:
    """The last result's rows, by location, if made with the same model and parameters.

    The raw files are pinned by their SHA-256 (``registry/checksums/``), so an image found at the
    same location is the same image: it is not read again.
    """
    if not RESULT.exists():
        return {}
    meta = mf.manifest_metadata(RESULT)
    before: dict[str, Any] = json.loads(meta.get("parameters", "{}"))
    now: dict[str, Any] = json.loads(json.dumps(fc.parameters()))
    before.pop("datasets", None)
    now.pop("datasets", None)  # adding a dataset changes nothing about the others
    if meta.get("model_sha256") != fc.MODEL.sha256 or before != now:
        return {}
    _pa, pq = mf.arrow()
    return {tuple(r[k] for k in LOCATION): r for r in pq.read_table(RESULT).to_pylist()}


def run(workers: int) -> None:
    fc.fetch_model()
    out: list[dict[str, Any]] = []
    previous = _previous()
    for dataset_id in _datasets():
        rows = _rows(dataset_id)
        kept = [previous.get(tuple(r[k] for k in LOCATION)) for r in rows]
        if all(k is not None for k in kept):
            out += [k for k in kept if k is not None]
            print(f"{dataset_id}: {len(rows):,} kept from the last run")
            continue
        root = str(dl.raw_dir(dataset_id))
        for row, found in zip(
            rows, mf.map_ordered(_check, [(root, r) for r in rows], workers=workers), strict=True
        ):
            if found is None:
                raise SystemExit(f"{dataset_id}: cannot read {row['container']}")
            count, score, size = found
            out.append({**row, "faces": count, "score": round(score, 4), "size": size})
        print(
            f"{dataset_id}: {len(rows):,} checked, {sum(o['faces'] > 0 for o in out[-len(rows) :]):,}"
            " with a face"
        )
    pa, pq = mf.arrow()
    schema = pa.schema(
        [
            ("dataset", pa.string()),
            ("container", pa.string()),
            ("member", pa.string()),
            ("row", pa.int64()),
            ("faces", pa.int32()),
            ("score", pa.float32()),
            ("size", pa.int32()),
        ]
    ).with_metadata(
        {
            "model": fc.MODEL_ID,
            "model_sha256": fc.MODEL.sha256 or "",
            "parameters": json.dumps(fc.parameters(), sort_keys=True),
            "manifests": json.dumps(
                {d: mf.sha256_file(MANIFESTS / f"{d}.parquet") for d in _datasets()},
                sort_keys=True,
            ),
        }
    )
    pq.write_table(
        pa.Table.from_pylist(out, schema=schema), RESULT, compression="zstd", compression_level=19
    )
    print(f"wrote {RESULT.relative_to(REPO)}: {len(out):,} rows")
    _write_doc(out)


def _bucket(size: int) -> str:
    for top in (32, 64, 128, 256, 512):
        if size < top:
            return f"under {top} px"
    return "512 px or more"


def _write_doc(out: list[dict[str, Any]]) -> None:
    per: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    sizes: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for o in out:
        per[o["dataset"]]["checked"] += 1
        if o["faces"] > 0:
            per[o["dataset"]]["found"] += 1
            sizes[o["dataset"]][_bucket(o["size"])] += 1
    order = [f"under {t} px" for t in (32, 64, 128, 256, 512)] + ["512 px or more"]
    lines = [
        "# Face filter",
        "",
        "_Generated by `uv run python scripts/face_filter.py run`; do not edit by hand. The result"
        " is",
        "`manifests/faces.parquet`: one row per checked image, with how many faces were found,"
        " the best",
        "score and the largest face's longer side in pixels. Nothing else about a face is stored._",
        "",
        "Some established datasets of camera photos show people who never agreed to be in a"
        " benchmark",
        "(HDR+ shows its authors' friends and family; FiveK's own 'person' tags miss some). Every",
        "image of the datasets below is checked with YuNet (`registry/models.yaml`,"
        f" `{fc.MODEL_ID}`),",
        "both upright (by its EXIF orientation) and as stored,",
        f"at long sides of {', '.join(str(s) for s in fc.SCALES)} pixels with score threshold"
        f" {fc.SCORE_THRESHOLD},",
        "and an image with a detected face is excluded from every split"
        " (`docs/datasets/splits.md`,",
        "`CLAUDE.md` rule 9). The files stay in the data root as published.",
        "",
        "Checked by eye on contact sheets (2026-12-06, 2026-12-07 and 2026-12-14): no visible face"
        " among the kept images",
        "at thumbnail size. The last check, of the three sets added in benchmark 2.0.0, found a"
        " portrait that the",
        "filter had missed because its pixels lie sideways; since then each photo is also"
        " searched upright. People seen from behind, from the side or far away remain, which a"
        " face filter cannot catch."
        " Many FiveK",
        "detections are false positives (animal faces, statues, mannequins): the filter errs on"
        " the side",
        "of dropping a photo.",
        "",
        "| Dataset | Checked | With a face | Kept |",
        "|---|---:|---:|---:|",
    ]
    for d in sorted(per):
        c = per[d]
        lines.append(
            f"| `{d}` | {c['checked']:,} | {c['found']:,} | {c['checked'] - c['found']:,} |"
        )
    lines += ["", "Largest face found, longer side:", ""]
    lines += ["| Dataset | " + " | ".join(order) + " |", "|---|" + "---:|" * len(order)]
    for d in sorted(per):
        lines.append(f"| `{d}` | " + " | ".join(f"{sizes[d][b]:,}" for b in order) + " |")
    DOC.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {DOC.relative_to(REPO)}")


def sheet(dataset_id: str, which: str, out_dir: Path) -> None:
    """Contact sheets of 100 thumbnails of 128 px, outside the repository."""
    if out_dir.resolve().is_relative_to(REPO):
        raise SystemExit("write contact sheets outside the repository")
    _pa, pq = mf.arrow()
    rows = [
        r
        for r in pq.read_table(RESULT).to_pylist()
        if r["dataset"] == dataset_id and (r["faces"] > 0) == (which == "found")
    ]
    out_dir.mkdir(parents=True, exist_ok=True)
    root = dl.raw_dir(dataset_id)
    for page in range(0, len(rows), 100):
        canvas = Image.new("RGB", (1280, 1280), "white")
        for k, row in enumerate(rows[page : page + 100]):
            data = mf.read_images(root, [{**row}])[0]
            if data is None:
                continue
            with Image.open(io.BytesIO(data)) as im:
                im.draft("RGB", (256, 256))
                thumb = mf.rgb_image(ImageOps.exif_transpose(im))
                thumb.thumbnail((128, 128))
            canvas.paste(thumb, ((k % 10) * 128, (k // 10) * 128))
        path = out_dir / f"{dataset_id}-{which}-{page // 100:02d}.jpg"
        canvas.save(path, quality=85)
    print(f"wrote {(len(rows) + 99) // 100} sheets of {len(rows):,} images to {out_dir}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch-model", help="download YuNet into the data root")
    p_run = sub.add_parser("run", help="check every image and write the result and the doc")
    p_run.add_argument("--workers", type=int, default=8)
    p_sheet = sub.add_parser("sheet", help="contact sheets for checking by eye")
    p_sheet.add_argument("id")
    p_sheet.add_argument("which", choices=["kept", "found"])
    p_sheet.add_argument("out", type=Path)
    args = parser.parse_args(argv)
    if args.command == "fetch-model":
        print(fc.fetch_model())
    elif args.command == "run":
        run(args.workers)
    else:
        sheet(args.id, args.which, args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
