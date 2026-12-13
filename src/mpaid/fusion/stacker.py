"""The first fusion: logistic stacking with abstentions, a quorum rule and tri-state verdicts.

Phase 5, step 5 (``docs/PLAN.md`` section 3.2). Fitted on ``calib`` only, by
``scripts/fit_fusion.py``, which writes the parameters this module reads
(``params/stacker-<version>.json``). Gated by the fusion rule (``docs/PLAN.md`` section 5).

- **Two regimes, by input size.** DDA reports whether it had to pad the image (short side below
  its 336 px crop). Most pixel passes are near chance on such small images, so the fusion keeps
  separate parameters for ``small`` and ``large`` inputs, and each regime ranks by its own passes
  (:data:`RANKED`): CuRe and SimLBR on a small input; Community Forensics, CuRe, DDA and FSD on a
  large one. The others are used only when none of these scored. An image DDA did not score (it
  abstains only below its minimum size) is small. FSD is ignored on small inputs, where it is at
  chance: it neither scores nor votes. Every choice was made on ``calib`` out-of-fold scores, by a
  rule fixed beforehand (``EXPERIMENTS.md``, stacker v2 and v3).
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
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path
from typing import Any, Final

from mpaid.fusion.base import Component, FusionMeta, Verdict
from mpaid.passes.base import PassResult

VERSION: Final = "3"
PIXEL: Final = ("community_forensics", "cure", "dda", "fsd", "simlbr")
"""The pixel passes the regression reads, in a fixed order."""
GROUPS: Final[Mapping[str, str]] = {
    "community_forensics": "community_forensics",
    "cure": "pe_core",
    "dda": "dino",
    "fsd": "residuals",
    "simlbr": "dino",
}
"""Independent votes for the quorum: passes of one architecture family share a group (DDA reads
DINOv2 features, SimLBR DINOv3's)."""
SHORT_CIRCUIT: Final = ("c2pa", "dwt_dct_watermark")
DECLARED: Final = "unsigned_metadata"
DECLARED_GROUP: Final = "metadata_label"
PIXEL_VARIANT: Final = "mps-fp32"
VARIANTS: Final[Mapping[str, str]] = {"fsd": "cpu-fp64"}
"""Pixel passes fitted on another score-cache variant than :data:`PIXEL_VARIANT`."""
COMPONENTS: Final = (
    *(Component(p, "1", VARIANTS.get(p, PIXEL_VARIANT)) for p in PIXEL),
    *(Component(p, "1") for p in (*SHORT_CIRCUIT, DECLARED)),
)
EXCLUDED: Final = ("genimage-sd14-test",)
"""Datasets a component was trained on (CuRe: GenImage SD v1.4), left out of the fit and of the
fusion's reports (the contamination ledger, ``docs/PLAN.md`` section 4.3)."""
REGIMES: Final = ("small", "large")
ROUTER: Final = ("dda", "padded")
"""The pass and evidence key that say an input is small (below DDA's 336 px crop)."""
READ: Final[Mapping[str, tuple[str, ...]]] = {
    "small": ("community_forensics", "cure", "dda", "simlbr"),
    "large": PIXEL,
}
"""The pixel passes each regime reads at all: their scores count and they vote."""
RANKED: Final[Mapping[str, tuple[str, ...]]] = {
    "small": ("cure", "simlbr"),
    "large": ("community_forensics", "cure", "dda", "fsd"),
}
"""The passes each regime's regression uses, whenever at least one of them scored."""
QUORUM: Final = 2
VOTE_FPR: Final = 0.05
AI_FPR: Final = 0.01
REAL_FNR: Final = 0.01
CLIP: Final = 10.0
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


def used(regime: str, scored: Sequence[str]) -> list[str]:
    """The pixel passes whose regression a ``regime`` input uses, of those that ``scored``."""
    read = sorted(p for p in scored if p in READ[regime])
    return [p for p in read if p in RANKED[regime]] or read


def subsets(regime: str) -> set[str]:
    """The keys of every regression ``regime`` needs."""
    read = READ[regime]
    every = [[p for i, p in enumerate(read) if mask >> i & 1] for mask in range(1, 2 ** len(read))]
    return {subset_key(used(regime, s)) for s in every}


def regime_of(results: Mapping[str, PassResult]) -> str:
    """``small`` or ``large``, from the router's evidence (``small`` if it did not score)."""
    router = results.get(ROUTER[0])
    if router is None or router.score is None:
        return "small"
    return "small" if router.evidence.get(ROUTER[1]) else "large"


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
    def from_json(cls, name: str, data: Mapping[str, Any]) -> Regime:
        models = {
            key: Model(
                weights={str(p): float(w) for p, w in m["weights"].items()},
                bias=float(m["bias"]),
                platt=(float(m["platt"][0]), float(m["platt"][1])),
            )
            for key, m in data["models"].items()
        }
        if set(models) != subsets(name):
            raise ValueError(
                f"{name}: parameters need one model per subset {sorted(subsets(name))}"
            )
        for key, model in models.items():
            if subset_key(list(model.weights)) != key:
                raise ValueError(f"{name}: model {key} has weights for {sorted(model.weights)}")
        votes = {str(p): float(t) for p, t in data["votes"].items()}
        if set(votes) != set(READ[name]):
            raise ValueError(f"{name}: parameters need a vote threshold for each of {READ[name]}")
        ai, real = float(data["thresholds"]["ai"]), float(data["thresholds"]["real"])
        if not 0.0 <= real <= ai <= 1.0:
            raise ValueError(f"{name}: thresholds out of order: real {real}, ai {ai}")
        return cls(models, votes, ai, real)


@dataclass(frozen=True, slots=True)
class Params:
    regimes: Mapping[str, Regime]

    @classmethod
    def from_json(cls, data: Mapping[str, Any]) -> Params:
        if data.get("version") != VERSION:
            raise ValueError(f"parameters are for version {data.get('version')}, not {VERSION}")
        pinned = [Component(**c) for c in data["components"]]
        if tuple(pinned) != COMPONENTS:
            raise ValueError(f"parameters were fitted on other components: {pinned}")
        if set(data["regimes"]) != set(REGIMES):
            raise ValueError(f"parameters need the regimes {REGIMES}")
        return cls({name: Regime.from_json(name, data["regimes"][name]) for name in REGIMES})


class Stacker:
    """The first fusion (see the module docstring)."""

    meta = FusionMeta(
        id="stacker",
        version=VERSION,
        license="Apache-2.0 (MPAID code; parameters fitted on calib)",
        components=COMPONENTS,
    )

    def __init__(self, params: Params | None = None) -> None:
        self._given = params

    @cached_property
    def params(self) -> Params:
        if self._given is not None:
            return self._given
        path = PARAMS_DIR / f"stacker-{VERSION}.json"
        return Params.from_json(json.loads(path.read_text(encoding="utf-8")))

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        regime = regime_of(results)
        params = self.params.regimes[regime]
        z = {
            p: logit(score)
            for p in READ[regime]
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
            use = used(regime, list(z))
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
