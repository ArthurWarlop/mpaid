"""Tests for mpaid.data.splits and the committed split result."""

from __future__ import annotations

import collections
import importlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from mpaid import benchmark
from mpaid.data import manifest as mf
from mpaid.data import splits as sp
from mpaid.data.manifest import Label

REPO = Path(__file__).resolve().parent.parent
FIT = {"train", "calib"}


def test_uniform_is_fixed_by_the_key() -> None:
    values = [sp.uniform(f"k{i}") for i in range(1000)]
    assert values == [sp.uniform(f"k{i}") for i in range(1000)]
    assert all(0.0 <= v < 1.0 for v in values)
    assert 0.45 < sum(values) / len(values) < 0.55


def test_every_generator_has_exactly_one_family() -> None:
    generators = [g for gens in sp.FAMILIES.values() for g in gens]
    assert len(generators) == len(set(generators))
    assert set(sp.FAMILIES) >= sp.UNSEEN_FAMILIES
    assert sp.family("nano-banana-pro") == "nano-banana"
    with pytest.raises(KeyError, match="no family"):
        sp.family("a-generator-nobody-classified")


def test_roles() -> None:
    assert sp.role("rrdataset", "fake", None, None, None) == "reference"
    assert sp.role("x", "fake", "midjourney-7", None, None) == "seen"
    assert sp.role("x", "fake", "gpt-image-2", None, None) == "unseen"
    assert sp.role("x", "real", None, "hdrplus", "computational-photo") == "hard-negative"
    assert sp.role("x", "real", None, "docci", None) == "unseen"
    assert sp.role("x", "real", None, "laion", None) == "seen"
    with pytest.raises(KeyError):
        sp.role("x", "real", None, "somewhere-new", None)
    with pytest.raises(ValueError, match="without a generator"):
        sp.role("x", "fake", None, None, None)


def test_groups_join_clusters_and_prompts_transitively() -> None:
    clusters = ["c1", None, "c1", None, None, "c2"]
    prompts = [None, "p1", "p1", "p2", None, "p2"]
    g = sp.groups(clusters, prompts).tolist()
    assert g[0] == g[1] == g[2]
    assert g[3] == g[5]
    assert len({g[0], g[3], g[4]}) == 3


def _world(seed: int, dataset: str = "a") -> tuple[list[sp.Item], list[int], list[str]]:
    rng = np.random.default_rng(seed)
    spec: list[tuple[Label, sp.Role, str, int]] = [
        ("fake", "seen", "g-seen", 3000),
        ("fake", "seen", "g-small", 40),
        ("fake", "unseen", "g-unseen", 1200),
        ("real", "seen", "laion", 4000),
        ("real", "unseen", "docci", 800),
        ("real", "hard-negative", "hdrplus", 900),
        ("fake", "reference", "unknown", 2000),
        ("real", "reference", "ref", 2000),
    ]
    items: list[sp.Item] = []
    group: list[int] = []
    keys: list[str] = []
    for label, role, name, n in spec:
        stratum = f"{dataset}/{label}/{name}"
        start = len(items)
        for i in range(n):
            items.append(sp.Item(label, role, stratum, kept=bool(rng.random() > 0.01)))
            # about a third of the rows share a group with the row before them
            share = i and rng.random() < 0.3
            group.append(group[-1] if share else start + i + seed * 10**6)
            keys.append(rng.bytes(16).hex())
    return items, group, keys


def _quota(split: str, item: sp.Item) -> int | None:
    if item.label == "fake":
        return sp.FAKE_QUOTAS.get((split, item.role), 0)
    return sp.REAL_QUOTAS.get((split, item.role))


def test_assignment_respects_roles_groups_and_quotas() -> None:
    items, group, keys = _world(1)
    split = sp.assign(items, group, keys)
    assert all((s == "excluded") == (not it.kept) for s, it in zip(split, items, strict=True))
    per_group: dict[int, set[str]] = collections.defaultdict(set)
    taken: collections.Counter[tuple[int, str]] = collections.Counter()
    for s, g, it in zip(split, group, items, strict=True):
        if it.kept and s != "reserve":
            per_group[g].add(s)
            taken[g, it.stratum] += 1
    assert all(len(v) == 1 for v in per_group.values())
    assert max(taken.values()) == sp.GROUP_CAP
    for s, it in zip(split, items, strict=True):
        if it.role != "seen":
            assert s not in FIT
    largest = sp.GROUP_CAP
    counts = collections.Counter((s, it.stratum) for s, it in zip(split, items, strict=True))
    by_stratum = {it.stratum: it for it in items}
    for (s, stratum), n in counts.items():
        if s in ("reserve", "excluded"):
            continue
        quota = _quota(s, by_stratum[stratum])
        if quota is not None:
            assert n < quota + largest, (s, stratum, n)
    for s in ("train", "calib", "val", "test_sealed"):
        fakes = sum(
            n
            for (sp_, st), n in counts.items()
            if sp_ == s
            and by_stratum[st].label == "fake"
            and by_stratum[st].role in ("seen", "unseen")
        )
        reals = sum(
            n
            for (sp_, st), n in counts.items()
            if sp_ == s
            and by_stratum[st].label == "real"
            and by_stratum[st].role in ("seen", "unseen")
        )
        assert fakes > 0
        assert abs(reals - fakes) <= 2 * largest, (s, reals, fakes)
    assert {"train", "calib", "val", "test_sealed", "reserve"} <= set(split)


def test_assignment_does_not_depend_on_row_order() -> None:
    items, group, keys = _world(2)
    split = sp.assign(items, group, keys)
    back = sp.assign(items[::-1], group[::-1], keys[::-1])[::-1]
    assert split == back


def test_adding_a_dataset_moves_no_existing_group() -> None:
    items, group, keys = _world(3)
    before = sp.assign(items, group, keys)
    more, more_group, more_keys = _world(4, dataset="b")
    after = sp.assign(items + more, group + more_group, keys + more_keys)[: len(items)]
    for b, a, it in zip(before, after, items, strict=True):
        if it.label == "fake" or it.role not in ("seen", "unseen"):
            assert a == b
        elif "reserve" not in (a, b):
            # balanced real images may enter or leave reserve, never change split
            assert a == b


def test_a_split_takes_one_image_of_a_group_per_stratum() -> None:
    seeds = [sp.Item("fake", "seen", "a/fake/x", True) for _ in range(5)]
    other = [sp.Item("fake", "seen", "a/fake/y", True) for _ in range(5)]
    keys = [f"k{i}" for i in range(10)]
    split = sp.assign(seeds + other, [0] * 10, keys)
    used = [i for i, s in enumerate(split) if s != "reserve"]
    # the smallest key of each stratum, all in the group's one split
    assert used == [0, 5]
    assert len({split[i] for i in used}) == 1


def test_hard_cases_reach_calib_only_from_groups_left_over() -> None:
    n = 4000
    items = [sp.Item("real", "hard-negative", "domainnet-art/real/x", True) for _ in range(n)]
    items += [sp.Item("real", "hard-negative", "rico/real/y", True) for _ in range(n)]
    split = sp.assign(items, range(len(items)), [f"k{i}" for i in range(len(items))])
    art, screens = collections.Counter(split[:n]), collections.Counter(split[n : 2 * n])
    assert art["calib"] == sp.CALIB_QUOTAS["domainnet-art"]
    assert art["val"] == art["test_sealed"] == sp.EVALUATION_QUOTAS["domainnet-art"]
    assert screens["val"] == 1500
    assert screens["calib"] == 0


def test_a_calib_quota_never_takes_part_of_an_evaluation_group() -> None:
    items = [
        sp.Item("real", "reference", "rrdataset/real/a", True),
        sp.Item("real", "hard-negative", "rico/real/b", True),
    ]
    assert len(set(sp.assign(items, [0, 0], ["k1", "k2"]))) == 1


def test_a_group_mixing_labels_is_refused() -> None:
    items = [sp.Item("real", "seen", "a/real/x", True), sp.Item("fake", "seen", "a/fake/y", True)]
    with pytest.raises(ValueError, match="mixes"):
        sp.assign(items, [0, 0], ["k1", "k2"])


def _read(path: Path, columns: list[str]) -> list[dict[str, Any]]:
    pq = importlib.import_module("pyarrow.parquet")
    return pq.read_table(path, columns=columns).to_pylist()


def test_the_committed_splits_match_their_inputs_and_rules() -> None:
    path = REPO / "manifests" / "splits.parquet"
    if not path.exists():
        pytest.skip("no splits committed")
    meta = mf.manifest_metadata(path)
    assert benchmark.same_data(meta["mpaid_benchmark_version"])
    assert json.loads(meta["parameters"]) == json.loads(json.dumps(sp.parameters()))
    manifests = sorted(
        p for p in (REPO / "manifests").glob("*.parquet") if p.stem not in mf.NOT_DATASETS
    )
    inputs = {p.stem: mf.sha256_file(p) for p in manifests}
    inputs["dedupe"] = mf.sha256_file(REPO / "manifests" / "dedupe.parquet")
    inputs["faces"] = mf.sha256_file(REPO / "manifests" / "faces.parquet")
    assert json.loads(meta["inputs"]) == inputs, "inputs changed: rerun `make_splits.py run`"

    rows = _read(path, ["dataset", "split", "role", "family", "group", "excluded_by"])
    assert len(rows) == sum(len(_read(p, ["label"])) for p in manifests)
    per_group: dict[int, set[str]] = collections.defaultdict(set)
    for row in rows:
        assert row["split"] in sp.SPLITS
        assert row["role"] in sp.ROLES
        assert (row["split"] == "excluded") == (row["excluded_by"] in {"duplicate", "face"})
        if row["split"] not in ("excluded", "reserve"):
            per_group[row["group"]].add(row["split"])
        if row["split"] == "calib" and row["role"] != "seen":
            assert row["dataset"] in sp.CALIB_QUOTAS
        elif row["split"] in FIT:
            assert row["role"] == "seen"
            assert row["family"] is None or row["family"] not in sp.UNSEEN_FAMILIES
    assert all(len(v) == 1 for v in per_group.values())
    for row in rows:
        if row["split"] not in ("excluded", "reserve"):
            assert (row["dataset"] in sp.FRESH_DATASETS) == (row["split"] == "fresh")


def _fresh_item(label: Label, stratum: str, kept: bool = True) -> sp.Item:
    return sp.Item(label=label, role="unseen", stratum=stratum, kept=kept)


def test_fresh_takes_new_images_only_one_per_group_and_stratum() -> None:
    items = [
        _fresh_item("fake", "f/fake/a"),
        _fresh_item("fake", "f/fake/a"),  # same group and stratum as the first
        _fresh_item("fake", "f/fake/b"),
        _fresh_item("real", "f/real/c", kept=False),  # a face, say
        _fresh_item("real", "f/real/c"),  # duplicates an image of another dataset
    ]
    seen_before = [False, False, False, False, True]
    split = sp.assign_fresh(items, [0, 0, 1, 2, 3], ["k1", "k2", "k3", "k4", "k5"], seen_before)
    assert split == ["fresh", "reserve", "fresh", "excluded", "excluded"]
    with pytest.raises(ValueError, match="differ in length"):
        sp.assign_fresh(items, [0], ["k1"], [False])


def test_fresh_datasets_have_families_and_roles() -> None:
    assert sp.FRESH_DATASETS
    assert "fresh" in sp.SPLITS
    assert sp.role("frontier-2026-10", "real", None, "wikimedia-commons", None) == "unseen"
    assert sp.role("frontier-2026-10", "fake", "kling-image-3", None, None) == "unseen"
    assert sp.role("frontier-2026-10", "fake", "flux.3", None, None) == "seen"
