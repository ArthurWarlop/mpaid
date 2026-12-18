"""Which fusions exist, and which ones ``make eval`` evaluates.

Like the passes (:mod:`mpaid.passes.registry`), a fusion is registered by its id and the import
path of its class, so that listing fusions imports nothing heavy. Fusion ids and pass ids share
one namespace: ``scripts/run_eval.py --pass ID`` takes either.
"""

from __future__ import annotations

import importlib
from collections.abc import Mapping
from typing import Final

from mpaid.fusion import ladder
from mpaid.fusion.base import Fusion
from mpaid.passes import registry as passes

FUSIONS: Final[Mapping[str, str]] = {
    "stacker": "mpaid.fusion.stacker:Stacker",
    **{fusion_id: f"mpaid.fusion.ladder:{fusion_id}" for fusion_id in ladder.BY_ID},
}
"""Fusion id -> ``"module:Class"`` (or a factory: the size ladder's rungs)."""

DEFAULT: Final[tuple[str, ...]] = ("stacker",)
"""The fusions ``make eval`` scores and reports, after the default passes."""


def is_fusion(detector_id: str) -> bool:
    return detector_id in FUSIONS


def load_fusion(fusion_id: str) -> Fusion:
    """A new instance of a registered fusion (its parameters load lazily, on first use)."""
    try:
        target = FUSIONS[fusion_id]
    except KeyError:
        raise KeyError(f"no fusion {fusion_id!r}; registered: {sorted(FUSIONS)}") from None
    module_name, _, class_name = target.partition(":")
    cls = getattr(importlib.import_module(module_name), class_name)
    instance = cls()
    if not isinstance(instance, Fusion):
        raise TypeError(f"{target} does not implement the Fusion protocol")
    if instance.meta.id != fusion_id:
        raise ValueError(f"{target} declares id {instance.meta.id!r}, registered as {fusion_id!r}")
    if instance.meta.id in passes.PASSES:
        raise ValueError(f"fusion id {instance.meta.id!r} is also a pass id")
    return instance
