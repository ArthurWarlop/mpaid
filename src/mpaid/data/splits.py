"""Split assignment: train, calib, val, test_sealed and fresh (docs/PLAN.md section 4.3).

Images are split by generator family and by real-image source, never at random:

- **Families.** Every generator belongs to a family (its model line: all Nano Banana versions,
  all Midjourney versions, ...). A family is either ``seen``, and may appear in every split, or
  ``unseen``, and appears only in ``val`` and ``test_sealed``, so that those measure
  generalization to generators the fusion was never fitted on.
- **Real sources** are ``seen`` or ``unseen`` the same way. Hard negatives (docs/PLAN.md section
  4.6) and the external robustness references (NTIRE 2026, RRDataset, AIGI-26: no per-image
  generator) go to ``val`` and ``test_sealed``, as their own slices.
- **Hard cases for calib.** Since benchmark 2.0.0 the datasets of ``CALIB_QUOTAS`` (art, phone
  photos, transferred and re-digitized images) also give ``calib`` groups that ``val`` and
  ``test_sealed`` leave over, so that a fit sees the kinds of real images that raised false
  positives. Each kind keeps a source that ``calib`` never holds: WikiArt, the Commons phone
  photos, NTIRE and AIGI-26.
- **Groups.** Duplicate clusters (``manifests/dedupe.parquet``) and images that share a prompt
  are merged into groups, and a whole group goes to one split. A group with any member that is
  not ``seen`` is evaluation-only.
- **Hashing.** Each group gets a number in [0, 1) from the SHA-256 of a fixed salt and its
  smallest image id; fixed ranges of that number pick its split. That never depends on other
  datasets, so adding datasets (batch C) moves no existing group to another split, unless a new
  image joins its duplicate cluster. (Which real images of the main pool are used can change, as
  they balance the fakes; see the quotas.)
- **Quotas.** Each split takes at most a fixed number of images per stratum (one generator of one
  dataset, or one real source of one dataset), filling in hash order, so that large datasets do
  not dominate and ``val`` stays small enough to score on one Mac. Real images of the main pool
  are then taken in proportion to their availability until they match the fakes of the same split.
  Groups not taken go to ``reserve``: deduplicated images that this benchmark version does not
  use.
- **One image per group and stratum.** A split takes at most ``GROUP_CAP`` images of a group per
  stratum (the ones with the smallest image ids); the group's other members of that stratum go to
  ``reserve``. Many images of one prompt from one generator (several seeds) are nearly one
  measurement, so they would fill a quota without adding independent evidence
  (``docs/datasets/split-stats.md``). A version that ever uses ``reserve`` must keep a group's
  members out of every other split. Images dropped by deduplication or the face filter (``mpaid.data.faces``) are
  ``excluded``.

**Fresh.** The datasets of ``FRESH_DATASETS`` (generators released after the benchmark's other
datasets) never enter the assignment above: every image of theirs that is kept goes to ``fresh``,
a sealed split that only the release workflow scores (:func:`assign_fresh`). An image of theirs
that duplicates an image of any other dataset is excluded, so that ``fresh`` holds only images the
benchmark has not seen. Adding a fresh dataset therefore moves no image of the other splits.

Everything here is a split definition, part of the benchmark: changing it is a harness change
(``CLAUDE.md`` rule 2) and bumps ``mpaid.benchmark.VERSION``.
"""

from __future__ import annotations

import hashlib
import math
from collections import Counter, defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any, Final, Literal

import numpy as np
from numpy.typing import NDArray

from mpaid.data.dedupe import components
from mpaid.data.manifest import Label

Role = Literal["seen", "unseen", "reference", "hard-negative"]
Split = Literal["train", "calib", "val", "test_sealed", "fresh", "reserve", "excluded"]

SPLITS: Final = ("train", "calib", "val", "test_sealed", "fresh", "reserve", "excluded")
EVALUATION_SPLITS: Final = ("val", "test_sealed")
ROLES: Final = ("seen", "unseen", "reference", "hard-negative")

SALT: Final = "mpaid-splits"
"""Never change it: it would move every group."""

SEEN_RANGES: Final[tuple[tuple[Split, float], ...]] = (
    ("train", 0.15),
    ("calib", 0.60),
    ("val", 0.80),
    ("test_sealed", 1.0),
)
"""Upper bounds of the hash ranges for groups whose members are all ``seen``."""

EVALUATION_RANGES: Final[tuple[tuple[Split, float], ...]] = (("val", 0.5), ("test_sealed", 1.0))
"""Upper bounds of the hash ranges for every other group."""

FAKE_QUOTAS: Final[Mapping[tuple[str, str], int]] = {
    ("train", "seen"): 200,
    ("calib", "seen"): 600,
    ("val", "seen"): 250,
    ("test_sealed", "seen"): 250,
    ("val", "unseen"): 800,
    ("test_sealed", "unseen"): 800,
    ("val", "reference"): 1500,
    ("test_sealed", "reference"): 1500,
}
"""Most fake images per (split, role) and stratum."""

REAL_QUOTAS: Final[Mapping[tuple[str, str], int]] = {
    ("val", "reference"): 1500,
    ("test_sealed", "reference"): 1500,
    ("val", "hard-negative"): 1500,
    ("test_sealed", "hard-negative"): 1500,
}
"""Most real images per (split, role) and stratum outside the main pool. Real images of the
main pool (roles ``seen`` and ``unseen``) are balanced against the fakes instead."""

EVALUATION_QUOTAS: Final[Mapping[str, int]] = {
    "domainnet-art": 700,
    "scmi30-iitrpr": 100,
    "wikiart": 700,
}
"""Datasets whose ``val`` and ``test_sealed`` quota per stratum is not their role's. SCMI30 is mostly
for ``calib``: the Commons photos are most of the phone photos of ``val`` and ``test_sealed``."""

CALIB_QUOTAS: Final[Mapping[str, int]] = {
    "domainnet-art": 500,
    "rrdataset": 1500,
    "scmi30-iitrpr": 600,
}
"""Hard negatives and references that also feed ``calib``, with the most images per stratum. Only
whole groups that ``val`` and ``test_sealed`` did not take are used. RRDataset's generators are all
of seen families (SD, FLUX.1, DALL-E 3, Midjourney). NTIRE could feed a fit (decision of
2026-12-09) but stays out, so that ``val`` keeps degraded images from an unseen source."""

GROUP_CAP: Final = 1
"""Most images a split takes of one group per stratum; the rest of the group goes to reserve."""

FAMILIES: Final[Mapping[str, tuple[str, ...]]] = {
    # seen: older commercial and open generators, and a few 2025-26 open ones
    "dall-e": ("dall-e-2", "dall-e-3"),
    "firefly": ("firefly", "firefly-image-2", "firefly-image-3"),
    "flux": (
        "flux.1",
        "flux.1-dev",
        "flux.1-schnell",
        "flux.1-pro",
        "flux.2",
        "flux.2-klein-9b",
        "flux.2-dev",
        "flux.2-pro",
        "flux.3",
    ),
    "glide": ("glide",),
    "got": ("got",),
    "hidream": ("hidream", "hidream-o1"),
    "ideogram": ("ideogram-1", "ideogram-2", "ideogram-3", "ideogram-4.5"),
    "illustrious": ("illustrious",),
    "imagen": ("imagen-3", "imagen-4"),
    "infinity": ("infinity",),
    "lumina": ("lumina",),
    "midjourney": ("midjourney-5", "midjourney-5.2", "midjourney-6.1", "midjourney-7"),
    "nova": ("nova",),
    "omnigen": ("omnigen",),
    "stable-diffusion": (
        "stable-diffusion-1.3",
        "stable-diffusion-1.4",
        "stable-diffusion-2",
        "stable-diffusion-xl",
    ),
    "z-image": ("z-image-turbo",),
    # unseen: the 2025-26 commercial and video model lines
    "aurora": ("aurora",),
    "ernie-image": ("ernie-image", "ernie-image-turbo"),
    "frames": ("frames",),
    "gpt-image": ("gpt-4o", "gpt-image-1.5", "gpt-image-2", "sora-image"),
    "halfmoon": ("halfmoon",),
    "hunyuan-image": ("hunyuanimage-3.0",),
    "longcat-image": ("longcat-image",),
    "nano-banana": ("nano-banana", "nano-banana-2", "nano-banana-2.1", "nano-banana-pro"),
    "qwen-image": ("qwen-image", "qwen-image-2512", "qwen-image-3"),
    "recraft": ("recraft-2", "recraft-3", "recraft-4.1"),
    "seedream": (
        "seedream-3.0",
        "seedream-4.0",
        "seedream-4.5",
        "seedream-5.0",
        "seedream-5.0-pro",
    ),
    "sora": ("sora-2",),
    "veo": ("veo-3",),
    "wan": ("wan-2.5",),
    # unseen, and only in fresh so far: model lines new in the second half of 2026
    "grok-imagine": ("grok-imagine-2",),
    "kling-image": ("kling-image-3",),
    "krea": ("krea-2-turbo",),
    "luma-uni": ("luma-uni-1",),
    "mai-image": ("mai-image-2.5",),
    "muse-image": ("muse-image",),
}
"""Generator families: a family is a model line, whatever its version. ``sora-image`` is GPT-4o's
image generation reached through Sora, not the Sora video model."""

UNSEEN_FAMILIES: Final = frozenset(
    {
        "aurora",
        "ernie-image",
        "frames",
        "gpt-image",
        "grok-imagine",
        "halfmoon",
        "hunyuan-image",
        "kling-image",
        "krea",
        "longcat-image",
        "luma-uni",
        "mai-image",
        "muse-image",
        "nano-banana",
        "qwen-image",
        "recraft",
        "seedream",
        "sora",
        "veo",
        "wan",
    }
)

UNSEEN_SOURCES: Final = frozenset({"docci", "wikimedia-commons"})
"""Real-image sources held out of train and calib; every other source of the main pool is seen."""

SEEN_SOURCES: Final = frozenset({"imagenet", "laion", "raise"})

REFERENCE_DATASETS: Final = frozenset({"aigi-26", "ntire-2026-robust-aigi", "rrdataset"})

FRESH_DATASETS: Final = frozenset({"frontier-2026-10"})
"""Datasets whose images all go to ``fresh`` (:func:`assign_fresh`), never to another split."""
"""External references without per-image generators, reported as their own slices."""

_FAMILY_OF: Final = {g: f for f, gens in FAMILIES.items() for g in gens}


@dataclass(frozen=True)
class Item:
    """What the assignment needs to know about one manifest row."""

    label: Label
    role: Role
    stratum: str
    kept: bool


def family(generator: str) -> str:
    """The family of a generator; a generator without one is an error, not a guess."""
    try:
        return _FAMILY_OF[generator]
    except KeyError:
        raise KeyError(f"generator {generator!r} has no family in mpaid.data.splits") from None


def role(
    dataset: str, label: Label, generator: str | None, source: str | None, hard_negative: str | None
) -> Role:
    """The role of an image, which decides the splits it may go to."""
    if dataset in REFERENCE_DATASETS:
        return "reference"
    if label == "fake":
        if generator is None:
            raise ValueError(f"{dataset}: a fake image without a generator")
        return "unseen" if family(generator) in UNSEEN_FAMILIES else "seen"
    if hard_negative is not None:
        return "hard-negative"
    if source in UNSEEN_SOURCES:
        return "unseen"
    if source in SEEN_SOURCES:
        return "seen"
    raise KeyError(f"{dataset}: real source {source!r} has no role in mpaid.data.splits")


def stratum(dataset: str, label: Label, generator: str | None, source: str | None) -> str:
    """The unit quotas count in: one generator, or one real source, of one dataset."""
    return f"{dataset}/{label}/{generator if label == 'fake' else source}"


def dataset_of(name: str) -> str:
    """The dataset of a stratum."""
    return name.split("/")[0]


def uniform(key: str) -> float:
    """A number in [0, 1) fixed by the key and ``SALT``."""
    digest = hashlib.sha256(f"{SALT}:{key}".encode()).digest()
    return int.from_bytes(digest[:8], "big") / 2.0**64


def groups(clusters: Sequence[str | None], prompt_keys: Sequence[str | None]) -> NDArray[np.int64]:
    """Group label per row: rows sharing a duplicate cluster or a prompt key are one group."""
    if len(clusters) != len(prompt_keys):
        raise ValueError("clusters and prompt_keys differ in length")
    first: dict[tuple[str, str], int] = {}
    edges: list[tuple[int, int]] = []
    for index, (cluster, prompt) in enumerate(zip(clusters, prompt_keys, strict=True)):
        for key in (("cluster", cluster), ("prompt", prompt)):
            if key[1] is None:
                continue
            seen = first.setdefault((key[0], key[1]), index)
            if seen != index:
                edges.append((seen, index))
    return components(len(clusters), edges)


def parameters() -> dict[str, Any]:
    """Everything the assignment depends on besides the data; stored with the result."""
    return {
        "salt": SALT,
        "seen_ranges": [list(r) for r in SEEN_RANGES],
        "evaluation_ranges": [list(r) for r in EVALUATION_RANGES],
        "group_cap": GROUP_CAP,
        "fake_quotas": {f"{s}/{r}": n for (s, r), n in sorted(FAKE_QUOTAS.items())},
        "real_quotas": {f"{s}/{r}": n for (s, r), n in sorted(REAL_QUOTAS.items())},
        "evaluation_quotas": dict(sorted(EVALUATION_QUOTAS.items())),
        "calib_quotas": dict(sorted(CALIB_QUOTAS.items())),
        "families": {f: list(g) for f, g in sorted(FAMILIES.items())},
        "unseen_families": sorted(UNSEEN_FAMILIES),
        "seen_sources": sorted(SEEN_SOURCES),
        "unseen_sources": sorted(UNSEEN_SOURCES),
        "reference_datasets": sorted(REFERENCE_DATASETS),
        "fresh_datasets": sorted(FRESH_DATASETS),
    }


def _pick(ranges: tuple[tuple[Split, float], ...], u: float) -> Split:
    for split, bound in ranges:
        if u < bound:
            return split
    raise ValueError(f"no range for {u}")


def assign(
    items: Sequence[Item], group: Sequence[int] | NDArray[np.int64], keys: Sequence[str]
) -> list[Split]:
    """The split of every row. ``keys`` are stable per-row keys (image ids)."""
    if not len(items) == len(group) == len(keys):
        raise ValueError("items, group and keys differ in length")
    members: dict[int, list[int]] = defaultdict(list)
    for index, g in enumerate(group):
        members[int(g)].append(index)

    candidate: dict[int, Split] = {}
    order: list[tuple[float, str, int]] = []
    for g, rows in members.items():
        kept = [i for i in rows if items[i].kept]
        if not kept:
            continue
        labels = {items[i].label for i in kept}
        if len(labels) != 1:
            raise ValueError(f"group {g} mixes real and fake images")
        key = min(keys[i] for i in rows)
        u = uniform(key)
        all_seen = all(items[i].role == "seen" for i in kept)
        candidate[g] = _pick(SEEN_RANGES if all_seen else EVALUATION_RANGES, u)
        order.append((u, key, g))
    order.sort()

    role_of = {item.stratum: item.role for item in items}
    counts: Counter[tuple[str, str]] = Counter()
    chosen: dict[int, Split] = {}

    taken: dict[int, list[int]] = {}
    for g in candidate:
        per: Counter[str] = Counter()
        taken[g] = []
        for i in sorted((i for i in members[g] if items[i].kept), key=lambda i: keys[i]):
            if per[items[i].stratum] < GROUP_CAP:
                per[items[i].stratum] += 1
                taken[g].append(i)

    def fill(label: Label, quota: Mapping[tuple[str, str], int]) -> None:
        for _u, _key, g in order:
            rows = taken[g]
            if items[rows[0]].label != label:
                continue
            split = candidate[g]
            strata = Counter(items[i].stratum for i in rows)
            if all(counts[split, s] < quota.get((split, s), 0) for s in strata):
                for i in rows:
                    chosen[i] = split
                for s, n in strata.items():
                    counts[split, s] += n

    def fake_quota() -> dict[tuple[str, str], int]:
        out: dict[tuple[str, str], int] = {}
        for s, r in role_of.items():
            for split in SPLITS:
                out[split, s] = FAKE_QUOTAS.get((split, r), 0)
        return out

    fill("fake", fake_quota())

    available: Counter[tuple[str, str]] = Counter()
    for g, split in candidate.items():
        for i in taken[g]:
            if items[i].label == "real":
                available[split, items[i].stratum] += 1
    real_quota: dict[tuple[str, str], int] = {}
    for split in SPLITS:
        fakes = sum(
            n
            for (sp, s), n in counts.items()
            if sp == split and role_of[s] in ("seen", "unseen") and s.split("/")[1] == "fake"
        )
        main = {
            s: n
            for (sp, s), n in available.items()
            if sp == split and role_of[s] in ("seen", "unseen")
        }
        total = sum(main.values())
        share = min(1.0, fakes / total) if total else 0.0
        for s, n in main.items():
            real_quota[split, s] = math.ceil(share * n)
        for (sp, s), _n in available.items():
            if sp == split and role_of[s] not in ("seen", "unseen"):
                quota = REAL_QUOTAS.get((split, role_of[s]), 0)
                if split in EVALUATION_SPLITS:
                    quota = EVALUATION_QUOTAS.get(dataset_of(s), quota)
                real_quota[split, s] = quota
    fill("real", real_quota)

    # hard cases for calib: whole groups that the evaluation splits left over
    for _u, _key, g in order:
        rows = taken[g]
        strata = Counter(items[i].stratum for i in rows)
        if any(i in chosen for i in rows) or not all(
            counts["calib", s] < CALIB_QUOTAS.get(dataset_of(s), 0) for s in strata
        ):
            continue
        for i in rows:
            chosen[i] = "calib"
        for s, n in strata.items():
            counts["calib", s] += n

    out: list[Split] = []
    for index, item in enumerate(items):
        if not item.kept:
            out.append("excluded")
        else:
            out.append(chosen.get(index, "reserve"))
    return out


def assign_fresh(
    items: Sequence[Item],
    group: Sequence[int] | NDArray[np.int64],
    keys: Sequence[str],
    seen_before: Sequence[bool],
) -> list[Split]:
    """The split of every row of a fresh dataset: ``fresh``, ``reserve`` or ``excluded``.

    A row that is not kept, or that duplicates an image of another dataset (``seen_before``), is
    excluded. Of the others, ``fresh`` takes at most ``GROUP_CAP`` per group and stratum (the
    smallest image ids); the rest of the group goes to ``reserve``.
    """
    if not len(items) == len(group) == len(keys) == len(seen_before):
        raise ValueError("items, group, keys and seen_before differ in length")
    taken: Counter[tuple[int, str]] = Counter()
    out: list[Split] = ["excluded"] * len(items)
    for i in sorted(range(len(items)), key=lambda i: keys[i]):
        if not items[i].kept or seen_before[i]:
            continue
        slot = (int(group[i]), items[i].stratum)
        out[i] = "fresh" if taken[slot] < GROUP_CAP else "reserve"
        taken[slot] += 1
    return out
