"""Which passes exist, and which ones ``make eval`` evaluates.

A pass is registered by its id and the import path of its class, so that listing passes never
imports their heavy dependencies (``CLAUDE.md``, "Environment and dependencies"). A pass module
that uses downloaded weights lists them in a module-level ``WEIGHTS`` tuple of
:class:`~mpaid.weights.WeightFile`, which ``scripts/fetch_weights.py`` downloads.
"""

from __future__ import annotations

import importlib
from collections.abc import Mapping
from typing import Final

from mpaid.passes.base import Pass
from mpaid.weights import WeightFile

PASSES: Final[Mapping[str, str]] = {
    "aeroblade": "mpaid.passes.aeroblade:Aeroblade",
    "aligned": "mpaid.passes.aligned:Aligned",
    "bfree": "mpaid.passes.bfree:BFree",
    "c2pa": "mpaid.passes.c2pa_manifest:C2PA",
    "clide": "mpaid.passes.clide:Clide",
    "community_forensics": "mpaid.passes.community_forensics:CommunityForensics",
    "cure": "mpaid.passes.cure:CuRe",
    "dda": "mpaid.passes.dda:DDA",
    "dwt_dct_watermark": "mpaid.passes.dwt_dct_watermark:DwtDctWatermark",
    "fiser": "mpaid.passes.fiser:FiSeR",
    "fsd": "mpaid.passes.fsd:FSD",
    "nonescape_mini": "mpaid.passes.nonescape_mini:NonescapeMini",
    "omniaid": "mpaid.passes.omniaid:OmniAID",
    "patchcraft": "mpaid.passes.patchcraft:PatchCraft",
    "probe_resnet50": "mpaid.passes.probe_resnet50:ProbeResNet50",
    "qwen3_vl": "mpaid.passes.qwen3_vl:Qwen3VL",
    "veritaspp": "mpaid.passes.veritaspp:VeritasPP",
    "rigid": "mpaid.passes.rigid:Rigid",
    "simlbr": "mpaid.passes.simlbr:SimLBR",
    "smaug": "mpaid.passes.smaug:Smaug",
    "unsigned_metadata": "mpaid.passes.unsigned_metadata:UnsignedMetadata",
}
"""Pass id -> ``"module:Class"``."""

DEFAULT: Final[tuple[str, ...]] = (
    "aeroblade",
    "aligned",
    "bfree",
    "c2pa",
    "clide",
    "community_forensics",
    "cure",
    "dda",
    "dwt_dct_watermark",
    "fiser",
    "fsd",
    "nonescape_mini",
    "omniaid",
    "patchcraft",
    "probe_resnet50",
    "qwen3_vl",
    "rigid",
    "simlbr",
    "smaug",
    "unsigned_metadata",
    "veritaspp",
)
"""The passes ``make eval`` scores and reports, in order."""


def _target(pass_id: str) -> tuple[str, str]:
    try:
        target = PASSES[pass_id]
    except KeyError:
        raise KeyError(f"no pass {pass_id!r}; registered: {sorted(PASSES)}") from None
    module_name, _, class_name = target.partition(":")
    return module_name, class_name


def weights_of(pass_id: str) -> tuple[WeightFile, ...]:
    """The weight files a registered pass loads (its module's ``WEIGHTS``), without loading them."""
    module_name, _ = _target(pass_id)
    found: object = getattr(importlib.import_module(module_name), "WEIGHTS", ())
    if not isinstance(found, tuple) or not all(isinstance(w, WeightFile) for w in found):  # pyright: ignore[reportUnknownVariableType]
        raise TypeError(f"{module_name}.WEIGHTS must be a tuple of WeightFile")
    return tuple(found)  # pyright: ignore[reportUnknownArgumentType]


def load_pass(pass_id: str) -> Pass:
    """A new instance of a registered pass (weights load lazily, on first use)."""
    module_name, class_name = _target(pass_id)
    target = f"{module_name}:{class_name}"
    cls = getattr(importlib.import_module(module_name), class_name)
    instance = cls()
    if not isinstance(instance, Pass):
        raise TypeError(f"{target} does not implement the Pass protocol")
    if instance.meta.id != pass_id:
        raise ValueError(f"{target} has id {instance.meta.id!r}, registered as {pass_id!r}")
    return instance
