"""The fusion contract (mpaid.fusion.base) and registry (mpaid.fusion.registry)."""

from __future__ import annotations

from collections.abc import Mapping

import pytest

from mpaid.fusion import registry
from mpaid.fusion.base import Component, Fusion, FusionMeta, Verdict, verdict_of
from mpaid.passes import registry as passes
from mpaid.passes.base import Family, PassMeta, PassResult

META = FusionMeta(
    id="toy_fusion", version="1", license="Apache-2.0", components=(Component("a", "1", "cpu"),)
)


class Toy:
    meta = META

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        score = results["a"].score
        if score is None:
            return self.meta.inconclusive("no component scored")
        return self.meta.result(score, Verdict.AI if score > 0.5 else Verdict.REAL)


def test_a_fused_result_carries_its_verdict_and_the_fusion_family() -> None:
    a = PassMeta(id="a", version="1", family=Family.VFM, license="x")
    fused = Toy().fuse({"a": a.result(0.9)})
    assert isinstance(Toy(), Fusion)
    assert (fused.pass_id, fused.version, fused.family) == ("toy_fusion", "1", Family.FUSION)
    assert verdict_of(fused) is Verdict.AI
    empty = Toy().fuse({"a": a.abstain("too small")})
    assert empty.score is None
    assert verdict_of(empty) is Verdict.INCONCLUSIVE
    with pytest.raises(ValueError, match="is a pass"):
        verdict_of(a.result(0.9))


def test_a_verdict_must_be_valid_and_agree_with_the_score() -> None:
    bad = PassResult("f", "1", Family.FUSION, 0.5, evidence={"verdict": "maybe"})
    with pytest.raises(ValueError, match="no valid verdict"):
        verdict_of(bad)
    unscored = PassResult("f", "1", Family.FUSION, None, "why", evidence={"verdict": "ai"})
    with pytest.raises(ValueError, match="must be inconclusive"):
        verdict_of(unscored)


@pytest.mark.parametrize(
    ("fields", "message"),
    [
        ({"id": "Bad"}, "fusion id"),
        ({"version": " "}, "version"),
        ({"license": ""}, "license"),
        ({"components": ()}, "at least one component"),
        ({"components": (Component("a", "1"), Component("a", "2"))}, "listed twice"),
        ({"components": (Component("toy_fusion", "1"),)}, "own components"),
    ],
)
def test_fusion_meta_is_validated(fields: dict[str, object], message: str) -> None:
    base: dict[str, object] = {
        "id": "toy_fusion",
        "version": "1",
        "license": "MIT",
        "components": (Component("a", "1"),),
    }
    with pytest.raises(ValueError, match=message):
        FusionMeta(**{**base, **fields})  # type: ignore[arg-type]


def test_registered_fusions_load_and_never_reuse_a_pass_id() -> None:
    assert set(registry.DEFAULT) <= set(registry.FUSIONS)
    assert not set(registry.FUSIONS) & set(passes.PASSES)
    for fusion_id in registry.FUSIONS:
        fusion = registry.load_fusion(fusion_id)
        assert fusion.meta.id == fusion_id
        for c in fusion.meta.components:
            assert c.pass_id in passes.PASSES
    with pytest.raises(KeyError, match="no fusion"):
        registry.load_fusion("nope")
