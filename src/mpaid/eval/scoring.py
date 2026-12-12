"""Run a pass over the images of an evaluation table, through the score cache.

The table (:mod:`mpaid.eval.slices`) knows the SHA-256 of the bytes each image has on its
track, so cached results are found without reading any image. Only the misses are read:
pixels-only tracks from ``$MPAID_DATA_ROOT/derived/<track>/<split>/<dataset>.parquet``, the
with-metadata track from the raw downloads (``mpaid.data.manifest.iter_images``). Every file read
is checked against its expected SHA-256 before a pass sees it.

An image the loader cannot decode (``mpaid.image.ImageLoadError``, for example a 16-bit TIFF on
the with-metadata track) becomes an abstention with the reason ``load error: ...``; a report
then needs an explicit policy for abstentions (:func:`report_scores`).

:func:`fuse` evaluates a fusion from its components' cached results, without running any pass.
:func:`cached_results` reads an older version of a pass or fusion, which the current code can no
longer run, from the cache alone; :func:`write_scores` writes the ``image_id``/``score`` parquet that
the merge gate reads (``scripts/gate.py``).
"""

from __future__ import annotations

import collections
import dataclasses
import hashlib
import time
from collections.abc import Callable, Iterator, Mapping, Sequence
from pathlib import Path
from typing import Any, Final

from mpaid.cache.store import ScoreCache, preprocessing_id
from mpaid.data import manifest as mf
from mpaid.eval.slices import Table
from mpaid.fusion.base import Fusion, verdict_of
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
        # One image at a time: some datasets hold hundreds of originals of over 50 MB each.
        for position, data in mf.iter_images(root / "raw" / dataset, rows):
            i = indices[position]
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


def fuse(
    fusion: Fusion,
    table: Table,
    cache: ScoreCache,
    *,
    variant: str = "",
    progress: Callable[[int, int], None] | None = None,
) -> list[PassResult]:
    """The fusion's result for every image of ``table``, in table order, from cached pass results.

    No pass is run: every component's result must already be in the cache, at the version and
    variant the fusion pins (score it with ``scripts/run_eval.py --pass ID`` first). The fused
    results are cached too, under the fusion's id and version and ``variant``, so that an older
    fusion version can be read back as the baseline side of a gate run. A fused result's runtime
    is its components' runtimes plus the fusion's own.
    """
    meta = fusion.meta
    prep = preprocessing_id(variant)
    cached = cache.get(meta.id, meta.version, prep, table.sha256)
    results: list[PassResult | None] = [cached.get(sha) for sha in table.sha256]
    missing = [i for i, r in enumerate(results) if r is None]
    if not missing:
        return [r for r in results if r is not None]
    shas = [table.sha256[i] for i in missing]
    inputs: dict[str, dict[str, PassResult]] = {}
    for c in meta.components:
        found = cache.get(c.pass_id, c.version, preprocessing_id(c.variant), shas)
        absent = sum(1 for sha in shas if sha not in found)
        if absent:
            raise LookupError(
                f"{meta.id}: component {c.pass_id} version {c.version} (variant {c.variant!r})"
                f" has no cached result for {absent:,} of {len(shas):,} images of"
                f" {table.split}-{table.track}: score it first (scripts/run_eval.py --pass"
                f" {c.pass_id} --split {table.split} --track {table.track})"
            )
        inputs[c.pass_id] = found
    pending: list[tuple[str, PassResult]] = []
    for done, (i, sha) in enumerate(zip(missing, shas, strict=True), start=1):
        parts = {pass_id: found[sha] for pass_id, found in inputs.items()}
        start = time.perf_counter()
        result = fusion.fuse(parts)
        own = (
            (time.perf_counter() - start) * 1000 if result.runtime_ms == 0.0 else result.runtime_ms
        )
        if result.pass_id != meta.id or result.version != meta.version:
            raise ValueError(f"{meta.id}: result carries {result.pass_id} {result.version}")
        verdict_of(result)  # every fused result carries a valid verdict
        result = dataclasses.replace(
            result, runtime_ms=own + sum(r.runtime_ms for r in parts.values())
        )
        results[i] = result
        pending.append((sha, result))
        if len(pending) >= WRITE_EVERY:
            cache.put(prep, pending)
            pending = []
        if progress is not None:
            progress(done, len(missing))
    cache.put(prep, pending)
    return [r for r in results if r is not None]


def verdicts(table: Table, results: Sequence[PassResult]) -> dict[str, str]:
    """The verdict of every fused result, by image id, for :func:`mpaid.eval.runner.evaluate`."""
    return {
        image_id: verdict_of(r).value for image_id, r in zip(table.image_id, results, strict=True)
    }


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


def cached_results(
    pass_id: str, version: str, table: Table, cache: ScoreCache, *, variant: str = ""
) -> list[PassResult]:
    """The cached results of one pass version for every image of ``table``, in table order.

    Nothing is run, so this serves a version the current code no longer is (the baseline side
    of a gate run); a single missing image is an error.
    """
    cached = cache.get(pass_id, version, preprocessing_id(variant), table.sha256)
    missing = sum(1 for sha in table.sha256 if sha not in cached)
    if missing:
        raise LookupError(
            f"{pass_id} version {version} (variant {variant!r}) has no cached result for"
            f" {missing:,} of {table.n:,} images of {table.split}-{table.track}: only the"
            " current version of a pass can be run, so score the rest from a checkout where"
            f" {pass_id} is at version {version}"
        )
    return [cached[sha] for sha in table.sha256]


def write_scores(
    path: Path,
    table: Table,
    scores: Mapping[str, float],
    metadata: Mapping[str, str] | None = None,
) -> Path:
    """Write ``image_id`` and ``score`` for every image of ``table``, in table order.

    ``scores`` comes from :func:`report_scores` (abstentions already replaced); ``metadata``
    goes into the Parquet schema, under ``mpaid.<key>``. The file is replaced atomically.
    """
    missing = [image_id for image_id in table.image_id if image_id not in scores]
    if missing:
        raise ValueError(f"{len(missing):,} images have no score, for example {missing[0]}")
    pa, pq = mf.arrow()
    data = pa.table(
        {
            "image_id": pa.array(table.image_id, type=pa.string()),
            "score": pa.array([float(scores[i]) for i in table.image_id], type=pa.float64()),
        }
    )
    info = {"split": table.split, "track": table.track, **(metadata or {})}
    data = data.replace_schema_metadata({f"mpaid.{k}": str(v) for k, v in info.items()})
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(path.name + ".partial")
    pq.write_table(data, partial)
    partial.replace(path)
    return path
