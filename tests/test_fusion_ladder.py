"""Designs other than stacker v2 (mpaid.fusion.stacker.Design), the size ladder and profiles."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from mpaid import cli, paths, profiles
from mpaid.fusion import fit, ladder
from mpaid.fusion import registry as fusions
from mpaid.fusion import stacker as st
from mpaid.fusion.base import Verdict, verdict_of
from mpaid.passes.base import Family, PassMeta, PassResult

SMALL = st.Design(
    "toy_ladder", "1", ("community_forensics", "fiser"), routed=False, versions={"fiser": "2"}
)


def _results(design: st.Design, scores: dict[str, float]) -> dict[str, PassResult]:
    out: dict[str, PassResult] = {}
    for c in design.components:
        meta = PassMeta(id=c.pass_id, version=c.version, family=Family.VFM, license="x")
        s = scores.get(c.pass_id)
        out[c.pass_id] = meta.abstain("nothing") if s is None else meta.result(s)
    return out


def test_stacker_v2_is_a_design_and_keeps_its_components() -> None:
    assert st.STACKER.pixel == st.PIXEL
    assert st.STACKER.components == st.COMPONENTS
    assert st.STACKER.regimes == st.REGIMES
    assert st.Stacker().meta.id == "stacker"
    assert st.STACKER.params_path.name == f"stacker-{st.VERSION}.json"


def test_a_design_routes_by_size_only_with_the_router() -> None:
    with pytest.raises(ValueError, match="routing by size needs"):
        st.Design("x", "1", ("cure", "fiser"))
    with pytest.raises(ValueError, match="no quorum group"):
        st.Design("x", "1", ("cure", "qwen3_vl"), routed=False)
    assert SMALL.regimes == (st.SINGLE,)
    assert SMALL.regime_of({}) == st.SINGLE
    assert SMALL.used(st.SINGLE, ["fiser", "community_forensics", "dda"]) == [
        "community_forensics",
        "fiser",
    ]
    assert [c.version for c in SMALL.components][:2] == ["1", "2"]


def test_an_unrouted_design_fits_loads_and_fuses() -> None:
    rng = np.random.default_rng(3)
    n = 4_000
    labels = np.array([0, 1] * (n // 2), dtype=np.int64)
    scores: dict[str, Any] = {}
    for k, p in enumerate(SMALL.pixel):
        s = 1 / (1 + np.exp(-rng.normal(labels * (1.5 + k), 1.0)))
        s[rng.random(n) < 0.05] = np.nan
        scores[p] = s
    params = fit.fit(
        scores, labels, np.ones(n), list(range(n)), np.zeros(n, dtype=np.bool_), design=SMALL
    )
    assert set(params["regimes"]) == {st.SINGLE}
    assert params["components"][1] == {"pass_id": "fiser", "version": "2", "variant": "mps-fp32"}
    loaded = st.Params.from_json(json.loads(json.dumps(params)), SMALL)
    fusion = st.Stacker(loaded, SMALL)
    assert fusion.meta.id == "toy_ladder"
    sure = fusion.fuse(_results(SMALL, {"community_forensics": 0.999, "fiser": 0.999}))
    assert verdict_of(sure) is Verdict.AI
    assert sure.evidence["regime"] == st.SINGLE
    with pytest.raises(ValueError, match=r"version|other components"):
        st.Params.from_json(params)  # stacker v2 refuses another design's parameters


def test_every_rung_is_a_registered_fusion_reading_one_more_pass() -> None:
    previous: set[str] = set()
    for rung in ladder.RUNGS:
        assert fusions.is_fusion(rung.design.id)
        fusion = fusions.load_fusion(rung.design.id)
        assert isinstance(fusion, st.Stacker)
        assert fusion.design == rung.design
        assert previous < set(rung.design.pixel)
        assert len(set(rung.design.pixel) - previous) == (2 if not previous else 1)
        previous = set(rung.design.pixel)
        assert rung.design.params_path.is_file()


def test_profiles_list_the_default_and_every_rung_smallest_first() -> None:
    found = profiles.profiles()
    assert profiles.DEFAULT in [p.name for p in found]
    assert {p.name for p in found} == {profiles.DEFAULT, *(r.profile for r in ladder.RUNGS)}
    sizes = [p.download_bytes() for p in found]
    assert sizes == sorted(sizes)
    assert profiles.get(profiles.DEFAULT).fusion_id == fusions.DEFAULT[0]
    with pytest.raises(KeyError, match="no profile"):
        profiles.get("enormous")


def test_the_profile_table_shows_numbers_with_intervals() -> None:
    e = {"value": 0.5, "low": 0.4, "high": 0.6, "n": 10}
    numbers = {
        fusions.DEFAULT[0]: {t: {"macro_tpr_at_1pct_fpr": e} for t in profiles.TRACKS}
        | {"metadata": {"macro_tpr_at_1pct_fpr": e, "ai_rate_fake": e, "ai_rate_real": e}}
    }
    table = profiles.table(numbers)
    assert "| `default` (default) |" in table
    assert table.count("50.0 [40.0, 60.0]") == 5


def test_the_shipped_profile_numbers_come_from_val() -> None:
    for fusion_id, numbers in profiles.accuracy().items():
        assert numbers["split"] == "val", fusion_id


def test_profiles_command_and_unknown_profiles(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path))
    assert cli.main(["profiles", "--json"]) == 0
    rows = json.loads(capsys.readouterr().out)
    default = next(r for r in rows if r["profile"] == profiles.DEFAULT)
    assert default["to_download_gb"] == default["download_gb"] > 0
    assert cli.main(["fetch", "--profile", "enormous"]) == 2
    assert "no profile" in capsys.readouterr().err
