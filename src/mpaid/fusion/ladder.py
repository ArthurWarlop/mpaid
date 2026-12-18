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


def _rung(k: int, profile: str, summary: str, pixel: tuple[str, ...]) -> Rung:
    design = Design(f"ladder_{k}", "1", pixel, routed=False, versions={"fiser": "2"})
    return Rung(profile, summary, design)


# Chosen on calib on 2026-12-18 by the rules written down before (EXPERIMENTS.md). None of the
# rungs reads DDA, so none routes small and large inputs apart.
RUNGS: Final[tuple[Rung, ...]] = (
    _rung(1, "tiny", "nonescape mini and PatchCraft", ("nonescape_mini", "patchcraft")),
    _rung(
        2,
        "small",
        "tiny plus Community Forensics",
        ("community_forensics", "nonescape_mini", "patchcraft"),
    ),
    _rung(
        3,
        "medium",
        "small plus FiSeR",
        ("community_forensics", "fiser", "nonescape_mini", "patchcraft"),
    ),
    _rung(
        4,
        "large",
        "medium plus Smaug",
        ("community_forensics", "smaug", "fiser", "nonescape_mini", "patchcraft"),
    ),
    _rung(
        5,
        "xlarge",
        "large plus CuRe",
        ("community_forensics", "cure", "smaug", "fiser", "nonescape_mini", "patchcraft"),
    ),
)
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
