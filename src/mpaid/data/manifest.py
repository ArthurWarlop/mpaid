"""Dataset manifests: one Parquet row per image (docs/PLAN.md section 4.2).

A manifest says where each image lives in ``<data root>/raw/<dataset id>/`` (a file, a member of
a zip or tar archive, or a row of a Parquet or Arrow file), what it is (label, generator, real
source, hard-negative category) and what its bytes are (SHA-256, size, format, pixel size, bit
depth and a 64-bit perceptual hash for deduplication). Splits are assigned separately
(``mpaid.data.splits``, ``manifests/splits.parquet``); nothing here decides them.

Images are read from the archives as published and never written anywhere. Their bytes are
untrusted: Pillow keeps its decompression-bomb limit, and a file that cannot be decoded is still
listed, with its SHA-256 and the error, instead of being skipped silently.
"""

from __future__ import annotations

import hashlib
import importlib
import io
import json
import tarfile
import zipfile
from collections import deque
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from concurrent.futures import Future, ProcessPoolExecutor
from dataclasses import asdict, dataclass, field
from functools import cache
from pathlib import Path
from typing import Any, Final, Literal, TypeVar

import numpy as np
from numpy.typing import NDArray
from PIL import Image, UnidentifiedImageError

Label = Literal["real", "fake"]
LABELS: Final = ("real", "fake")

HARD_NEGATIVES: Final = frozenset(
    {
        "computational-photo",
        "retouched-photo",
        "human-art",
        "render",
        "screenshot",
        "scanned-document",
        "phone-photo",
    }
)
"""Hard-negative categories (docs/PLAN.md section 4.6): real images easy to mistake for AI."""

NOT_DATASETS: Final = frozenset({"dedupe", "faces", "splits", "tracks"})
"""Files in ``manifests/`` that are not a dataset's manifest (dedupe, face-filter and split results)."""

PHASH_SIZE: Final = 32
_PHASH_LOW: Final = 8
_DRAFT_SIZE: Final = (256, 256)
HIGH_BIT_MODES: Final = frozenset({"I;16", "I;16B", "I;16L", "I;16N", "I", "F"})
DECODE_ERRORS: Final = (
    UnidentifiedImageError,
    Image.DecompressionBombError,
    OSError,
    EOFError,
    SyntaxError,
    ValueError,
)


def arrow() -> tuple[Any, Any]:
    """``pyarrow`` and ``pyarrow.parquet``, imported on first use (they ship no type stubs)."""
    return importlib.import_module("pyarrow"), importlib.import_module("pyarrow.parquet")


T = TypeVar("T")
R = TypeVar("R")


@dataclass(frozen=True)
class Entry:
    """What a dataset says about one image, and where the image is."""

    dataset: str
    container: str
    """Path of the file that holds the image, relative to ``raw/<dataset>/``."""
    label: Label
    member: str | None = None
    """Member name inside a zip or tar ``container``."""
    row: int | None = None
    """Row index inside a Parquet or Arrow ``container``."""
    generator: str | None = None
    """Canonical generator slug (fakes only), such as ``"nano-banana-pro"``."""
    generator_raw: str | None = None
    """The generator name exactly as the dataset gives it."""
    source: str | None = None
    """Where a real image comes from (``"imagenet"``, ``"laion"``, ...), or a fake's dataset."""
    hard_negative: str | None = None
    """A category from :data:`HARD_NEGATIVES`, for real images that are hard negatives."""
    prompt_key: str | None = None
    """:func:`prompt_key` of the prompt, so same-prompt siblings can be kept in one split."""
    attrs: Mapping[str, Any] = field(default_factory=dict[str, Any])
    """Other dataset fields worth keeping (JSON-serializable)."""

    def __post_init__(self) -> None:
        if self.label not in LABELS:
            raise ValueError(f"label must be 'real' or 'fake', not {self.label!r}")
        if self.hard_negative is not None and self.hard_negative not in HARD_NEGATIVES:
            raise ValueError(f"unknown hard-negative category {self.hard_negative!r}")
        if self.hard_negative is not None and self.label != "real":
            raise ValueError("hard negatives are real images")
        if self.member is not None and self.row is not None:
            raise ValueError("an image is either an archive member or a table row, not both")


@dataclass(frozen=True)
class ImageFacts:
    """What the bytes of one image are."""

    sha256: str
    bytes: int
    format: str | None = None
    mode: str | None = None
    width: int | None = None
    height: int | None = None
    bit_depth: int | None = None
    n_frames: int | None = None
    phash: int | None = None
    error: str | None = None


def prompt_key(text: str) -> str:
    """A short, stable key for a prompt: whitespace and case do not matter."""
    normalized = " ".join(text.lower().split())
    return hashlib.sha256(normalized.encode()).hexdigest()[:16]


def select(names: Iterable[str], k: int, salt: str) -> list[str]:
    """``k`` of ``names``, chosen by the SHA-256 of ``"<salt>:<name>"``: stable on any machine."""
    unique = sorted(set(names))
    ranked = sorted(unique, key=lambda n: hashlib.sha256(f"{salt}:{n}".encode()).digest())
    return sorted(ranked[:k])


@cache
def _dct_matrix(n: int) -> NDArray[np.float64]:
    k = np.arange(n)[:, None]
    i = np.arange(n)[None, :]
    return np.cos(np.pi * k * (2 * i + 1) / (2 * n))


def phash(gray: NDArray[Any]) -> int:
    """The 64-bit DCT perceptual hash of a 32x32 grayscale array (``imagehash.phash`` layout).

    Bit 63 is the top-left coefficient; a bit is set where the coefficient is above the median
    of the 8x8 lowest frequencies. Coefficients are rounded to 1e-6 first, so a flat image hashes
    the same on every machine.
    """
    if gray.shape != (PHASH_SIZE, PHASH_SIZE):
        raise ValueError(f"phash needs a {PHASH_SIZE}x{PHASH_SIZE} array, got {gray.shape}")
    c = _dct_matrix(PHASH_SIZE)
    low = (c @ gray.astype(np.float64) @ c.T)[:_PHASH_LOW, :_PHASH_LOW]
    low = np.round(low, 6)  # flat regions give exact zeros, not floating-point noise
    bits = (low > np.median(low)).flatten()
    value = 0
    for bit in bits:
        value = (value << 1) | int(bit)
    return value


def hamming(a: int, b: int) -> int:
    """Number of differing bits between two hashes."""
    return (a ^ b).bit_count()


def _bit_depth(im: Image.Image, data: bytes) -> int:
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) > 24:
        return int(data[24])
    if im.format == "TIFF":
        tag = getattr(im, "tag_v2", {}).get(258)
        if isinstance(tag, tuple | list):
            return int(max(tag))  # type: ignore[arg-type]
        if isinstance(tag, int):
            return tag
    if im.mode in HIGH_BIT_MODES:
        return 32 if im.mode in {"I", "F"} else 16
    return int(getattr(im, "bits", 8))


def gray_image(im: Image.Image) -> Image.Image:
    """8-bit grayscale; high-bit-depth images are scaled by their maximum."""
    if im.mode in HIGH_BIT_MODES:
        values = np.asarray(im, dtype=np.float64)
        top = float(values.max()) or 1.0
        scaled: NDArray[np.float64] = values * (255.0 / top)
        return Image.fromarray(np.maximum(np.minimum(scaled, 255.0), 0.0).astype(np.uint8))
    if im.mode in {"P", "PA"}:
        im = im.convert("RGBA")
    return im.convert("L")


def rgb_image(im: Image.Image) -> Image.Image:
    """8-bit RGB of an image Pillow can convert (palettes go through RGBA first)."""
    if im.mode in {"P", "PA"}:
        im = im.convert("RGBA")
    return im.convert("RGB")


def image_facts(data: bytes) -> ImageFacts:
    """SHA-256, size, format, pixel size, bit depth and perceptual hash of an encoded image."""
    sha = hashlib.sha256(data).hexdigest()
    try:
        with Image.open(io.BytesIO(data)) as im:
            fmt, mode = im.format, im.mode
            width, height = im.size
            n_frames = int(getattr(im, "n_frames", 1))
            depth = _bit_depth(im, data)
            if fmt == "JPEG":
                im.draft("L", _DRAFT_SIZE)
            small = gray_image(im).resize((PHASH_SIZE, PHASH_SIZE), Image.Resampling.LANCZOS)
            value = phash(np.asarray(small))
    except DECODE_ERRORS as exc:
        return ImageFacts(sha256=sha, bytes=len(data), error=f"{type(exc).__name__}: {exc}"[:300])
    return ImageFacts(
        sha256=sha,
        bytes=len(data),
        format=fmt,
        mode=mode,
        width=int(width),
        height=int(height),
        bit_depth=depth,
        n_frames=n_frames,
        phash=value,
    )


# --- Reading images from containers -------------------------------------------------------------


def iter_zip(path: Path, keep: Callable[[str], bool] | None = None) -> Iterator[tuple[str, bytes]]:
    """``(member, bytes)`` for every file member of a zip, in archive order."""
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir() or (keep is not None and not keep(info.filename)):
                continue
            yield info.filename, archive.read(info)


def zip_names(path: Path) -> list[str]:
    """The file members of a zip."""
    with zipfile.ZipFile(path) as archive:
        return [i.filename for i in archive.infolist() if not i.is_dir()]


def iter_tar(path: Path, keep: Callable[[str], bool] | None = None) -> Iterator[tuple[str, bytes]]:
    """``(member, bytes)`` for every regular file of a (compressed) tar, read as a stream."""
    with tarfile.open(path, mode="r|*") as archive:
        for info in archive:
            if not info.isfile() or (keep is not None and not keep(info.name)):
                continue
            handle = archive.extractfile(info)
            if handle is not None:
                yield info.name, handle.read()


def tar_names(path: Path) -> list[str]:
    """The regular files of a (compressed) tar, read as a stream without their data."""
    with tarfile.open(path, mode="r|*") as archive:
        return [info.name for info in archive if info.isfile()]


def table_rows(path: Path) -> int:
    """Rows of a Parquet file, from its footer."""
    _pa, pq = arrow()
    return int(pq.read_metadata(path).num_rows)


def table_column(path: Path, column: str) -> list[str]:
    """One column of a Parquet file, as strings."""
    _pa, pq = arrow()
    return [str(v) for v in pq.read_table(path, columns=[column]).column(column).to_pylist()]


def _image_bytes(value: object) -> bytes | None:
    if isinstance(value, bytes):
        return value
    if isinstance(value, dict):
        inner = value.get("bytes")  # type: ignore[union-attr]
        return inner if isinstance(inner, bytes) else None
    return None


def iter_table(
    path: Path,
    image_column: str,
    columns: Sequence[str] = (),
    keep: Callable[[Mapping[str, Any]], bool] | None = None,
) -> Iterator[tuple[int, dict[str, Any], bytes | None]]:
    """``(row index, other columns, image bytes)`` for each row of a Parquet or Arrow file.

    ``keep`` sees the other columns and can skip a row before its image is read. Arrow files are
    Hugging Face ``save_to_disk`` IPC streams.
    """
    pa, pq = arrow()

    def batches() -> Iterator[Any]:
        if path.suffix == ".arrow":
            with pa.memory_map(str(path)) as source:
                yield from pa.ipc.open_stream(source)
        else:
            parquet = pq.ParquetFile(path)
            for group in range(parquet.num_row_groups):
                yield from parquet.read_row_group(group).to_batches()

    index = 0
    for batch in batches():
        meta = batch.select(list(columns)).to_pylist() if columns else [{}] * batch.num_rows
        images = batch.column(image_column)
        for i, row in enumerate(meta):
            if keep is None or keep(row):
                yield index + i, row, _image_bytes(images[i].as_py())
        index += batch.num_rows


def _image_column(schema: Any) -> str:
    """The first column of a table schema that holds encoded images (binary or {bytes, path})."""
    pa, _pq = arrow()
    for f in schema:
        kind = f.type
        if pa.types.is_binary(kind) or pa.types.is_large_binary(kind):
            return str(f.name)
        if pa.types.is_struct(kind) and kind.get_field_index("bytes") >= 0:
            return str(f.name)
    raise ValueError("no image column in table")


def _table_rows(path: Path, wanted: set[int]) -> Iterator[tuple[int, bytes | None]]:
    """``(row, image bytes)`` of the wanted rows of a Parquet or Arrow file, in file order, one
    row group or batch in memory at a time."""
    pa, pq = arrow()
    rows = sorted(wanted)
    if path.suffix == ".arrow":
        offset = 0
        with pa.memory_map(str(path)) as source:
            reader = pa.ipc.open_stream(source)
            column = _image_column(reader.schema)
            for batch in reader:
                images = batch.column(column)
                for row in rows:
                    if offset <= row < offset + batch.num_rows:
                        yield row, _image_bytes(images[row - offset].as_py())
                offset += batch.num_rows
        return
    parquet = pq.ParquetFile(path)
    column = _image_column(parquet.schema_arrow)
    start = 0
    for group in range(parquet.num_row_groups):
        size = int(parquet.metadata.row_group(group).num_rows)
        here = [r for r in rows if start <= r < start + size]
        if here:
            images = parquet.read_row_group(group, columns=[column]).column(column)
            for row in here:
                yield row, _image_bytes(images[row - start].as_py())
        start += size


def iter_images(
    root: Path, rows: Sequence[Mapping[str, Any]]
) -> Iterator[tuple[int, bytes | None]]:
    """``(index in rows, encoded bytes)`` of manifest ``rows`` of one dataset, read from ``root``
    (its raw dir) one image at a time.

    Rows are grouped by container, so each archive is opened once and a tar is read as one stream:
    the images come in the containers' order, not in that of ``rows``. The bytes are ``None`` where
    an image is missing.
    """
    by_container: dict[str, list[int]] = {}
    for index, row in enumerate(rows):
        by_container.setdefault(str(row["container"]), []).append(index)
    for container, indices in by_container.items():
        path = root / container
        first = rows[indices[0]]
        found: Iterator[tuple[int | str, bytes | None]]
        waiting: dict[int | str, list[int]] = {}
        if first["row"] is not None:
            for i in indices:
                waiting.setdefault(int(rows[i]["row"]), []).append(i)
            found = iter(_table_rows(path, {int(rows[i]["row"]) for i in indices}))
        elif first["member"] is not None:
            for i in indices:
                waiting.setdefault(str(rows[i]["member"]), []).append(i)
            members = frozenset(waiting)
            reader = iter_zip if zipfile.is_zipfile(path) else iter_tar
            found = iter(reader(path, keep=members.__contains__))
        else:
            waiting[""] = indices
            found = iter([("", path.read_bytes())] if path.is_file() else [])
        for key, data in found:
            for i in waiting.pop(key, ()):
                yield i, data
        for missing in waiting.values():
            for i in missing:
                yield i, None


def read_images(root: Path, rows: Sequence[Mapping[str, Any]]) -> list[bytes | None]:
    """:func:`iter_images` as a list in the order of ``rows``, with every image in memory: for a
    few rows at a time."""
    out: list[bytes | None] = [None] * len(rows)
    for index, data in iter_images(root, rows):
        out[index] = data
    return out


# --- Parallel hashing ---------------------------------------------------------------------------


def map_ordered(
    fn: Callable[[T], R], items: Iterable[T], *, workers: int, in_flight: int = 64
) -> Iterator[R]:
    """``map(fn, items)`` over a process pool, in order, with at most ``in_flight`` items queued.

    Unlike ``Pool.imap`` this never reads ``items`` far ahead, so gigabytes of image bytes are not
    buffered in memory. ``workers <= 1`` runs in this process.
    """
    if workers <= 1:
        yield from map(fn, items)
        return
    with ProcessPoolExecutor(max_workers=workers) as pool:
        pending: deque[Future[R]] = deque()
        for item in items:
            pending.append(pool.submit(fn, item))
            if len(pending) >= in_flight:
                yield pending.popleft().result()
        while pending:
            yield pending.popleft().result()


# --- Writing and reading manifests --------------------------------------------------------------


def _schema() -> Any:
    pa, _pq = arrow()
    return pa.schema(
        [
            ("image_id", pa.string()),
            ("dataset", pa.string()),
            ("container", pa.string()),
            ("member", pa.string()),
            ("row", pa.int64()),
            ("label", pa.string()),
            ("generator", pa.string()),
            ("generator_raw", pa.string()),
            ("source", pa.string()),
            ("hard_negative", pa.string()),
            ("prompt_key", pa.string()),
            ("bytes", pa.int64()),
            ("format", pa.string()),
            ("mode", pa.string()),
            ("width", pa.int32()),
            ("height", pa.int32()),
            ("bit_depth", pa.int16()),
            ("n_frames", pa.int32()),
            ("phash", pa.uint64()),
            ("error", pa.string()),
            ("attrs", pa.string()),
        ]
    )


COLUMNS: Final = (
    "image_id",
    "dataset",
    "container",
    "member",
    "row",
    "label",
    "generator",
    "generator_raw",
    "source",
    "hard_negative",
    "prompt_key",
    "bytes",
    "format",
    "mode",
    "width",
    "height",
    "bit_depth",
    "n_frames",
    "phash",
    "error",
    "attrs",
)


def record(entry: Entry, facts: ImageFacts) -> dict[str, Any]:
    """One manifest row."""
    row: dict[str, Any] = asdict(entry)
    row.update(asdict(facts))
    row["image_id"] = row.pop("sha256")
    row["attrs"] = json.dumps(dict(entry.attrs), sort_keys=True, ensure_ascii=True)
    return {name: row[name] for name in COLUMNS}


def sha256_file(path: Path) -> str:
    """Hex SHA-256 of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def write_manifest(
    rows: Iterable[Mapping[str, Any]], path: Path, metadata: Mapping[str, str] | None = None
) -> int:
    """Write rows as Parquet (zstd), sorted by location so rebuilds give identical files.

    ``metadata`` goes into the file's key-value metadata (for example the manifest version and
    the digest of the registry checksums the images were verified against).
    """
    pa, pq = arrow()
    ordered = sorted(
        rows,
        key=lambda r: (r["container"], r["member"] or "", -1 if r["row"] is None else r["row"]),
    )
    schema = _schema().with_metadata(dict(metadata or {}))
    table = pa.Table.from_pylist(ordered, schema=schema)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    pq.write_table(table, tmp, compression="zstd", compression_level=19, write_statistics=False)
    tmp.replace(path)
    return table.num_rows


def manifest_metadata(path: Path) -> dict[str, str]:
    """The key-value metadata :func:`write_manifest` stored."""
    _pa, pq = arrow()
    raw: dict[bytes, bytes] = pq.read_schema(path).metadata or {}
    return {k.decode(): v.decode() for k, v in raw.items()}


def read_manifest(path: Path) -> list[dict[str, Any]]:
    """The rows of a manifest, with ``attrs`` parsed back into a dict."""
    _pa, pq = arrow()
    rows: list[dict[str, Any]] = pq.read_table(path).to_pylist()
    for row in rows:
        row["attrs"] = json.loads(row["attrs"] or "{}")
    return rows
