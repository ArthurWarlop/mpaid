"""Run a pass over the images of an evaluation table, through the score cache.

The table (:mod:`mpaid.eval.slices`) knows the SHA-256 of the bytes each image has on its
track, so cached results are found without reading any image. Only the misses are read:
pixels-only tracks from ``$MPAID_DATA_ROOT/derived/<track>/<split>/<dataset>.parquet``, the
with-metadata track from the raw downloads (``mpaid.data.manifest.read_images``). Every file read
is checked against its expected SHA-256 before a pass sees it.

An image the loader cannot decode (``mpaid.image.ImageLoadError``, for example a 16-bit TIFF on
the with-metadata track) becomes an abstention with the reason ``load error: ...``; a report
then needs an explicit policy for abstentions (:func:`report_scores`).
"""

from __future__ import annotations

import collections
import hashlib
import time
from collections.abc import Callable, Iterator, Mapping, Sequence
from pathlib import Path
from typing import Any, Final

from mpaid.cache.store import ScoreCache, preprocessing_id
from mpaid.data import manifest as mf
from mpaid.eval.slices import Table
from mpaid.image import ImageLoadError, load_image
from mpaid.passes.base import Pass, PassResult
from mpaid.paths import data_root

WRITE_EVERY: Final = 256


def _pixel_bytes(table: Table, root: Path, wanted: Sequence[int]) -> Iterator[tuple[int, bytes]]:
    by_dataset: dict[str, dict[str, int]] = collections.defaultdict(dict)
    for i in wanted:
        by_dataset[str(table.locations[i][0])][table.image_id[i]] = i
    _pa, pq = mf.arrow()
    for dataset, ids in sorted(by_dataset.items()):
        path = root / "derived" / table.track / table.split / f"{dataset}.parquet"
        if not path.exists():
            raise FileNotFoundError(
                f"{path} is missing: build the tracks (scripts/build_tracks.py)"
            )
        found = 0
        for batch in pq.ParquetFile(path).iter_batches(columns=["image_id", "data"]):
            for image_id, data in zip(
                batch.column(0).to_pylist(), batch.column(1).to_pylist(), strict=True
            ):
                index = ids.get(str(image_id))
                if index is not None:
                    found += 1
                    yield index, bytes(data)
        if found != len(ids):
            raise FileNotFoundError(f"{len(ids) - found} images of {dataset} are not in {path}")


def _metadata_bytes(table: Table, root: Path, wanted: Sequence[int]) -> Iterator[tuple[int, bytes]]:
    by_dataset: dict[str, list[int]] = collections.defaultdict(list)
    for i in wanted:
        by_dataset[str(table.locations[i][0])].append(i)
    for dataset, indices in sorted(by_dataset.items()):
        rows: list[dict[str, Any]] = [
            {
                "container": table.locations[i][1],
                "member": table.locations[i][2],
                "row": table.locations[i][3],
            }
            for i in indices
        ]
        for i, data in zip(indices, mf.read_images(root / "raw" / dataset, rows), strict=True):
            if data is None:
                raise FileNotFoundError(f"image {table.image_id[i]} of {dataset} is missing")
            yield i, data


def image_bytes(
    table: Table, wanted: Sequence[int], root: Path | None = None
) -> Iterator[tuple[int, bytes]]:
    """``(index, bytes)`` of the wanted images of ``table``, each checked against its SHA-256."""
    base = root if root is not None else data_root()
    reader = _metadata_bytes if table.track == "metadata" else _pixel_bytes
    for i, data in reader(table, base, wanted):
        if hashlib.sha256(data).hexdigest() != table.sha256[i]:
            raise ValueError(f"image {table.image_id[i]}: bytes do not match the manifest SHA-256")
        yield i, data


def run_one(detector: Pass, data: bytes) -> PassResult:
    """One image through one pass; an undecodable file becomes an abstention."""
    try:
        image = load_image(data)
    except ImageLoadError as exc:
        return detector.meta.abstain(f"load error: {exc}"[:300])
    start = time.perf_counter()
    result = detector.run(image)
    if result.runtime_ms == 0.0:
        elapsed = (time.perf_counter() - start) * 1000
        result = PassResult(
            pass_id=result.pass_id,
            version=result.version,
            family=result.family,
            score=result.score,
            abstain_reason=result.abstain_reason,
            evidence=result.evidence,
            runtime_ms=elapsed,
        )
    return result


def score_pass(
    detector: Pass,
    table: Table,
    cache: ScoreCache,
    *,
    variant: str = "",
    root: Path | None = None,
    progress: Callable[[int, int], None] | None = None,
) -> list[PassResult]:
    """The pass's result for every image of ``table``, in table order; misses are run and cached."""
    meta = detector.meta
    prep = preprocessing_id(variant)
    cached = cache.get(meta.id, meta.version, prep, table.sha256)
    results: list[PassResult | None] = [cached.get(sha) for sha in table.sha256]
    missing = [i for i, r in enumerate(results) if r is None]
    pending: list[tuple[str, PassResult]] = []
    for done, (i, data) in enumerate(image_bytes(table, missing, root), start=1):
        result = run_one(detector, data)
        if result.pass_id != meta.id or result.version != meta.version:
            raise ValueError(f"{meta.id}: result carries {result.pass_id} {result.version}")
        results[i] = result
        pending.append((table.sha256[i], result))
        if len(pending) >= WRITE_EVERY:
            cache.put(prep, pending)
            pending = []
        if progress is not None:
            progress(done, len(missing))
    cache.put(prep, pending)
    out = [r for r in results if r is not None]
    if len(out) != table.n:
        raise RuntimeError("some images were neither cached nor scored")
    return out


def report_scores(
    table: Table, results: Sequence[PassResult], abstain_as: float | None = None
) -> tuple[dict[str, float], Mapping[str, int]]:
    """Scores for :func:`mpaid.eval.runner.evaluate`, and abstentions counted by reason.

    An abstention is an error unless ``abstain_as`` says which score stands in for it; the
    count goes into the report either way.
    """
    scores: dict[str, float] = {}
    reasons: collections.Counter[str] = collections.Counter()
    for image_id, r in zip(table.image_id, results, strict=True):
        if r.score is None:
            reasons[str(r.abstain_reason).split(":")[0]] += 1
            if abstain_as is None:
                continue
            scores[image_id] = abstain_as
        else:
            scores[image_id] = r.score
    if reasons and abstain_as is None:
        raise ValueError(
            f"{sum(reasons.values()):,} abstentions ({dict(reasons)}): pass abstain_as to score"
            " them, and say so in the report"
        )
    return scores, dict(reasons)
