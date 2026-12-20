"""Tests for mpaid.data.tracks and the committed track result. Images are made in code."""

from __future__ import annotations

import collections
import importlib
import importlib.util
import io
import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image, ImageCms

from mpaid import benchmark
from mpaid.data import manifest as mf
from mpaid.data import tracks as tr

REPO = Path(__file__).resolve().parent.parent


def _picture(width: int, height: int, seed: int = 0) -> Image.Image:
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:height, 0:width]
    base = np.stack(
        [xx * 255 // width, yy * 255 // height, (xx + yy) * 127 // (width + height)], -1
    )
    noisy = base + rng.integers(0, 20, base.shape)
    return Image.fromarray(np.clip(noisy, 0, 255).astype(np.uint8))


def _encode(im: Image.Image, fmt: str, **kwargs: Any) -> bytes:
    buf = io.BytesIO()
    im.save(buf, fmt, **kwargs)
    return buf.getvalue()


def test_clean_files_carry_no_trace_of_the_source_format() -> None:
    picture = _picture(640, 480)
    sources = {
        "png": _encode(picture, "PNG"),
        "jpeg": _encode(picture, "JPEG", quality=95, exif=Image.Exif()),
        "webp": _encode(picture, "WEBP", quality=90),
    }
    outputs = {k: tr.clean(tr.canonical(v)[0]) for k, v in sources.items()}
    for data in outputs.values():
        with Image.open(io.BytesIO(data)) as im:
            assert im.format == "JPEG"
            assert im.size == (tr.SIZE, tr.SIZE)
            assert "exif" not in im.info
            assert "icc_profile" not in im.info
            tables = im.quantization  # type: ignore[attr-defined]
        with Image.open(io.BytesIO(outputs["png"])) as ref:
            assert tables == ref.quantization  # type: ignore[attr-defined]


def test_canonical_is_deterministic() -> None:
    data = _encode(_picture(500, 400), "PNG")
    assert tr.clean(tr.canonical(data)[0]) == tr.clean(tr.canonical(data)[0])


def test_small_and_broken_images_are_left_out() -> None:
    with pytest.raises(tr.TrackError) as small:
        tr.canonical(_encode(_picture(1000, tr.MIN_SIDE - 1), "PNG"))
    assert small.value.reason == "too-small"
    tr.canonical(_encode(_picture(1000, tr.MIN_SIDE), "PNG"))
    with pytest.raises(tr.TrackError) as broken:
        tr.canonical(b"\x89PNG\r\n\x1a\nnot really")
    assert broken.value.reason == "undecodable"


def test_exif_orientation_is_applied() -> None:
    im = Image.new("RGB", (600, 300), (0, 0, 255))
    im.paste((255, 0, 0), (0, 0, 300, 300))  # left half red
    exif = Image.Exif()
    exif[0x0112] = 6  # display rotated 90 degrees clockwise: red ends up on top
    out, facts = tr.canonical(_encode(im, "PNG", exif=exif))
    assert facts["side"] == 300
    # Center crop of the 300 x 600 portrait: red top half, blue bottom half.
    top, bottom = out.getpixel((128, 20)), out.getpixel((128, 235))
    assert isinstance(top, tuple)
    assert isinstance(bottom, tuple)
    assert top[0] > 200
    assert bottom[2] > 200


def test_transparency_goes_on_white_and_grayscale_becomes_rgb() -> None:
    clear = Image.new("RGBA", (300, 300), (10, 20, 30, 0))
    out, _ = tr.canonical(_encode(clear, "PNG"))
    assert out.mode == "RGB"
    assert out.getpixel((5, 5)) == (255, 255, 255)
    gray = Image.fromarray(np.full((300, 300), 1000, dtype=np.uint16))
    out, _ = tr.canonical(_encode(gray, "PNG"))
    assert out.mode == "RGB"
    assert out.getpixel((5, 5)) == (255, 255, 255)


def test_embedded_profiles_are_converted_to_srgb() -> None:
    srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    data = _encode(Image.new("RGB", (300, 300), (200, 100, 50)), "PNG", icc_profile=srgb)
    out, facts = tr.canonical(data)
    assert facts["icc"] == "converted"
    pixel = out.getpixel((10, 10))
    assert isinstance(pixel, tuple)
    assert all(abs(a - b) <= 2 for a, b in zip(pixel, (200, 100, 50), strict=True))
    bad = _encode(Image.new("RGB", (300, 300)), "PNG", icc_profile=b"not a profile")
    assert tr.canonical(bad)[1]["icc"] == "failed"


def test_robust_plans_are_seeded_by_the_image_id() -> None:
    assert tr.robust_plan("abc") == tr.robust_plan("abc")
    assert json.loads(json.dumps(tr.robust_plan("abc"))) == tr.robust_plan("abc")
    plans = [tr.robust_plan(f"image-{i}") for i in range(2000)]
    assert len({json.dumps(p) for p in plans}) > 1900
    counts: collections.Counter[str] = collections.Counter()
    for plan in plans:
        names = [op["op"] for op in plan]
        assert names[-1] == "jpeg"
        assert not {"blur", "sharpen"} <= set(names)
        low, high = tr.JPEG_COMPRESSIONS
        assert low <= names.count("jpeg") <= high
        counts.update(set(names))
    for name, p in tr.ROBUST_P.items():
        if name != "sharpen":
            assert abs(counts[name] / len(plans) - p) < 0.04, name


def test_every_degradation_runs_and_ends_in_a_jpeg() -> None:
    im, _ = tr.canonical(_encode(_picture(400, 400), "PNG"))
    plan: list[dict[str, Any]] = [
        {"op": "crop", "keep": 0.7, "x": 0.2, "y": 0.9},
        {"op": "resize", "factor": 0.6, "restore": True},
        {"op": "color", "gamma": 1.2, "contrast": 0.9, "brightness": 1.1, "saturation": 0.8},
        {"op": "blur", "sigma": 1.0},
        {"op": "sharpen", "percent": 80},
        {"op": "noise", "sigma": 4.0, "seed": 3},
        {"op": "screenshot", "scale": 1.2, "border": 20, "gray": 240},
        {"op": "jpeg", "quality": 80, "rescale": 1.0},
        {"op": "jpeg", "quality": 60, "rescale": 0.8},
    ]
    data = tr.robust(im, plan)
    with Image.open(io.BytesIO(data)) as out:
        assert out.format == "JPEG"
        assert out.size == (round(round(179 * 1.2) * 0.8), round((round(179 * 1.2) + 20) * 0.8))
    assert tr.robust(im, plan) == data
    assert tr.summary(plan) == "crop+resize+color+blur+sharpen+noise+screenshot+jpeg2"
    with pytest.raises(ValueError, match="must end"):
        tr.robust(im, plan[:-2])


def test_the_committed_tracks_match_the_splits() -> None:
    path = REPO / "manifests" / "tracks.parquet"
    if not path.exists():
        pytest.skip("no track result committed")
    meta = mf.manifest_metadata(path)
    assert benchmark.same_data(meta["mpaid_benchmark_version"])
    assert json.loads(meta["parameters"]) == json.loads(json.dumps(tr.parameters()))
    splits = REPO / "manifests" / "splits.parquet"
    assert mf.sha256_file(splits) == meta["splits_sha256"], "splits changed: rebuild the tracks"
    pq = importlib.import_module("pyarrow.parquet")
    keys = ["dataset", "container", "member", "row"]
    expected = {
        tuple(r[k] for k in keys)
        for r in pq.read_table(splits, columns=[*keys, "split"]).to_pylist()
        if r["split"] in ("train", "calib", "val")
    }
    rows = pq.read_table(path).to_pylist()
    sample = rows[:: max(1, len(rows) // 2000)]
    assert {tuple(r[k] for k in keys) for r in rows} == expected
    for r in sample:
        assert r["split"] != "test_sealed"
        assert (r["status"] == "ok") == (r["clean_sha256"] is not None)
        if r["status"] == "ok":
            plan = json.loads(r["robust_plan"])
            assert plan == tr.robust_plan(r["image_id"])
            assert r["robust"] == tr.summary(plan)


def test_the_sealed_tracks_are_built_only_by_the_release_workflow(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    spec = importlib.util.spec_from_file_location(
        "build_tracks", REPO / "scripts" / "build_tracks.py"
    )
    assert spec is not None
    assert spec.loader is not None
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    monkeypatch.delenv("MPAID_RELEASE_WORKFLOW", raising=False)
    with pytest.raises(SystemExit, match="release workflow"):
        script.sealed(workers=1)
