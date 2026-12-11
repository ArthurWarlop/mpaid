"""Tests for the pass contract in mpaid.passes.base."""

from __future__ import annotations

import io
import json
import math
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import Family, Input, Pass, PassMeta, PassResult

META = PassMeta(id="toy_pass", version="1", family=Family.FORENSIC, license="Apache-2.0")


def tiny_image(size: tuple[int, int] = (16, 16)) -> LoadedImage:
    buffer = io.BytesIO()
    Image.new("RGB", size, (10, 20, 30)).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


class ToyPass:
    """Scores mean brightness; abstains on images smaller than 8 px."""

    meta = META

    def run(self, image: LoadedImage) -> PassResult:
        side = min(image.width, image.height)
        if side < 8:
            return self.meta.abstain("image smaller than 8 px", evidence={"min_side": side})
        mean = float(image.rgb.mean())
        return self.meta.result(mean / 255.0, evidence={"mean": mean})


def test_family_identifiers_are_stable() -> None:
    assert [family.value for family in Family] == [
        "provenance",
        "watermark",
        "forensic",
        "artifact",
        "frequency",
        "reconstruction",
        "vfm",
        "zero_shot",
        "mllm",
        "fusion",
    ]


def test_a_toy_pass_satisfies_the_protocol_and_scores() -> None:
    toy = ToyPass()
    assert isinstance(toy, Pass)
    result = toy.run(tiny_image())
    assert (result.pass_id, result.version, result.family) == ("toy_pass", "1", Family.FORENSIC)
    assert result.score == pytest.approx(20 / 255)
    assert not result.abstained
    assert result.abstain_reason is None


def test_a_toy_pass_abstains_with_a_reason() -> None:
    result = ToyPass().run(tiny_image((4, 4)))
    assert result.abstained
    assert result.score is None
    assert result.abstain_reason == "image smaller than 8 px"
    assert result.evidence == {"min_side": 4}


def test_meta_defaults_are_offline_and_pixel_based() -> None:
    assert META.needs_network is False
    assert META.min_memory_gb == 0.0
    assert META.inputs == frozenset({Input.PIXELS})


def test_results_round_trip_through_json() -> None:
    result = META.result(0.25, evidence={"regions": [1, 2], "issuer": "x"}, runtime_ms=3.5)
    assert json.loads(json.dumps(result.to_dict())) == {
        "pass_id": "toy_pass",
        "version": "1",
        "family": "forensic",
        "score": 0.25,
        "abstain_reason": None,
        "evidence": {"regions": [1, 2], "issuer": "x"},
        "runtime_ms": 3.5,
    }


@pytest.mark.parametrize("score", [-0.01, 1.01, math.nan, math.inf])
def test_scores_must_be_probabilities(score: float) -> None:
    with pytest.raises(ValueError, match=r"score must be in \[0, 1\]"):
        META.result(score)


def test_numpy_scores_become_plain_floats() -> None:
    result = META.result(np.float32(0.5))  # pyright: ignore[reportArgumentType]
    assert type(result.score) is float
    assert result.score == 0.5


def test_an_abstention_needs_a_reason() -> None:
    with pytest.raises(ValueError, match="abstain_reason"):
        PassResult(pass_id="p", version="1", family=Family.VFM, score=None)
    with pytest.raises(ValueError, match="abstain_reason"):
        META.abstain("   ")


def test_a_scored_result_cannot_carry_an_abstain_reason() -> None:
    with pytest.raises(ValueError, match="cannot have an abstain_reason"):
        PassResult(pass_id="p", version="1", family=Family.VFM, score=0.5, abstain_reason="why")


@pytest.mark.parametrize(
    "evidence",
    [{"value": np.float32(1.0)}, {"value": math.nan}, {"value": {1, 2}}],
    ids=["numpy-scalar", "nan", "set"],
)
def test_evidence_must_be_plain_json(evidence: dict[str, object]) -> None:
    with pytest.raises(ValueError, match="JSON-serializable"):
        META.result(0.5, evidence=evidence)


def test_evidence_is_copied_on_creation() -> None:
    evidence = {"a": 1}
    result = META.result(0.5, evidence=evidence)
    evidence["a"] = 2
    assert result.evidence == {"a": 1}


def test_negative_runtime_is_rejected() -> None:
    with pytest.raises(ValueError, match="runtime_ms"):
        META.result(0.5, runtime_ms=-1.0)


def test_family_and_input_strings_are_coerced() -> None:
    meta = PassMeta(
        id="p",
        version="1",
        family="vfm",  # pyright: ignore[reportArgumentType]
        license="MIT",
        inputs=frozenset({"file_bytes"}),  # pyright: ignore[reportArgumentType]
    )
    assert meta.family is Family.VFM
    assert meta.inputs == frozenset({Input.FILE_BYTES})


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"id": "Bad-Id"}, "pass id"),
        ({"id": "1pass"}, "pass id"),
        ({"version": " "}, "version"),
        ({"license": ""}, "license"),
        ({"min_memory_gb": -1.0}, "min_memory_gb"),
        ({"inputs": frozenset()}, "inputs"),
        ({"family": "magic"}, "magic"),
    ],
)
def test_invalid_meta_is_rejected(overrides: dict[str, Any], message: str) -> None:
    fields: dict[str, Any] = {"id": "p", "version": "1", "family": Family.VFM, "license": "MIT"}
    with pytest.raises(ValueError, match=message):
        PassMeta(**(fields | overrides))
