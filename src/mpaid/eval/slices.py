"""The images of one split and track, and the slices every report breaks them into.

Reads only the repository's manifests (``manifests/<dataset>.parquet``,
``manifests/splits.parquet``, ``manifests/tracks.parquet``); never an image. ``test_sealed`` and
``fresh`` are refused unless the release workflow sets :data:`RELEASE_ENV_VAR` (``CLAUDE.md`` rule
1, ``docs/PLAN.md`` section 4.3). Their pixel tracks are built by the release workflow alone, and
their records are kept in the data root (:func:`tracks_record`), never in the repository's
manifests.

Tracks (``docs/PLAN.md`` section 4.5): ``robust`` and ``clean`` hold the images built into the
pixels-only tracks (``status == "ok"`` in ``manifests/tracks.parquet``); ``metadata`` holds every
image of the split, as published.

Roles (``mpaid.data.splits``): the **main pool** is the ``seen`` and ``unseen`` images; its real
images set the operating threshold. Hard negatives and the reference sets (NTIRE, RRDataset,
AIGI-26) are scored at that same threshold and reported as their own slices. A hard-negative
category that comes from several datasets also has one slice per dataset, as a fit may have seen
one of them.
"""

# NumPy's stubs leave isin partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false

from __future__ import annotations

import collections
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray

from mpaid import paths
from mpaid.data import manifest as mf

TRACKS: Final = ("robust", "clean", "metadata")
SPLITS: Final = ("train", "calib", "val", "test_sealed", "fresh")
RELEASE_ENV_VAR: Final = "MPAID_RELEASE_WORKFLOW"
MAIN_ROLES: Final = frozenset({"seen", "unseen"})
LOCATION: Final = ("dataset", "container", "member", "row")
SEALED: Final = frozenset({"test_sealed", "fresh"})
"""Splits that only the release workflow loads, and whose pixel tracks only it builds
(``scripts/build_tracks.py sealed``)."""
SEALED_TRACKS: Final = SEALED


def tracks_record(manifests: Path, split: str) -> Path:
    """The file recording which images of ``split`` are in the pixel tracks, and their SHA-256.

    ``manifests/tracks.parquet`` for the splits built by ``scripts/build_tracks.py run``; for a
    sealed split, ``$MPAID_DATA_ROOT/derived/<split>-tracks.parquet``, written by the release
    workflow next to the track files.
    """
    if split in SEALED_TRACKS:
        return paths.data_root() / "derived" / f"{split}-tracks.parquet"
    return manifests / "tracks.parquet"


@dataclass(frozen=True)
class Slice:
    """A named subset of one label, reported as a TPR (fake) or an FPR (real)."""

    kind: str
    """``family``, ``role``, ``dataset``, ``source``, ``hard-negative``, ``reference`` or
    ``degradation``."""
    name: str
    label: str
    mask: NDArray[np.bool_] = field(repr=False)
    role: str | None = None
    """For a family: ``seen`` or ``unseen``."""


@dataclass(frozen=True)
class Table:
    """The images of one split and track, in a fixed order (by image id)."""

    split: str
    track: str
    image_id: list[str]
    sha256: list[str]
    """SHA-256 of the bytes a detector sees on this track: the track's file, or the original."""
    locations: list[tuple[Any, ...]]
    """Where each image is: (dataset, container, member, row), as in the manifests."""
    labels: NDArray[np.int64]
    groups: NDArray[np.int64]
    main: NDArray[np.bool_]
    """Images of the main pool: their real images set the threshold."""
    datasets: NDArray[np.str_]
    slices: list[Slice]

    @property
    def n(self) -> int:
        return len(self.image_id)


def _robust_ops(plan: str | None) -> list[str]:
    if not plan:
        return []
    steps: list[dict[str, Any]] = json.loads(plan)
    ops = sorted({str(p["op"]) for p in steps} - {"jpeg"})
    jpegs = [p for p in steps if p["op"] == "jpeg"]
    last = int(jpegs[-1]["quality"])
    band = "q50-64" if last < 65 else "q65-79" if last < 80 else "q80-95"
    return [*ops, f"{len(jpegs)} JPEG", f"last JPEG {band}"]


def key(r: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(r[k] for k in LOCATION)


def load(manifests: Path, split: str, track: str) -> Table:
    """The evaluation table of ``split`` and ``track`` from the manifests in ``manifests``."""
    if split not in SPLITS:
        raise ValueError(f"unknown split {split!r}")
    if track not in TRACKS:
        raise ValueError(f"unknown track {track!r}")
    if split in SEALED and os.environ.get(RELEASE_ENV_VAR) != "1":
        raise PermissionError(f"{split} is scored only by the release workflow (CLAUDE.md rule 1)")
    _pa, pq = mf.arrow()
    splits = {
        key(r): r
        for r in pq.read_table(
            manifests / "splits.parquet", columns=[*LOCATION, "split", "role", "family", "group"]
        ).to_pylist()
        if r["split"] == split
    }
    tracks: dict[tuple[Any, ...], dict[str, Any]] = {}
    if track != "metadata":
        record = tracks_record(manifests, split)
        if not record.exists():
            raise FileNotFoundError(f"the {track} track of {split} is not built ({record})")
        tracks = {
            key(r): r
            for r in pq.read_table(
                record,
                columns=[*LOCATION, "split", "status", "robust_plan", f"{track}_sha256"],
            ).to_pylist()
            if r["split"] == split
        }
        if not tracks:
            raise FileNotFoundError(f"the {track} track of {split} is not built")
    columns = [*LOCATION, "image_id", "label", "source", "hard_negative"]
    rows: list[dict[str, Any]] = []
    for path in sorted(manifests.glob("*.parquet")):
        if path.stem in mf.NOT_DATASETS:
            continue
        for r in pq.read_table(path, columns=columns).to_pylist():
            s = splits.get(key(r))
            if s is None:
                continue
            t = tracks.get(key(r))
            if track != "metadata" and (t is None or t["status"] != "ok"):
                continue
            r.update(role=s["role"], family=s["family"], group=s["group"])
            r["ops"] = _robust_ops(t["robust_plan"]) if track == "robust" and t else []
            r["sha256"] = t[f"{track}_sha256"] if t else r["image_id"]
            rows.append(r)
    rows.sort(key=lambda r: r["image_id"])
    return _table(split, track, rows)


def _table(split: str, track: str, rows: list[dict[str, Any]]) -> Table:
    labels = np.array([1 if r["label"] == "fake" else 0 for r in rows], dtype=np.int64)
    roles = np.array([r["role"] for r in rows])
    main = np.isin(roles, list(MAIN_ROLES))
    datasets = np.array([r["dataset"] for r in rows])
    masks: dict[tuple[str, str, str], list[int]] = collections.defaultdict(list)
    origins: dict[str, set[str]] = collections.defaultdict(set)
    for r in rows:
        if r["role"] == "hard-negative":
            origins[r["hard_negative"]].add(r["dataset"])
    family_role: dict[str, str] = {}
    for i, r in enumerate(rows):
        label, role = r["label"], r["role"]
        if role in MAIN_ROLES:
            masks[("role", f"{role} {label}", label)].append(i)
            masks[("dataset", f"{r['dataset']} {label}", label)].append(i)
            if label == "fake":
                masks[("family", r["family"], label)].append(i)
                family_role[r["family"]] = role
            else:
                masks[("source", f"{r['source']} ({role})", label)].append(i)
            for op in r["ops"]:
                masks[("degradation", op, label)].append(i)
        elif role == "hard-negative":
            category = r["hard_negative"]
            masks[("hard-negative", category, label)].append(i)
            if len(origins[category]) > 1:
                masks[("hard-negative", f"{category} ({r['dataset']})", label)].append(i)
        else:
            masks[("reference", f"{r['dataset']} {label}", label)].append(i)
    order = ("family", "role", "source", "hard-negative", "reference", "dataset", "degradation")
    slices: list[Slice] = []
    for kind, name, label in sorted(masks, key=lambda k: (order.index(k[0]), k[2], k[1])):
        mask = np.zeros(len(rows), dtype=np.bool_)
        mask[masks[(kind, name, label)]] = True
        role = family_role.get(name) if kind == "family" else None
        slices.append(Slice(kind, name, label, mask, role))
    return Table(
        split=split,
        track=track,
        image_id=[r["image_id"] for r in rows],
        sha256=[r.get("sha256", r["image_id"]) for r in rows],
        locations=[key(r) if "container" in r else (r["dataset"], "", None, None) for r in rows],
        labels=labels,
        groups=np.array([r["group"] for r in rows], dtype=np.int64),
        main=main,
        datasets=datasets,
        slices=slices,
    )
