"""The score cache and scoring a table through it (mpaid.cache, mpaid.eval.scoring)."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.cache import ScoreCache, preprocessing_id
from mpaid.data import manifest as mf
from mpaid.eval import scoring, slices
from mpaid.image import LoadedImage
from mpaid.passes import registry
from mpaid.passes.base import Family, PassMeta, PassResult


class Brightness:
    """A toy pass: mean brightness as P(AI); abstains on tiny images."""

    def __init__(self, version: str = "1") -> None:
        self.meta = PassMeta(id="brightness", version=version, family=Family.FORENSIC, license="x")
        self.calls = 0

    def run(self, image: LoadedImage) -> PassResult:
        self.calls += 1
        if image.width < 8:
            return self.meta.abstain("too small")
        return self.meta.result(float(image.rgb.mean()) / 255, evidence={"w": image.width})


def _png(value: int, size: int = 16) -> bytes:
    buf = io.BytesIO()
    Image.fromarray(np.full((size, size, 3), value, dtype=np.uint8)).save(buf, "PNG")
    return buf.getvalue()


def _world(tmp: Path, track: str = "robust") -> slices.Table:
    images = [_png(v) for v in (10, 60, 110, 160, 210, 250)] + [_png(5, size=4), b"not an image"]
    labels = ["real", "real", "real", "fake", "fake", "fake", "fake", "real"]
    rows: list[dict[str, Any]] = []
    for i, (data, label) in enumerate(zip(images, labels, strict=True)):
        sha = hashlib.sha256(data).hexdigest()
        rows.append(
            {
                "image_id": f"id{i}",
                "sha256": sha,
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
        )
    pa, pq = mf.arrow()
    folder = tmp / "derived" / track / "val"
    folder.mkdir(parents=True)
    pq.write_table(
        pa.table({"image_id": [r["image_id"] for r in rows], "data": images}),
        folder / "ds.parquet",
    )
    raw = tmp / "raw" / "ds"
    raw.mkdir(parents=True)
    for r, data in zip(rows, images, strict=True):
        (raw / r["container"]).write_bytes(data)
    return slices._table("val", track, rows)


def test_cache_round_trip(tmp_path: Path) -> None:
    meta = PassMeta(id="p", version="1", family=Family.VFM, license="x")
    prep = preprocessing_id()
    with ScoreCache(tmp_path / "c.sqlite") as cache:
        cache.put(
            prep, [("a", meta.result(0.25, evidence={"k": [1, 2]})), ("b", meta.abstain("no"))]
        )
        got = cache.get("p", "1", prep, ["a", "b", "c"])
        assert set(got) == {"a", "b"}
        assert got["a"].score == 0.25
        assert got["a"].evidence == {"k": [1, 2]}
        assert got["b"].abstain_reason == "no"
        assert cache.get("p", "2", prep, ["a"]) == {}
        assert cache.get("p", "1", preprocessing_id("mps-bf16"), ["a"]) == {}
        cache.put(prep, [("a", meta.result(0.5))])
        assert cache.get("p", "1", prep, ["a"])["a"].score == 0.5
        assert cache.count("p") == 2


@pytest.mark.parametrize("track", ["robust", "metadata"])
def test_score_pass_runs_misses_once(tmp_path: Path, track: str) -> None:
    table = _world(tmp_path, track)
    detector = Brightness()
    with ScoreCache(tmp_path / "c.sqlite") as cache:
        first = scoring.score_pass(detector, table, cache, root=tmp_path)
        assert detector.calls == 7  # the undecodable file never reaches the pass
        again = scoring.score_pass(detector, table, cache, root=tmp_path)
        assert detector.calls == 7
        assert [r.score for r in again] == [r.score for r in first]
        newer = Brightness(version="2")
        scoring.score_pass(newer, table, cache, root=tmp_path)
        assert newer.calls == 7
    assert first[0].score == pytest.approx(10 / 255)
    assert first[6].abstain_reason == "too small"
    assert str(first[7].abstain_reason).startswith("load error")


def test_bytes_must_match_the_manifest(tmp_path: Path) -> None:
    table = _world(tmp_path, "metadata")
    (tmp_path / "raw" / "ds" / "f0.png").write_bytes(_png(11))
    with ScoreCache(tmp_path / "c.sqlite") as cache, pytest.raises(ValueError, match="SHA-256"):
        scoring.score_pass(Brightness(), table, cache, root=tmp_path)


def test_abstentions_need_a_stated_policy(tmp_path: Path) -> None:
    table = _world(tmp_path)
    with ScoreCache(tmp_path / "c.sqlite") as cache:
        results = scoring.score_pass(Brightness(), table, cache, root=tmp_path)
    with pytest.raises(ValueError, match="abstentions"):
        scoring.report_scores(table, results)
    scores, reasons = scoring.report_scores(table, results, abstain_as=0.5)
    assert len(scores) == table.n
    assert reasons == {"too small": 1, "load error": 1}


def test_registry() -> None:
    assert set(registry.DEFAULT) <= set(registry.PASSES)
    with pytest.raises(KeyError, match="no pass"):
        registry.load_pass("nope")
