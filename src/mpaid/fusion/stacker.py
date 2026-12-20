"""The first fusion: logistic stacking with abstentions, a quorum rule and tri-state verdicts.

Phase 5, step 5 (``docs/PLAN.md`` section 3.2). Fitted on ``calib`` only, by
``scripts/fit_fusion.py``, which writes the parameters this module reads
(``params/stacker-<version>.json``). Gated by the fusion rule (``docs/PLAN.md`` section 5).

- **Two regimes, by input size.** DDA reports whether it had to pad the image (short side below
  its 336 px crop). Most pixel passes are near chance on such small images, where only CuRe is
  well above it, so the fusion keeps separate parameters for ``small`` and ``large`` inputs. On a
  small input it uses CuRe alone whenever CuRe scored: it then ranks exactly like CuRe, but
  calibrated. An image DDA did not score (it abstains only below its minimum size) is small.
  Both choices were made on ``calib`` out-of-fold scores, before any ``val`` run of this
  version: on small inputs no other pass added a point on both 256 px tracks, and B-Free added
  nothing anywhere (so it is not a component; version 1 used it).
- **Score.** Each pixel pass's P(AI) becomes a logit, clipped to +-10. A logistic regression on
  those logits gives P(AI). Missing values are first-class: one regression is fitted for every
  subset of pixel passes a regime can use, and an image uses the one for the passes that scored
  it, so an abstention never stands in for a guessed value. Each regression is followed by Platt
  scaling fitted on its out-of-fold logits (5 folds by group), the explicit calibration step;
  isotonic regression is not used, because its plateaus would tie scores at the operating
  threshold.
- **Provenance and watermarks.** The ``c2pa`` and ``dwt_dct_watermark`` passes only score a
  positive: a signed AI declaration, or a public watermark at a threshold set for no chance
  matches. Either decides "AI" on its own (a short-circuit, named in the evidence). The
  ``unsigned_metadata`` pass reads labels anyone can write, so it is one vote, not a verdict.
  The fused score is the highest of the pixel P(AI) and these passes' own designed scores. Their
  absence never lowers the score and never decides "real".
- **Quorum.** "AI" needs agreement from at least two independent groups (``GROUPS``: one per
  architecture family). A pixel pass votes when its score is above its own threshold at
  :data:`VOTE_FPR` false positives on ``calib``'s real images of the regime; an unsigned AI label
  is a vote of its own. The quorum shapes the verdict, not the score.
- **Tri-state.** "AI" when the fused score is above the regime's threshold at 1% FPR on
  ``calib``'s real images and the quorum holds (or a short-circuit fired); "real" when it is
  below the score under which at most 1% of the regime's ``calib`` fakes fall and no provenance
  or watermark pass fired; otherwise inconclusive. Both thresholds come from out-of-fold scores.
  All-missing inputs are inconclusive, with no score.
"""

# NumPy's stubs leave several overloads partially unknown, which strict mode reports.
# pyright: reportUnknownMemberType=false, reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false

from __future__ import annotations

import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any, Final

from mpaid.fusion.base import Component, FusionMeta, Verdict
from mpaid.passes.base import PassResult

VERSION: Final = "7"
PIXEL: Final = ("community_forensics", "cure", "dda", "fiser", "smaug")
"""The pixel passes the regression reads, in a fixed order."""
GROUPS: Final[Mapping[str, str]] = {
    "bfree": "dinov2",
    "community_forensics": "community_forensics",
    "cure": "pe_core",
    "dda": "dinov2",
    "fiser": "dinov3",
    "nonescape_mini": "efficientnet",
    "patchcraft": "patchcraft",
    "smaug": "embeddinggemma",
}
"""Independent votes for the quorum: passes of one architecture family share a group."""
SHORT_CIRCUIT: Final = ("c2pa", "dwt_dct_watermark")
DECLARED: Final = "unsigned_metadata"
DECLARED_GROUP: Final = "metadata_label"
PIXEL_VARIANT: Final = "mps-fp32"
PIXEL_VERSIONS: Final[Mapping[str, str]] = {"fiser": "2"}
"""Pixel pass versions other than ``"1"``."""
COMPONENTS: Final = (
    *(Component(p, PIXEL_VERSIONS.get(p, "1"), PIXEL_VARIANT) for p in PIXEL),
    *(Component(p, "1") for p in (*SHORT_CIRCUIT, DECLARED)),
)
EXCLUDED: Final = ("genimage-sd14-test",)
"""Datasets a component was trained on (CuRe: GenImage SD v1.4), left out of the fit and of the
fusion's reports (the contamination ledger, ``docs/PLAN.md`` section 4.3)."""
REGIMES: Final = ("small", "large")
SINGLE: Final = "all"
"""The one regime of a design that does not route inputs by size (:attr:`Design.routed`)."""
ROUTER: Final = ("dda", "padded")
"""The pass and evidence key that say an input is small (below DDA's 336 px crop)."""
SMALL_FIRST: Final = "cure"
"""On a small input, the regression uses this pass alone whenever it scored."""
QUORUM: Final = 2
VOTE_FPR: Final = 0.05
AI_FPR: Final = 0.01
REAL_FNR: Final = 0.01
CLIP: Final = 10.0
MARGIN_SETS: Final = ("human-art", "phone-photo", "rrdataset real")
"""Slices of ``calib``'s real images that stand in for unseen sources when the AI threshold is
fitted: each is held out of a refit in turn, and the threshold is raised until at most
:data:`AI_FPR` of it is called AI (:func:`mpaid.fusion.fit.margin`)."""
PARAMS_DIR: Final = Path(__file__).resolve().parent / "params"


def logit(p: float) -> float:
    """The logit of a P(AI), clipped to +-:data:`CLIP` (scores of exactly 0 or 1 included)."""
    p = min(max(p, 1e-12), 1 - 1e-12)
    return max(-CLIP, min(CLIP, math.log(p / (1 - p))))


def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-x)) if x >= 0 else math.exp(x) / (1 + math.exp(x))


def subset_key(passes: Sequence[str]) -> str:
    """The parameters' key of a subset of pixel passes: their ids, sorted, joined by ``+``."""
    return "+".join(sorted(passes))


@dataclass(frozen=True, slots=True)
class Design:
    """What one stacking fusion reads and how it routes its inputs.

    Stacker v2 is one design (:data:`STACKER`); each rung of the size ladder
    (:mod:`mpaid.fusion.ladder`) is another, fitted the same way on its own passes.
    """

    id: str
    version: str
    pixel: tuple[str, ...]
    """The pixel passes the regression reads, in a fixed order."""
    routed: bool = True
    """Separate parameters for small and large inputs (needs DDA, the router); else one set."""
    small_first: tuple[str, ...] = ()
    """On a small input, the regression uses only these passes whenever one of them scored."""
    versions: Mapping[str, str] = field(default_factory=dict[str, str])
    """Pixel pass versions other than ``"1"``."""
    license: str = "Apache-2.0 (MPAID code; parameters fitted on calib)"

    def __post_init__(self) -> None:
        unknown = [p for p in self.pixel if p not in GROUPS]
        if unknown:
            raise ValueError(f"{self.id}: no quorum group for {unknown}")
        if self.routed and ROUTER[0] not in self.pixel:
            raise ValueError(f"{self.id}: routing by size needs {ROUTER[0]!r}")

    @property
    def components(self) -> tuple[Component, ...]:
        return (
            *(Component(p, self.versions.get(p, "1"), PIXEL_VARIANT) for p in self.pixel),
            *(Component(p, "1") for p in (*SHORT_CIRCUIT, DECLARED)),
        )

    @property
    def regimes(self) -> tuple[str, ...]:
        return REGIMES if self.routed else (SINGLE,)

    @property
    def params_path(self) -> Path:
        return PARAMS_DIR / f"{self.id}-{self.version}.json"

    def used(self, regime: str, scored: Sequence[str]) -> list[str]:
        """The pixel passes whose regression a ``regime`` input uses, of those that ``scored``."""
        read = sorted(p for p in scored if p in self.pixel)
        if regime == "small" and self.small_first:
            return [p for p in read if p in self.small_first] or read
        return read

    def subsets(self, regime: str) -> set[str]:
        """The keys of every regression ``regime`` needs."""
        n = len(self.pixel)
        every = [[p for i, p in enumerate(self.pixel) if mask >> i & 1] for mask in range(1, 2**n)]
        return {subset_key(self.used(regime, s)) for s in every}

    def regime_of(self, results: Mapping[str, PassResult]) -> str:
        """``small`` or ``large`` from the router's evidence (``small`` if it did not score)."""
        if not self.routed:
            return SINGLE
        router = results.get(ROUTER[0])
        if router is None or router.score is None:
            return "small"
        return "small" if router.evidence.get(ROUTER[1]) else "large"


STACKER: Final = Design(
    "stacker", VERSION, PIXEL, small_first=(SMALL_FIRST,), versions=PIXEL_VERSIONS
)
"""Stacker v7, the default fusion candidate."""


def used(regime: str, scored: Sequence[str]) -> list[str]:
    """:meth:`Design.used` of stacker v2."""
    return STACKER.used(regime, scored)


def subsets(regime: str) -> set[str]:
    """:meth:`Design.subsets` of stacker v2."""
    return STACKER.subsets(regime)


def regime_of(results: Mapping[str, PassResult]) -> str:
    """:meth:`Design.regime_of` of stacker v2."""
    return STACKER.regime_of(results)


@dataclass(frozen=True, slots=True)
class Model:
    """One subset's regression and its Platt scaling: P(AI) = sigmoid(a * (b + w.z) + c)."""

    weights: Mapping[str, float]
    bias: float
    platt: tuple[float, float]

    def probability(self, z: Mapping[str, float]) -> float:
        raw = self.bias + sum(w * z[p] for p, w in self.weights.items())
        a, c = self.platt
        return sigmoid(a * raw + c)


@dataclass(frozen=True, slots=True)
class Regime:
    """The parameters of one input regime."""

    models: Mapping[str, Model]
    votes: Mapping[str, float]
    """Per pixel pass, the P(AI) above which it votes AI."""
    ai_threshold: float
    real_threshold: float

    @classmethod
    def from_json(cls, name: str, data: Mapping[str, Any], design: Design | None = None) -> Regime:
        design = design or STACKER
        models = {
            key: Model(
                weights={str(p): float(w) for p, w in m["weights"].items()},
                bias=float(m["bias"]),
                platt=(float(m["platt"][0]), float(m["platt"][1])),
            )
            for key, m in data["models"].items()
        }
        if set(models) != design.subsets(name):
            raise ValueError(
                f"{name}: parameters need one model per subset {sorted(design.subsets(name))}"
            )
        for key, model in models.items():
            if subset_key(list(model.weights)) != key:
                raise ValueError(f"{name}: model {key} has weights for {sorted(model.weights)}")
        votes = {str(p): float(t) for p, t in data["votes"].items()}
        if set(votes) != set(design.pixel):
            raise ValueError(f"{name}: parameters need a vote threshold for each of {design.pixel}")
        ai, real = float(data["thresholds"]["ai"]), float(data["thresholds"]["real"])
        if not 0.0 <= real <= ai <= 1.0:
            raise ValueError(f"{name}: thresholds out of order: real {real}, ai {ai}")
        return cls(models, votes, ai, real)


@dataclass(frozen=True, slots=True)
class Params:
    regimes: Mapping[str, Regime]

    @classmethod
    def from_json(cls, data: Mapping[str, Any], design: Design | None = None) -> Params:
        design = design or STACKER
        if data.get("version") != design.version:
            raise ValueError(
                f"parameters are for version {data.get('version')}, not {design.version}"
            )
        pinned = [Component(**c) for c in data["components"]]
        if tuple(pinned) != design.components:
            raise ValueError(f"parameters were fitted on other components: {pinned}")
        if set(data["regimes"]) != set(design.regimes):
            raise ValueError(f"parameters need the regimes {design.regimes}")
        return cls(
            {name: Regime.from_json(name, data["regimes"][name], design) for name in design.regimes}
        )


class Stacker:
    """A stacking fusion of one :class:`Design` (see the module docstring); v2 by default."""

    def __init__(self, params: Params | None = None, design: Design | None = None) -> None:
        self.design = design or STACKER
        self.meta = FusionMeta(
            id=self.design.id,
            version=self.design.version,
            license=self.design.license,
            components=self.design.components,
        )
        self._given = params

    @cached_property
    def params(self) -> Params:
        if self._given is not None:
            return self._given
        text = self.design.params_path.read_text(encoding="utf-8")
        return Params.from_json(json.loads(text), self.design)

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        design = self.design
        regime = design.regime_of(results)
        params = self.params.regimes[regime]
        z = {
            p: logit(score)
            for p in design.pixel
            if (r := results.get(p)) is not None and (score := r.score) is not None
        }
        fired = [
            p for p in SHORT_CIRCUIT if (r := results.get(p)) is not None and r.score is not None
        ]
        declared_result = results.get(DECLARED)
        declared = None if declared_result is None else declared_result.score
        candidates: list[float] = []
        evidence: dict[str, object] = {"regime": regime, "pixel_passes": sorted(z)}
        if z:
            use = design.used(regime, list(z))
            pixel = params.models[subset_key(use)].probability(z)
            evidence["model"] = subset_key(use)
            candidates.append(pixel)
            evidence["pixel_p_ai"] = round(pixel, 6)
        candidates += [s for p in fired if (s := results[p].score) is not None]
        if declared is not None:
            candidates.append(declared)
        if not candidates:
            return self.meta.inconclusive("no component scored", evidence=evidence)

        score = max(candidates)
        groups = sorted({GROUPS[p] for p in z if float(results[p].score or 0.0) > params.votes[p]})
        if declared is not None:
            groups.append(DECLARED_GROUP)
        evidence["votes"] = groups
        if fired:
            evidence["short_circuit"] = fired
            verdict = Verdict.AI
        elif score > params.ai_threshold and len(groups) >= QUORUM:
            verdict = Verdict.AI
        elif score < params.real_threshold and declared is None:
            verdict = Verdict.REAL
        else:
            verdict = Verdict.INCONCLUSIVE
            if score > params.ai_threshold:
                evidence["quorum"] = f"{len(groups)} of {QUORUM} independent votes"
        return self.meta.result(score, verdict, evidence=evidence)
