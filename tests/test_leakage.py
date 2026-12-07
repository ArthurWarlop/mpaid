"""Tests for mpaid.data.leakage and the committed leakage result. Images are made in code."""

from __future__ import annotations

import io
import json
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from mpaid import benchmark
from mpaid.data import leakage as lk
from mpaid.data import manifest as mf
from mpaid.data import tracks as tr

REPO = Path(__file__).resolve().parent.parent


def _jpeg(im: Image.Image, quality: int, **kwargs: object) -> bytes:
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, **kwargs)
    return buf.getvalue()


def _texture(seed: int, size: int = 256) -> Image.Image:
    rng = np.random.default_rng(seed)
    base = rng.normal(128, 30, (size // 8, size // 8, 3))
    smooth = np.kron(base, np.ones((8, 8, 1))) + rng.normal(0, 12, (size, size, 3))
    return Image.fromarray(np.clip(smooth, 0, 255).astype(np.uint8))


@pytest.mark.parametrize("quality", [30, 50, 75, 90, 95])
def test_jpeg_quality_is_read_back_from_libjpeg_tables(quality: int) -> None:
    data = _jpeg(Image.new("RGB", (16, 16)), quality)
    assert lk.file_features(data)["quality"] == quality


def test_file_features_see_format_metadata_and_tables() -> None:
    im = _texture(0)
    png = io.BytesIO()
    im.save(png, "PNG")
    feats = lk.file_features(png.getvalue())
    assert feats["format"] == "PNG"
    assert feats["quality"] == -1
    exif = Image.Exif()
    exif[0x0110] = "camera"
    feats = lk.file_features(_jpeg(im, 80, exif=exif, progressive=True))
    assert feats["exif"]
    assert feats["progressive"]
    assert feats["subsampling"] == 2
    x = lk.file_matrix([lk.file_features(png.getvalue()), feats])
    assert x.shape[0] == 2
    assert np.isfinite(x).all()


def test_auc_counts_ties_as_half() -> None:
    y = np.array([0.0, 0.0, 1.0, 1.0])
    assert lk.auc(y, np.array([0.1, 0.2, 0.3, 0.4])) == 1.0
    assert lk.auc(y, np.array([0.4, 0.3, 0.2, 0.1])) == 0.0
    assert lk.auc(y, np.zeros(4)) == 0.5
    assert lk.auc(y, np.array([0.1, 0.5, 0.5, 0.9])) == 0.875


def test_a_constant_feature_scores_at_chance() -> None:
    rng = np.random.default_rng(0)
    y = (rng.random(400) < 0.5).astype(np.float64)
    x = np.full((400, 3), np.log(256.0))  # its float mean is not exactly the value
    result = lk.check(x, y, [str(i) for i in range(400)])
    assert result["auc"] == 0.5


def test_a_feature_that_carries_the_label_is_caught() -> None:
    rng = np.random.default_rng(1)
    y = (rng.random(400) < 0.5).astype(np.float64)
    x = np.stack([y + rng.normal(0, 0.5, 400), rng.normal(0, 1, 400)], axis=1)
    result = lk.check(x, y, [str(i) for i in range(400)])
    assert result["auc"] > 0.8
    assert result["ci"][0] < result["auc"] < result["ci"][1]


def test_folds_keep_groups_together() -> None:
    groups = [f"g{i // 3}" for i in range(300)]
    fold = lk.folds_of(groups)
    for i in range(0, 300, 3):
        assert len(set(fold[i : i + 3].tolist())) == 1
    assert set(fold.tolist()) == set(range(lk.FOLDS))


def test_history_features_see_an_aligned_jpeg_past() -> None:
    never, past = [], []
    for seed in range(60):
        im = _texture(seed)
        lossless = io.BytesIO()
        im.save(lossless, "PNG")
        once = io.BytesIO()
        Image.open(io.BytesIO(_jpeg(im, 50))).save(once, "PNG")
        never.append(lk.history_features(lossless.getvalue()))
        past.append(lk.history_features(once.getvalue()))
    x = np.stack([v for pair in zip(never, past, strict=True) for v in pair])
    y = np.array([0.0, 1.0] * len(never))
    groups = [str(i // 2) for i in range(len(y))]
    assert lk.check(x, y, groups)["auc"] > 0.9


def test_the_committed_result_passes_and_matches_the_tracks() -> None:
    path = REPO / "results" / "leakage.json"
    if not path.exists():
        pytest.skip("no leakage result committed")
    result = json.loads(path.read_text())
    assert result["benchmark_version"] == benchmark.VERSION
    assert result["parameters"] == json.loads(json.dumps(lk.parameters()))
    tracks = REPO / "manifests" / "tracks.parquet"
    assert mf.sha256_file(tracks) == result["tracks_sha256"], "tracks changed: rerun leakage.py"
    assert result["verdict"]["passed"], result["verdict"]
    checked = {(c["split"], c["track"]) for c in result["file_level"]}
    for split in ("train", "calib", "val"):
        for track in tr.TRACKS:
            assert (split, track) in checked
    for c in result["file_level"]:
        if c["track"] != "original":
            assert c["auc"] <= lk.MAX_AUC
