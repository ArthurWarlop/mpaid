"""Tests for mpaid.data.manifest. Images and archives are generated in code."""

from __future__ import annotations

import hashlib
import importlib
import io
import tarfile
import zipfile
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.data import manifest as mf


def _picture(seed: int = 0, size: tuple[int, int] = (96, 64)) -> Image.Image:
    rng = np.random.default_rng(seed)
    base = rng.integers(0, 256, (8, 12, 3), dtype=np.uint8)
    return Image.fromarray(base).resize(size, Image.Resampling.BICUBIC)


def _encode(im: Image.Image, fmt: str, **kw: Any) -> bytes:
    buffer = io.BytesIO()
    im.save(buffer, format=fmt, **kw)
    return buffer.getvalue()


def test_image_facts_describe_the_bytes() -> None:
    data = _encode(_picture(), "PNG")
    facts = mf.image_facts(data)
    assert facts.sha256 == hashlib.sha256(data).hexdigest()
    assert (facts.format, facts.mode, facts.width, facts.height) == ("PNG", "RGB", 96, 64)
    assert (facts.bytes, facts.bit_depth, facts.n_frames, facts.error) == (len(data), 8, 1, None)
    assert facts.phash is not None
    assert 0 <= facts.phash < 2**64


def test_the_phash_survives_re_encoding_but_tells_images_apart() -> None:
    png = mf.image_facts(_encode(_picture(1, (320, 240)), "PNG")).phash
    jpeg = mf.image_facts(_encode(_picture(1, (320, 240)), "JPEG", quality=80)).phash
    smaller = mf.image_facts(_encode(_picture(1, (160, 120)), "PNG")).phash
    other = mf.image_facts(_encode(_picture(2, (320, 240)), "PNG")).phash
    assert png is not None
    assert jpeg is not None
    assert smaller is not None
    assert other is not None
    assert mf.hamming(png, jpeg) <= 4
    assert mf.hamming(png, smaller) <= 4
    assert mf.hamming(png, other) >= 16


def test_sixteen_bit_images_are_hashed_and_their_depth_recorded() -> None:
    ramp = (np.arange(64 * 64, dtype=np.uint16).reshape(64, 64) * 16).astype(np.uint16)
    facts = mf.image_facts(_encode(Image.fromarray(ramp), "PNG"))
    assert facts.error is None
    assert facts.bit_depth == 16
    assert facts.phash is not None


def test_undecodable_bytes_are_listed_with_their_error() -> None:
    facts = mf.image_facts(b"not an image")
    assert facts.sha256 == hashlib.sha256(b"not an image").hexdigest()
    assert facts.error is not None
    assert facts.phash is None
    assert mf.image_facts(b"").error is not None


def test_phash_needs_a_32x32_array() -> None:
    with pytest.raises(ValueError, match="32x32"):
        mf.phash(np.zeros((8, 8)))
    assert mf.phash(np.full((32, 32), 7.0)) == 1 << 63
    assert mf.phash(np.zeros((32, 32))) == 0


def test_entries_are_validated() -> None:
    with pytest.raises(ValueError, match="label"):
        mf.Entry(dataset="d", container="c", label="maybe")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="hard-negative"):
        mf.Entry(dataset="d", container="c", label="real", hard_negative="selfie")
    with pytest.raises(ValueError, match="real images"):
        mf.Entry(dataset="d", container="c", label="fake", hard_negative="render")
    with pytest.raises(ValueError, match="not both"):
        mf.Entry(dataset="d", container="c", label="real", member="m", row=1)


def test_selection_is_stable_and_depends_on_the_salt() -> None:
    names = [f"img_{i:04d}.jpg" for i in range(1000)]
    chosen = mf.select(names, 50, "set-a")
    assert len(chosen) == 50
    assert chosen == sorted(chosen)
    assert set(chosen) <= set(names)
    assert mf.select(reversed(names), 50, "set-a") == chosen
    assert mf.select(names, 50, "set-b") != chosen
    assert mf.select(names[:10], 50, "set-a") == names[:10]


def test_prompt_keys_ignore_case_and_spacing() -> None:
    assert mf.prompt_key("A photo of  a cat\n") == mf.prompt_key("a photo of a cat")
    assert mf.prompt_key("a photo of a cat") != mf.prompt_key("a photo of a dog")
    assert len(mf.prompt_key("x")) == 16


def test_zip_and_tar_members_are_read_in_order(tmp_path: Path) -> None:
    files = {"set/a.png": b"A" * 10, "set/b.jpg": b"B" * 20, "set/readme.txt": b"hi"}
    zpath = tmp_path / "x.zip"
    with zipfile.ZipFile(zpath, "w") as archive:
        archive.writestr("set/", b"")
        for name, data in files.items():
            archive.writestr(name, data)
    tpath = tmp_path / "x.tar.gz"
    with tarfile.open(tpath, "w:gz") as archive:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
    assert mf.zip_names(zpath) == list(files)
    assert mf.tar_names(tpath) == list(files)
    assert dict(mf.iter_zip(zpath)) == files
    images = {k: v for k, v in files.items() if not k.endswith(".txt")}
    assert dict(mf.iter_zip(zpath, keep=lambda n: not n.endswith(".txt"))) == images
    assert dict(mf.iter_tar(tpath, keep=lambda n: not n.endswith(".txt"))) == images


def test_table_rows_come_with_their_index_and_image_bytes(tmp_path: Path) -> None:
    pa = importlib.import_module("pyarrow")
    pq = importlib.import_module("pyarrow.parquet")
    table = pa.table(
        {
            "label": ["real", "fake", "fake"],
            "image": [{"bytes": b"r", "path": "r.png"}, {"bytes": b"f1"}, {"bytes": b"f2"}],
        }
    )
    path = tmp_path / "t.parquet"
    pq.write_table(table, path, row_group_size=2)
    rows = list(mf.iter_table(path, "image", ["label"], keep=lambda m: m["label"] == "fake"))
    assert rows == [(1, {"label": "fake"}, b"f1"), (2, {"label": "fake"}, b"f2")]
    assert mf.table_column(path, "label") == ["real", "fake", "fake"]

    arrow = tmp_path / "t.arrow"
    plain = pa.table({"image": [b"x", b"y"], "label": [0, 1]})
    with pa.OSFile(str(arrow), "wb") as sink, pa.ipc.new_stream(sink, plain.schema) as writer:
        writer.write_table(plain)
    assert list(mf.iter_table(arrow, "image", ["label"])) == [
        (0, {"label": 0}, b"x"),
        (1, {"label": 1}, b"y"),
    ]


def test_map_ordered_keeps_the_order_with_a_process_pool() -> None:
    values = [-5, 3, -1, 8, -2, 0, 7]
    assert list(mf.map_ordered(abs, values, workers=2, in_flight=3)) == [abs(v) for v in values]
    assert list(mf.map_ordered(abs, values, workers=1)) == [abs(v) for v in values]


def test_manifests_round_trip_sorted_with_metadata(tmp_path: Path) -> None:
    data = _encode(_picture(), "PNG")
    facts = mf.image_facts(data)
    entries = [
        mf.Entry(dataset="d", container="b.zip", member="z.png", label="fake", generator="g"),
        mf.Entry(dataset="d", container="a.parquet", row=10, label="real", source="s"),
        mf.Entry(
            dataset="d",
            container="a.parquet",
            row=2,
            label="real",
            hard_negative="render",
            attrs={"scene": "ai_001", "n": 3},
        ),
    ]
    rows = [mf.record(e, facts) for e in entries]
    assert list(rows[0]) == list(mf.COLUMNS)
    path = tmp_path / "m" / "d.parquet"
    assert mf.write_manifest(rows, path, metadata={"dataset": "d"}) == 3
    back = mf.read_manifest(path)
    assert [(r["container"], r["row"], r["member"]) for r in back] == [
        ("a.parquet", 2, None),
        ("a.parquet", 10, None),
        ("b.zip", None, "z.png"),
    ]
    assert back[0]["attrs"] == {"n": 3, "scene": "ai_001"}
    assert back[0]["image_id"] == facts.sha256
    assert back[0]["phash"] == facts.phash
    assert mf.manifest_metadata(path) == {"dataset": "d"}
    assert mf.sha256_file(path) == hashlib.sha256(path.read_bytes()).hexdigest()
    first = path.read_bytes()
    mf.write_manifest(reversed(rows), path, metadata={"dataset": "d"})
    assert path.read_bytes() == first


REPO = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize(
    "path",
    sorted(p for p in (REPO / "manifests").glob("*.parquet") if p.stem not in mf.NOT_DATASETS),
    ids=lambda p: p.stem,
)
def test_committed_manifests_are_consistent(path: Path) -> None:
    """Each manifest names its dataset, matches the pinned checksums and has valid rows."""
    meta = mf.manifest_metadata(path)
    assert meta["dataset"] == path.stem
    assert meta["mpaid_manifest_version"] == "1"
    checksums = REPO / "registry" / "checksums" / f"{path.stem}.sha256"
    assert meta["registry_checksums"] == mf.sha256_file(checksums)
    pq = importlib.import_module("pyarrow.parquet")
    table = pq.read_table(path)
    assert tuple(table.column_names) == mf.COLUMNS
    rows: list[dict[str, Any]] = table.select(
        ["image_id", "dataset", "label", "generator", "hard_negative"]
    ).to_pylist()
    assert rows
    for row in rows:
        assert len(row["image_id"]) == 64
        assert row["dataset"] == path.stem
        assert row["label"] in mf.LABELS
        assert row["hard_negative"] is None or row["hard_negative"] in mf.HARD_NEGATIVES
        assert row["generator"] is None or row["label"] == "fake"


def test_read_images_gets_bytes_back_from_every_kind_of_container(tmp_path: Path) -> None:
    pa = importlib.import_module("pyarrow")
    pq = importlib.import_module("pyarrow.parquet")
    (tmp_path / "dir").mkdir()
    (tmp_path / "dir" / "a.jpg").write_bytes(b"file-a")
    with zipfile.ZipFile(tmp_path / "z.zip", "w") as archive:
        archive.writestr("x/1.png", b"zip-1")
        archive.writestr("x/2.png", b"zip-2")
    with tarfile.open(tmp_path / "t.tar.gz", "w:gz") as archive:
        for name, data in {"y/1.png": b"tar-1", "y/2.png": b"tar-2"}.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
    table = pa.table({"id": [0, 1, 2], "image": [{"bytes": b"pq-0"}, {"bytes": b"pq-1"}, None]})
    pq.write_table(table, tmp_path / "p.parquet", row_group_size=1)
    plain = pa.table({"image": [b"ar-0", b"ar-1"]})
    with (
        pa.OSFile(str(tmp_path / "a.arrow"), "wb") as sink,
        pa.ipc.new_stream(sink, plain.schema) as writer,
    ):
        writer.write_table(plain)

    def loc(container: str, member: str | None = None, row: int | None = None) -> dict[str, Any]:
        return {"container": container, "member": member, "row": row}

    rows = [
        loc("z.zip", member="x/2.png"),
        loc("p.parquet", row=1),
        loc("dir/a.jpg"),
        loc("t.tar.gz", member="y/2.png"),
        loc("a.arrow", row=0),
        loc("p.parquet", row=2),
        loc("z.zip", member="x/missing.png"),
    ]
    assert mf.read_images(tmp_path, rows) == [
        b"zip-2",
        b"pq-1",
        b"file-a",
        b"tar-2",
        b"ar-0",
        None,
        None,
    ]


def test_iter_images_reads_one_image_at_a_time(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    with zipfile.ZipFile(tmp_path / "z.zip", "w") as archive:
        for n in range(3):
            archive.writestr(f"{n}.png", f"zip-{n}".encode())
    rows = [{"container": "z.zip", "member": f"{n}.png", "row": None} for n in (2, 0, 0, 1)]
    read: list[str] = []
    original = zipfile.ZipFile.read

    def spy(self: zipfile.ZipFile, name: zipfile.ZipInfo, pwd: bytes | None = None) -> bytes:
        read.append(name.filename)
        return original(self, name, pwd)

    monkeypatch.setattr(zipfile.ZipFile, "read", spy)
    images = mf.iter_images(tmp_path, rows)
    assert read == []
    # In the archive's order, and once for each row that names the same member.
    assert [next(images), next(images)] == [(1, b"zip-0"), (2, b"zip-0")]
    assert read == ["0.png"]
    assert list(images) == [(3, b"zip-1"), (0, b"zip-2")]
