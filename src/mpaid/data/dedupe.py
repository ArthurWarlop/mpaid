"""Find exact and near-duplicate images across manifests (docs/PLAN.md section 4.3).

Exact duplicates share a SHA-256. Near duplicates have perceptual hashes (``manifest.phash``)
within a small Hamming distance. Pairs are found with multi-index hashing: split the 64 bits into
``max_distance + 1`` chunks; two hashes within ``max_distance`` bits agree on at least one whole
chunk (pigeonhole), so only hashes sharing a chunk value are compared.
"""

from __future__ import annotations

import io
import itertools
from collections.abc import Iterable, Iterator, Sequence
from typing import Final, TypeVar

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid.data import manifest as mf

ScalarT = TypeVar("ScalarT", bound=np.generic)

BITS: Final = 64
_BLOCK: Final = 2048
GRAY: Final = mf.PHASH_SIZE
COLOR: Final = 8
SIGNATURE_BYTES: Final = GRAY * GRAY + COLOR * COLOR * 3


MAX_PHASH_DISTANCE: Final = 10
"""Candidate pairs: perceptual hashes at most this many bits apart."""
MIN_CORRELATION: Final = 0.93
"""Confirmed pairs: grayscale thumbnails correlate at least this much ..."""
MAX_COLOR_DISTANCE: Final = 20.0
"""... and colour thumbnails differ by at most this much on average (0..255)."""


def is_uniform(phash: int) -> bool:
    """A hash without exactly 32 set bits comes from a (nearly) uniform image.

    The median split leaves half of the 64 coefficients above the median unless many are equal,
    which happens only when the image has almost no structure. Such hashes match unrelated images.
    """
    return phash.bit_count() != BITS // 2


def signature(data: bytes) -> NDArray[np.uint8]:
    """A pixel signature to confirm candidate pairs: 32x32 grayscale, then 8x8 RGB, as uint8.

    All zeros when the bytes cannot be decoded (:func:`similarity` treats a flat signature as
    matching nothing).
    """
    out = np.zeros(SIGNATURE_BYTES, dtype=np.uint8)
    try:
        with Image.open(io.BytesIO(data)) as im:
            if im.format == "JPEG":
                im.draft("RGB", (256, 256))
            gray = mf.gray_image(im)
            rgb = gray.convert("RGB") if im.mode in mf.HIGH_BIT_MODES else mf.rgb_image(im)
            small = gray.resize((GRAY, GRAY), Image.Resampling.LANCZOS)
            tiny = rgb.resize((COLOR, COLOR), Image.Resampling.BOX)
            out[: GRAY * GRAY] = np.asarray(small, dtype=np.uint8).reshape(-1)
            out[GRAY * GRAY :] = np.asarray(tiny, dtype=np.uint8).reshape(-1)
    except mf.DECODE_ERRORS:
        out[:] = 0
    return out


def similarities(
    signatures: NDArray[np.uint8], i: NDArray[np.int64], j: NDArray[np.int64]
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """:func:`similarity` for many pairs of rows of ``signatures`` at once."""
    corr = np.zeros(len(i), dtype=np.float64)
    color = np.zeros(len(i), dtype=np.float64)
    for start in range(0, len(i), 65536):
        a = signatures[i[start : start + 65536]].astype(np.float64)
        b = signatures[j[start : start + 65536]].astype(np.float64)
        ga = a[:, : GRAY * GRAY] - a[:, : GRAY * GRAY].mean(axis=1, keepdims=True)
        gb = b[:, : GRAY * GRAY] - b[:, : GRAY * GRAY].mean(axis=1, keepdims=True)
        norm = np.sqrt((ga * ga).sum(axis=1) * (gb * gb).sum(axis=1))
        dot = (ga * gb).sum(axis=1)
        ratio: NDArray[np.float64] = dot / np.maximum(norm, 1e-9)
        ratio[norm <= 1e-9] = 0.0  # a flat thumbnail matches nothing
        corr[start : start + 65536] = ratio
        diff = np.abs(a[:, GRAY * GRAY :] - b[:, GRAY * GRAY :])
        color[start : start + 65536] = diff.mean(axis=1)
    return corr, color


def confirmed(corr: NDArray[np.float64], color: NDArray[np.float64]) -> NDArray[np.bool_]:
    """Which candidate pairs are near duplicates."""
    return (corr >= MIN_CORRELATION) & (color <= MAX_COLOR_DISTANCE)


def similarity(a: NDArray[np.uint8], b: NDArray[np.uint8]) -> tuple[float, float]:
    """``(correlation, colour distance)`` of two signatures.

    Correlation is Pearson's r of the 32x32 grayscale thumbnails (0 when either is flat); colour
    distance is the mean absolute difference of the 8x8 RGB thumbnails, in 0..255.
    """
    ga = a[: GRAY * GRAY].astype(np.float64)
    gb = b[: GRAY * GRAY].astype(np.float64)
    ga -= ga.mean()
    gb -= gb.mean()
    norm = float(np.sqrt((ga * ga).sum() * (gb * gb).sum()))
    corr = float((ga * gb).sum()) / norm if norm > 1e-9 else 0.0
    ca = a[GRAY * GRAY :].astype(np.float64)
    cb = b[GRAY * GRAY :].astype(np.float64)
    return corr, float(np.abs(ca - cb).mean())


def _chunks(max_distance: int) -> list[tuple[int, int]]:
    """``(shift, width)`` of ``max_distance + 1`` chunks that tile 64 bits."""
    n = max_distance + 1
    if not 1 <= n <= BITS:
        raise ValueError(f"max_distance must be in 0..{BITS - 1}")
    widths = [BITS // n + (1 if i < BITS % n else 0) for i in range(n)]
    out: list[tuple[int, int]] = []
    shift = 0
    for width in widths:
        out.append((shift, width))
        shift += width
    return out


def _concat(parts: list[NDArray[ScalarT]]) -> NDArray[ScalarT]:
    """Concatenate 1-D arrays (filled by hand: numpy's stubs type ``concatenate`` unevenly)."""
    out: NDArray[ScalarT] = np.empty(sum(len(p) for p in parts), dtype=parts[0].dtype)
    start = 0
    for part in parts:
        out[start : start + len(part)] = part
        start += len(part)
    return out


def _popcount(values: NDArray[np.uint64]) -> NDArray[np.uint8]:
    return np.bitwise_count(values)


def _bucket_pairs(
    members: NDArray[np.int64], hashes: NDArray[np.uint64], max_distance: int
) -> Iterator[tuple[NDArray[np.int64], NDArray[np.int64], NDArray[np.uint8]]]:
    """All pairs ``i < j`` within one bucket, compared block by block to bound memory."""
    m = len(members)
    for lstart in range(0, m, _BLOCK):
        left = members[lstart : lstart + _BLOCK]
        for rstart in range(lstart, m, _BLOCK):
            right = members[rstart : rstart + _BLOCK]
            dist = _popcount(hashes[left][:, None] ^ hashes[right][None, :])
            li, rj = np.nonzero(dist <= max_distance)
            keep = lstart + li < rstart + rj  # upper triangle: each pair once, no self-pairs
            li, rj = li[keep], rj[keep]
            yield left[li], right[rj], dist[li, rj]


def near_pairs(
    hashes: Sequence[int] | NDArray[np.uint64], max_distance: int
) -> tuple[NDArray[np.int64], NDArray[np.int64], NDArray[np.uint8]]:
    """Index pairs ``(i, j)``, ``i < j``, whose hashes differ in at most ``max_distance`` bits.

    Returns three arrays ``(i, j, distance)``, sorted by ``(i, j)``, each pair once.
    """
    values: NDArray[np.uint64] = np.asarray(hashes, dtype=np.uint64)
    n = len(values)
    found_i: list[NDArray[np.int64]] = []
    found_j: list[NDArray[np.int64]] = []
    found_d: list[NDArray[np.uint8]] = []
    for shift, width in _chunks(max_distance):
        mask = np.uint64((1 << width) - 1)
        keys: NDArray[np.uint64] = (values >> np.uint64(shift)) & mask
        order: NDArray[np.int64] = keys.argsort(kind="stable").astype(np.int64)
        sorted_keys = keys[order]
        edges = [0, *((sorted_keys[1:] != sorted_keys[:-1]).nonzero()[0] + 1).tolist(), n]
        for lo, hi in itertools.pairwise(edges):
            if hi - lo < 2:
                continue
            members = order[lo:hi]
            members = members[members.argsort(kind="stable")]
            for i, j, d in _bucket_pairs(members, values, max_distance):
                found_i.append(i)
                found_j.append(j)
                found_d.append(d)
    if not found_i:
        empty = np.zeros(0, dtype=np.int64)
        return empty, empty.copy(), np.zeros(0, dtype=np.uint8)
    codes = _concat(found_i) * n + _concat(found_j)
    dist = _concat(found_d)
    order = codes.argsort(kind="stable")
    codes, dist = codes[order], dist[order]
    first = np.ones(len(codes), dtype=bool)
    first[1:] = codes[1:] != codes[:-1]
    codes, dist = codes[first], dist[first]
    return codes // n, codes % n, dist


def components(n: int, pairs: Iterable[tuple[int, int]]) -> NDArray[np.int64]:
    """Connected components of ``n`` nodes: the smallest node index of each node's component."""
    parent = np.arange(n, dtype=np.int64)

    def find(x: int) -> int:
        root = x
        while parent[root] != root:
            root = int(parent[root])
        while parent[x] != root:
            parent[x], x = root, int(parent[x])
        return root

    for a, b in pairs:
        ra, rb = find(int(a)), find(int(b))
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)
    return np.array([find(x) for x in range(n)], dtype=np.int64)
