"""Tests for mpaid.data.faces and the committed face-filter result. No model is loaded."""

from __future__ import annotations

import importlib
import io
import json
from pathlib import Path
from typing import Any

import pytest
import yaml
from PIL import Image

from mpaid.data import faces as fc
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent


def test_scales_cover_small_and_frame_filling_faces_without_upscaling() -> None:
    assert fc.scaled_sizes(4000, 3000) == [(2048, 1536), (640, 480), (320, 240)]
    assert fc.scaled_sizes(500, 250) == [(500, 250), (320, 160)]
    assert fc.scaled_sizes(300, 200) == [(300, 200)]


def test_merge_keeps_counts_scores_and_sizes_only() -> None:
    assert fc.merge([]) == fc.Faces(0, 0.0, 0)
    merged = fc.merge([(2, 0.7, 40.4), (1, 0.95, 900.0)])
    assert merged == fc.Faces(2, 0.95, 900)
    assert merged.found
    assert not fc.merge([]).found


def test_a_rotated_photo_is_searched_upright_too(monkeypatch: pytest.MonkeyPatch) -> None:
    exif = Image.Exif()
    exif[0x0112] = 6  # stored on its side
    buffer = io.BytesIO()
    Image.new("RGB", (40, 20)).save(buffer, "JPEG", exif=exif)
    seen: list[tuple[int, int]] = []

    def detect(_self: fc.Detector, image: Image.Image) -> fc.Faces:
        seen.append(image.size)
        return fc.Faces(0, 0.0, 0)

    monkeypatch.setattr(fc.Detector, "detect", detect)
    fc.Detector.__new__(fc.Detector).detect_bytes(buffer.getvalue())
    assert seen == [(20, 40), (40, 20)]


def test_the_model_pin_matches_the_registry() -> None:
    entries = yaml.safe_load((REPO / "registry" / "models.yaml").read_text())["entries"]
    entry = next(e for e in entries if e["id"] == fc.MODEL_ID)
    assert entry["sha256"] == {Path(fc.MODEL.path).name: fc.MODEL.sha256}
    assert entry["family"] == "data-tool"
    assert entry["version"].split()[-1] in fc.MODEL.url


def _read(path: Path, columns: list[str] | None = None) -> list[dict[str, Any]]:
    pq = importlib.import_module("pyarrow.parquet")
    return pq.read_table(path, columns=columns).to_pylist()


def test_the_committed_result_covers_every_filtered_image() -> None:
    path = REPO / "manifests" / "faces.parquet"
    if not path.exists():
        pytest.skip("no face-filter result committed")
    meta = mf.manifest_metadata(path)
    assert meta["model_sha256"] == fc.MODEL.sha256
    assert json.loads(meta["parameters"]) == json.loads(json.dumps(fc.parameters()))
    digests = json.loads(meta["manifests"])
    assert set(digests) == set(fc.FILTERED_DATASETS)
    for dataset_id, digest in digests.items():
        manifest = REPO / "manifests" / f"{dataset_id}.parquet"
        assert mf.sha256_file(manifest) == digest, f"{dataset_id} changed: rerun the face filter"
    rows = _read(path)
    keys = ["dataset", "container", "member", "row"]
    checked = {tuple(r[k] for k in keys) for r in rows}
    expected = {
        tuple(r[k] for k in keys)
        for d in fc.FILTERED_DATASETS
        for r in _read(REPO / "manifests" / f"{d}.parquet", [*keys, "label"])
        if d not in fc.REAL_ONLY or r["label"] == "real"
    }
    assert checked == expected
    assert set(rows[0]) == {*keys, "faces", "score", "size"}
    for r in rows:
        assert (r["faces"] > 0) == (r["score"] > 0) == (r["size"] > 0)
