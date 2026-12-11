"""The contract every fusion implements (docs/PLAN.md section 3.2).

A fusion turns the results of several passes on one image into one P(AI) and a tri-state verdict
(AI, real or inconclusive). It never looks at the image: it reads only what its component passes
returned, abstentions included. So the harness evaluates a fusion from the score cache, without
running any pass (``scripts/run_eval.py``), and a fusion-only change is re-evaluated in seconds.

A fusion pins its components: each pass by id, version and the score-cache variant it was fitted
on. Refitting it on other versions is a new fusion version. Its result is a
:class:`~mpaid.passes.base.PassResult` of the family ``fusion``, so the score cache, the reports
and the merge gate treat it like any pass; the verdict is in its evidence, under ``"verdict"``.

A minimal fusion::

    class Mean:
        meta = FusionMeta(
            id="mean", version="1", license="Apache-2.0",
            components=(Component("a", "1"), Component("b", "1")),
        )

        def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
            scores = [r.score for r in results.values() if r.score is not None]
            if not scores:
                return self.meta.inconclusive("no component scored")
            p = sum(scores) / len(scores)
            verdict = Verdict.AI if p > 0.9 else Verdict.REAL if p < 0.1 else Verdict.INCONCLUSIVE
            return self.meta.result(p, verdict)
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Final, Protocol, runtime_checkable

from mpaid.passes.base import Family, PassResult

_ID_PATTERN: Final = re.compile(r"[a-z][a-z0-9_]*")
VERDICT_KEY: Final = "verdict"
"""The evidence key that holds a fused result's verdict."""


class Verdict(StrEnum):
    """The tri-state output (docs/PLAN.md section 3.2)."""

    AI = "ai"
    REAL = "real"
    INCONCLUSIVE = "inconclusive"


@dataclass(frozen=True, slots=True)
class Component:
    """One pass a fusion reads: its id, its version and the score-cache variant of its results."""

    pass_id: str
    version: str
    variant: str = ""


@dataclass(frozen=True, slots=True)
class FusionMeta:
    """Static facts about a fusion, declared once per fusion."""

    id: str
    """Stable snake_case identifier, distinct from every pass id."""
    version: str
    """Bump whenever the fusion's logic, parameters or components change."""
    license: str
    components: tuple[Component, ...]

    def __post_init__(self) -> None:
        if not _ID_PATTERN.fullmatch(self.id):
            raise ValueError(f"fusion id must match [a-z][a-z0-9_]*, got {self.id!r}")
        if not self.version.strip():
            raise ValueError(f"{self.id}: version must not be empty")
        if not self.license.strip():
            raise ValueError(f"{self.id}: license must not be empty")
        ids = [c.pass_id for c in self.components]
        if not ids:
            raise ValueError(f"{self.id}: a fusion needs at least one component")
        if len(set(ids)) != len(ids):
            raise ValueError(f"{self.id}: a component pass is listed twice: {ids}")
        if self.id in ids:
            raise ValueError(f"{self.id}: a fusion cannot be one of its own components")

    def result(
        self,
        score: float,
        verdict: Verdict,
        *,
        evidence: Mapping[str, object] | None = None,
        runtime_ms: float = 0.0,
    ) -> PassResult:
        """A fused P(AI) with its verdict."""
        return PassResult(
            pass_id=self.id,
            version=self.version,
            family=Family.FUSION,
            score=score,
            evidence={**(evidence or {}), VERDICT_KEY: Verdict(verdict).value},
            runtime_ms=runtime_ms,
        )

    def inconclusive(
        self,
        reason: str,
        *,
        evidence: Mapping[str, object] | None = None,
        runtime_ms: float = 0.0,
    ) -> PassResult:
        """No score at all (for example, every component abstained): always inconclusive."""
        return PassResult(
            pass_id=self.id,
            version=self.version,
            family=Family.FUSION,
            score=None,
            abstain_reason=reason,
            evidence={**(evidence or {}), VERDICT_KEY: Verdict.INCONCLUSIVE.value},
            runtime_ms=runtime_ms,
        )


def verdict_of(result: PassResult) -> Verdict:
    """The verdict a fused result carries; an error for a result that is not a fusion's."""
    if result.family is not Family.FUSION:
        raise ValueError(f"{result.pass_id} is a pass, not a fusion: it has no verdict")
    raw = result.evidence.get(VERDICT_KEY)
    try:
        verdict = Verdict(str(raw))
    except ValueError:
        raise ValueError(f"{result.pass_id}: evidence has no valid verdict, got {raw!r}") from None
    if result.score is None and verdict is not Verdict.INCONCLUSIVE:
        raise ValueError(f"{result.pass_id}: a result without a score must be inconclusive")
    return verdict


@runtime_checkable
class Fusion(Protocol):
    """A fusion. Construction is cheap; parameters load lazily on first use."""

    @property
    def meta(self) -> FusionMeta: ...

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        """One image: ``results`` holds one result per component pass id, abstentions included.

        Must return a result of this fusion (``meta.result`` or ``meta.inconclusive``), and must
        not raise when every component abstained.
        """
        ...
