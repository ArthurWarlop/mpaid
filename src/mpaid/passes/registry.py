"""Which passes exist, and which ones ``make eval`` evaluates.

A pass is registered by its id and the import path of its class, so that listing passes never
imports their heavy dependencies (``CLAUDE.md``, "Environment and dependencies").
"""

from __future__ import annotations

import importlib
from collections.abc import Mapping
from typing import Final

from mpaid.passes.base import Pass

PASSES: Final[Mapping[str, str]] = {}
"""Pass id -> ``"module:Class"``. Empty until Phase 3's baselines and Phase 5's passes."""

DEFAULT: Final[tuple[str, ...]] = ()
"""The passes ``make eval`` scores and reports, in order."""


def load_pass(pass_id: str) -> Pass:
    """A new instance of a registered pass (weights load lazily, on first use)."""
    try:
        target = PASSES[pass_id]
    except KeyError:
        raise KeyError(f"no pass {pass_id!r}; registered: {sorted(PASSES)}") from None
    module_name, _, class_name = target.partition(":")
    cls = getattr(importlib.import_module(module_name), class_name)
    instance = cls()
    if not isinstance(instance, Pass):
        raise TypeError(f"{target} does not implement the Pass protocol")
    if instance.meta.id != pass_id:
        raise ValueError(f"{target} has id {instance.meta.id!r}, registered as {pass_id!r}")
    return instance
