"""The contract every detection pass implements (docs/PLAN.md section 3.1).

A pass looks at one image and returns either P(AI) in [0, 1] or an abstention, together
with human-readable evidence. Passes never produce the final verdict: fusion does.

A minimal pass::

    class MyPass:
        meta = PassMeta(id="my_pass", version="1", family=Family.FORENSIC, license="Apache-2.0")

        def run(self, image: LoadedImage) -> PassResult:
            if image.width < 64:
                return self.meta.abstain("image smaller than 64 px")
            return self.meta.result(0.12, evidence={"residual_energy": 0.3})
"""

from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Final, Protocol, runtime_checkable

from mpaid.image import LoadedImage

_ID_PATTERN: Final = re.compile(r"[a-z][a-z0-9_]*")


class Family(StrEnum):
    """Pass families, in pipeline order. The values are stable identifiers."""

    PROVENANCE = "provenance"
    WATERMARK = "watermark"
    FORENSIC = "forensic"
    ARTIFACT = "artifact"
    FREQUENCY = "frequency"
    RECONSTRUCTION = "reconstruction"
    VFM = "vfm"
    ZERO_SHOT = "zero_shot"
    MLLM = "mllm"
    FUSION = "fusion"
    """Not a pass: the combined result of several passes (:mod:`mpaid.fusion`)."""


class Input(StrEnum):
    """What a pass reads from a :class:`~mpaid.image.LoadedImage`."""

    PIXELS = "pixels"
    """The decoded RGB pixels."""
    FILE_BYTES = "file_bytes"
    """The original file: container, metadata, embedded manifests, compressed stream."""


@dataclass(frozen=True, slots=True)
class PassMeta:
    """Static facts about a pass, declared once per pass."""

    id: str
    """Stable snake_case identifier, such as ``"c2pa"`` or ``"synthid_spectral"``."""
    version: str
    """Bump whenever weights, logic or preprocessing change: part of the score-cache key."""
    family: Family
    license: str
    """License of the code and weights the pass uses, as recorded in ``registry/``."""
    needs_network: bool = False
    """Online passes are opt-in, off by default, and labelled online in reports."""
    min_memory_gb: float = 0.0
    inputs: frozenset[Input] = frozenset({Input.PIXELS})

    def __post_init__(self) -> None:
        if not _ID_PATTERN.fullmatch(self.id):
            raise ValueError(f"pass id must match [a-z][a-z0-9_]*, got {self.id!r}")
        if not self.version.strip():
            raise ValueError(f"{self.id}: version must not be empty")
        if not self.license.strip():
            raise ValueError(f"{self.id}: license must not be empty (record it in registry/)")
        if not (math.isfinite(self.min_memory_gb) and self.min_memory_gb >= 0):
            raise ValueError(f"{self.id}: min_memory_gb must be >= 0, got {self.min_memory_gb}")
        if not self.inputs:
            raise ValueError(f"{self.id}: inputs must not be empty")
        object.__setattr__(self, "family", Family(self.family))
        object.__setattr__(self, "inputs", frozenset(Input(i) for i in self.inputs))

    def result(
        self,
        score: float,
        *,
        evidence: Mapping[str, object] | None = None,
        runtime_ms: float = 0.0,
    ) -> PassResult:
        """A scored result for this pass: ``score`` is P(AI) in [0, 1]."""
        return PassResult(
            pass_id=self.id,
            version=self.version,
            family=self.family,
            score=score,
            evidence={} if evidence is None else evidence,
            runtime_ms=runtime_ms,
        )

    def abstain(
        self,
        reason: str,
        *,
        evidence: Mapping[str, object] | None = None,
        runtime_ms: float = 0.0,
    ) -> PassResult:
        """An abstention: the input is outside what this pass can judge."""
        return PassResult(
            pass_id=self.id,
            version=self.version,
            family=self.family,
            score=None,
            abstain_reason=reason,
            evidence={} if evidence is None else evidence,
            runtime_ms=runtime_ms,
        )


@dataclass(frozen=True, slots=True)
class PassResult:
    """What one pass found in one image.

    Exactly one of ``score`` and ``abstain_reason`` is set. ``evidence`` must be
    JSON-serializable, because it goes into the score cache and the evidence report.
    """

    pass_id: str
    version: str
    family: Family
    score: float | None
    """P(AI) in [0, 1], or ``None`` when the pass abstains."""
    abstain_reason: str | None = None
    evidence: Mapping[str, object] = field(default_factory=dict[str, object])
    runtime_ms: float = 0.0

    def __post_init__(self) -> None:
        object.__setattr__(self, "family", Family(self.family))
        if self.score is None:
            if self.abstain_reason is None or not self.abstain_reason.strip():
                raise ValueError(f"{self.pass_id}: an abstention needs an abstain_reason")
        else:
            if self.abstain_reason is not None:
                raise ValueError(f"{self.pass_id}: a scored result cannot have an abstain_reason")
            score = float(self.score)  # also turns numpy scalars into plain floats
            if not (math.isfinite(score) and 0.0 <= score <= 1.0):
                raise ValueError(f"{self.pass_id}: score must be in [0, 1], got {self.score!r}")
            object.__setattr__(self, "score", score)

        runtime_ms = float(self.runtime_ms)
        if not (math.isfinite(runtime_ms) and runtime_ms >= 0.0):
            raise ValueError(f"{self.pass_id}: runtime_ms must be >= 0, got {self.runtime_ms!r}")
        object.__setattr__(self, "runtime_ms", runtime_ms)

        evidence = dict(self.evidence)
        try:
            json.dumps(evidence, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"{self.pass_id}: evidence must be JSON-serializable without NaN or infinity "
                f"(convert numpy values with float(), int() or .tolist()): {exc}"
            ) from exc
        object.__setattr__(self, "evidence", evidence)

    @property
    def abstained(self) -> bool:
        return self.score is None

    def to_dict(self) -> dict[str, object]:
        """A plain, JSON-serializable dict, for the score cache and reports."""
        return {
            "pass_id": self.pass_id,
            "version": self.version,
            "family": self.family.value,
            "score": self.score,
            "abstain_reason": self.abstain_reason,
            "evidence": dict(self.evidence),
            "runtime_ms": self.runtime_ms,
        }


@runtime_checkable
class Pass(Protocol):
    """A detection pass. Construction is cheap; weights load lazily on first use."""

    @property
    def meta(self) -> PassMeta: ...

    def run(self, image: LoadedImage) -> PassResult:
        """Score one image, or abstain. Must not raise on unusual but valid images."""
        ...
