"""Tests for mpaid.data.dedupe. Images are generated in code."""

from __future__ import annotations

import importlib
import io
import itertools
import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.data import dedupe as dd
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent


def _photo(seed: int, size: tuple[int, int] = (320, 240)) -> Image.Image:
    rng = np.random.default_rng(seed)
    base = rng.integers(0, 256, (6, 8, 3), dtype=np.uint8)
    return Image.fromarray(base).resize(size, Image.Resampling.BICUBIC)


def _bytes(im: Image.Image, fmt: str = "PNG", **kw: Any) -> bytes:
    buffer = io.BytesIO()
    im.save(buffer, format=fmt, **kw)
    return buffer.getvalue()


def _brute(hashes: list[int], k: int) -> list[tuple[int, int, int]]:
    return [
        (a, b, mf.hamming(hashes[a], hashes[b]))
        for a, b in itertools.combinations(range(len(hashes)), 2)
        if mf.hamming(hashes[a], hashes[b]) <= k
    ]


@pytest.mark.parametrize("k", [0, 3, 8, 10])
def test_near_pairs_finds_exactly_the_pairs_a_brute_force_finds(k: int) -> None:
    rng = np.random.default_rng(k)
    hashes = [int(v) for v in rng.integers(0, 2**63, 400, dtype=np.uint64)]
    hashes += [hashes[0] ^ 0b101, hashes[1] ^ (0xFF << 40), hashes[2], hashes[3] ^ (1 << 63)]
    i, j, d = dd.near_pairs(hashes, k)
    assert list(zip(i.tolist(), j.tolist(), d.tolist(), strict=True)) == _brute(hashes, k)


def test_near_pairs_handles_large_buckets_and_empty_input() -> None:
    hashes = [7] * 3000  # one bucket bigger than a comparison block
    i, _j, d = dd.near_pairs(hashes, 2)
    assert len(i) == 3000 * 2999 // 2
    assert int(d.max()) == 0
    empty = dd.near_pairs([], 4)
    assert all(len(a) == 0 for a in empty)
    with pytest.raises(ValueError, match="max_distance"):
        dd.near_pairs([1, 2], 64)


def test_components_label_each_node_with_its_smallest_member() -> None:
    comp = dd.components(7, [(5, 1), (1, 3), (6, 4)])
    assert comp.tolist() == [0, 1, 2, 1, 4, 1, 4]


def test_uniform_hashes_are_recognised() -> None:
    assert dd.is_uniform(0)
    assert dd.is_uniform(1 << 63)
    assert not dd.is_uniform((1 << 32) - 1)
    flat = mf.image_facts(_bytes(Image.new("RGB", (64, 64), (200, 30, 30)))).phash
    assert flat is not None
    assert dd.is_uniform(flat)


def test_re_encoded_copies_are_confirmed_and_different_images_are_not() -> None:
    original = dd.signature(_bytes(_photo(1)))
    jpeg = dd.signature(_bytes(_photo(1), "JPEG", quality=70))
    smaller = dd.signature(_bytes(_photo(1, (160, 120))))
    other = dd.signature(_bytes(_photo(2)))
    assert original.shape == (dd.SIGNATURE_BYTES,)
    sigs = np.stack([original, jpeg, smaller, other])
    i = np.array([0, 0, 0], dtype=np.int64)
    j = np.array([1, 2, 3], dtype=np.int64)
    corr, color = dd.similarities(sigs, i, j)
    assert dd.confirmed(corr, color).tolist() == [True, True, False]
    for n in range(3):
        single = dd.similarity(sigs[i[n]], sigs[j[n]])
        assert single == pytest.approx((corr[n], color[n]))


def test_a_flat_or_undecodable_signature_matches_nothing() -> None:
    flat = dd.signature(_bytes(Image.new("L", (50, 50), 128)))
    broken = dd.signature(b"not an image")
    assert not broken.any()
    assert dd.similarity(flat, flat)[0] == 0.0
    assert dd.similarity(broken, dd.signature(_bytes(_photo(3))))[0] == 0.0


def test_sixteen_bit_images_get_a_signature() -> None:
    ramp = (np.arange(64 * 64, dtype=np.uint16).reshape(64, 64) * 16).astype(np.uint16)
    sig = dd.signature(_bytes(Image.fromarray(ramp)))
    assert sig[: dd.GRAY * dd.GRAY].std() > 10


def test_the_committed_dedupe_result_matches_the_committed_manifests() -> None:
    path = REPO / "manifests" / "dedupe.parquet"
    if not path.exists():
        pytest.skip("no dedupe result committed")
    meta = mf.manifest_metadata(path)
    digests = json.loads(meta["manifests"])
    on_disk = {
        p.stem: mf.sha256_file(p)
        for p in (REPO / "manifests").glob("*.parquet")
        if p.stem not in mf.NOT_DATASETS
    }
    assert digests == on_disk, "manifests changed: rerun `scripts/dedupe.py run`"
    thresholds = json.loads(meta["thresholds"])
    assert thresholds == {
        "max_phash_distance": dd.MAX_PHASH_DISTANCE,
        "min_correlation": dd.MIN_CORRELATION,
        "max_color_distance": dd.MAX_COLOR_DISTANCE,
    }
    pq = importlib.import_module("pyarrow.parquet")
    rows: list[dict[str, Any]] = pq.read_table(
        path, columns=["image_id", "keep", "reason", "cluster_size"]
    ).to_pylist()
    for row in rows:
        assert row["keep"] == (row["reason"] is None)
        assert row["cluster_size"] >= 1
        assert row["keep"] or row["reason"] in {"exact-copy", "uniform"}
