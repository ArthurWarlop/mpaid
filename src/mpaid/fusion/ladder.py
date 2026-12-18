"""The size ladder: stacking fusions from a small download to the largest, chosen on ``calib``.

Each rung reads the pixel passes of the rung below plus one, chosen on ``calib`` out-of-fold scores
by gain per downloaded GB, and also the provenance, watermark and metadata passes, which download
nothing (rules and results: ``EXPERIMENTS.md``, 2026-12-18, "A ladder of fusion sizes"). Each rung
is a :class:`~mpaid.fusion.stacker.Design` fitted by ``scripts/fit_fusion.py --fusion ID`` and
measured once on ``val``. People choose one as a profile (:mod:`mpaid.profiles`); the default
fusion stays stacker v2.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Final

from mpaid.fusion.stacker import Design, Stacker


@dataclass(frozen=True, slots=True)
class Rung:
    profile: str
    """The name people choose it by (``mpaid scan --profile NAME``)."""
    summary: str
    design: Design


RUNGS: Final[tuple[Rung, ...]] = ()
"""The rungs, smallest first."""
BY_ID: Final[Mapping[str, Rung]] = {r.design.id: r for r in RUNGS}


def fusion(fusion_id: str) -> Stacker:
    """A new instance of one rung's fusion."""
    return Stacker(design=BY_ID[fusion_id].design)


def __getattr__(name: str) -> Callable[[], Stacker]:
    """``mpaid.fusion.ladder:<rung id>`` in the fusion registry: a factory of that rung."""
    if name in BY_ID:
        return lambda: fusion(name)
    raise AttributeError(name)
