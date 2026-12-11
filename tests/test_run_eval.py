"""``scripts/run_eval.py --scores`` writes the parquets ``scripts/gate.py`` reads."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
from collections.abc import Mapping
from pathlib import Path
from types import ModuleType
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.cache import ScoreCache
from mpaid.data import manifest as mf
from mpaid.eval import scoring, slices
from mpaid.fusion.base import Component, FusionMeta, Verdict
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.paths import DATA_ROOT_ENV_VAR

REPO = Path(__file__).resolve().parent.parent


def _script(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / f"{name}.py")
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Brightness:
    """A toy pass: mean brightness as P(AI), times ``gain``; abstains on tiny images."""

    def __init__(self, version: str = "1", gain: float = 1.0) -> None:
        self.meta = PassMeta(id="brightness", version=version, family=Family.FORENSIC, license="x")
        self.gain = gain
        self.calls = 0

    def run(self, image: LoadedImage) -> PassResult:
        self.calls += 1
        if image.width < 8:
            return self.meta.abstain("too small")
        return self.meta.result(self.gain * float(image.rgb.mean()) / 255)


def _png(value: int, size: int = 16) -> bytes:
    buf = io.BytesIO()
    Image.fromarray(np.full((size, size, 3), value, dtype=np.uint8)).save(buf, "PNG")
    return buf.getvalue()


def _world(root: Path, track: str) -> slices.Table:
    """A tiny split on one track: six readable images and one the pass abstains on."""
    values = [10, 60, 110, 160, 210, 250]
    images = [_png(v + (track == "clean")) for v in values] + [_png(5, size=4)]
    labels = ["real", "real", "real", "fake", "fake", "fake", "fake"]
    rows: list[dict[str, Any]] = [
        {
            "image_id": f"id{i}",
            "sha256": hashlib.sha256(data).hexdigest(),
            "dataset": "ds",
            "container": f"f{i}.png",
            "member": None,
            "row": None,
            "label": label,
            "role": "seen",
            "family": "fam" if label == "fake" else None,
            "source": "src" if label == "real" else None,
            "hard_negative": None,
            "group": i,
            "ops": [],
        }
        for i, (data, label) in enumerate(zip(images, labels, strict=True))
    ]
    pa, pq = mf.arrow()
    folder = root / "derived" / track / "val"
    folder.mkdir(parents=True)
    pq.write_table(
        pa.table({"image_id": [r["image_id"] for r in rows], "data": images}),
        folder / "ds.parquet",
    )
    return slices._table("val", track, rows)


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, Any]:
    monkeypatch.setenv(DATA_ROOT_ENV_VAR, str(tmp_path / "data"))
    tables = {t: _world(tmp_path / "data", t) for t in ("robust", "clean")}
    module = _script("run_eval")
    current = {"pass": Brightness()}
    monkeypatch.setattr(module.registry, "load_pass", lambda _id: current["pass"])
    monkeypatch.setattr(module.slices, "load", lambda _m, _s, track: tables[track])
    return {"module": module, "tables": tables, "current": current, "tmp": tmp_path}


def _read(path: Path) -> tuple[list[dict[str, Any]], dict[bytes, bytes]]:
    _pa, pq = mf.arrow()
    data = pq.read_table(path)
    return data.to_pylist(), data.schema.metadata


def test_scores_are_the_reports_scores_for_every_image(world: dict[str, Any]) -> None:
    tmp: Path = world["tmp"]
    args = ["--pass", "brightness", "--abstain-as", "0.5", "--out", str(tmp / "eval"), "--scores"]
    assert world["module"].main(args) == 0
    for track, table in world["tables"].items():
        path = tmp / "data" / "scores" / "val" / "brightness@1" / f"{track}.parquet"
        rows, meta = _read(path)
        assert [r["image_id"] for r in rows] == table.image_id
        with ScoreCache() as cache:
            results = scoring.cached_results("brightness", "1", table, cache)
        expected, _ = scoring.report_scores(table, results, abstain_as=0.5)
        assert {r["image_id"]: r["score"] for r in rows} == expected
        assert rows[-1]["score"] == 0.5  # the abstention
        assert meta[b"mpaid.pass_version"] == b"1"
        assert meta[b"mpaid.track"] == track.encode()
        assert meta[b"mpaid.abstain_as"] == b"0.5"
    assert (tmp / "eval" / "brightness" / "val-robust.json").exists()


def test_without_the_flag_nothing_is_written(world: dict[str, Any]) -> None:
    tmp: Path = world["tmp"]
    world["module"].main(["--pass", "brightness", "--abstain-as", "0", "--out", str(tmp / "e")])
    assert not (tmp / "data" / "scores").exists()


def test_an_older_version_is_read_from_the_cache_and_gated(
    world: dict[str, Any], monkeypatch: pytest.MonkeyPatch
) -> None:
    tmp: Path = world["tmp"]
    module = world["module"]
    common = ["--abstain-as", "0", "--out", str(tmp / "eval"), "--scores"]
    common += ["--scores-dir", str(tmp / "scores"), "--variant", "cpu fp32"]
    assert module.main(["--pass", "brightness", *common]) == 0
    old = world["current"]["pass"]
    world["current"]["pass"] = new = Brightness(version="2", gain=0.9)
    assert module.main(["--pass", "brightness", "brightness@1", *common]) == 0
    # 13 images (the tiny one is the same file on both tracks); version 1 came from the cache
    assert old.calls == 13
    assert new.calls == 13
    folder = tmp / "scores" / "val"
    assert sorted(p.name for p in folder.iterdir()) == [
        "brightness@1+cpu_fp32",
        "brightness@2+cpu_fp32",
    ]
    assert (tmp / "eval" / "brightness@1" / "val-clean.json").exists()

    gate = _script("gate")
    monkeypatch.setattr(gate.slices, "load", lambda _m, _s, track: world["tables"][track])
    files = {
        f"--{prefix}{side}": str(folder / f"brightness@{v}+cpu_fp32" / f"{track}.parquet")
        for prefix, track in (("", "robust"), ("clean-", "clean"))
        for side, v in (("baseline", 1), ("candidate", 2))
    }
    argv = [x for pair in files.items() for x in pair] + ["--out", str(tmp / "gate")]
    assert gate.main(argv) in (0, 1)  # the gate read every file; its verdict is beside the point
    assert (tmp / "gate" / "gate.json").exists()


def test_an_older_version_missing_from_the_cache_is_an_error(world: dict[str, Any]) -> None:
    with pytest.raises(LookupError, match="no cached result for 7 of 7"):
        world["module"].main(
            ["--pass", "brightness@0", "--abstain-as", "0", "--out", str(world["tmp"] / "e")]
        )


class Echo:
    """A toy fusion of ``brightness``: its score, AI above 0.6, real below 0.3."""

    def __init__(self, version: str = "1") -> None:
        self.meta = FusionMeta(
            id="echo",
            version=version,
            license="x",
            components=(Component("brightness", "1", "cpu fp32"),),
        )
        self.calls = 0

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        self.calls += 1
        score = results["brightness"].score
        if score is None:
            return self.meta.inconclusive("no component scored")
        verdict = (
            Verdict.AI if score > 0.6 else Verdict.REAL if score < 0.3 else Verdict.INCONCLUSIVE
        )
        return self.meta.result(score, verdict)


def test_a_fusion_is_evaluated_from_its_components_cached_results(
    world: dict[str, Any], monkeypatch: pytest.MonkeyPatch
) -> None:
    tmp: Path = world["tmp"]
    module = world["module"]
    fusion = {"current": Echo()}
    monkeypatch.setattr(module.fusions, "is_fusion", lambda i: i == "echo")
    monkeypatch.setattr(module.fusions, "load_fusion", lambda _i: fusion["current"])
    common = ["--abstain-as", "0.5", "--out", str(tmp / "eval"), "--scores"]
    common += ["--scores-dir", str(tmp / "scores"), "--variant", "cpu fp32"]
    with pytest.raises(LookupError, match="component brightness version 1"):
        module.main(["--pass", "echo", *common])
    assert module.main(["--pass", "brightness", *common]) == 0
    calls = world["current"]["pass"].calls
    assert module.main(["--pass", "echo", *common]) == 0
    assert world["current"]["pass"].calls == calls  # no pass ran
    assert fusion["current"].calls == 13  # the tiny image is one file on both tracks
    report = json.loads((tmp / "eval" / "echo" / "val-robust.json").read_text())
    assert report["components"] == [
        {"pass_id": "brightness", "version": "1", "variant": "cpu fp32"}
    ]
    assert report["abstentions"] == {"no component scored": 1}
    assert set(report["tri_state"]) == {
        "coverage", "accuracy_decided", "ai_rate_fake", "ai_rate_real", "real_rate_fake"
    }  # fmt: skip
    with ScoreCache() as cache:
        table = world["tables"]["robust"]
        fused = scoring.cached_results("echo", "1", table, cache, variant="cpu fp32")
        parts = scoring.cached_results("brightness", "1", table, cache, variant="cpu fp32")
    assert [f.score for f in fused[:-1]] == [p.score for p in parts[:-1]]
    assert all(f.runtime_ms >= p.runtime_ms for f, p in zip(fused, parts, strict=True))

    # a new fusion version gates against the old one, read back from the cache
    old_calls = fusion["current"].calls
    fusion["current"] = Echo(version="2")
    assert module.main(["--pass", "echo", "echo@1", *common]) == 0
    assert fusion["current"].calls == 13
    assert old_calls == 13
    old = json.loads((tmp / "eval" / "echo@1" / "val-clean.json").read_text())
    assert "tri_state" in old
    assert "components" not in old
    assert (tmp / "scores" / "val" / "echo@1+cpu_fp32" / "robust.parquet").exists()
