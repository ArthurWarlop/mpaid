"""Tests for ``mpaid.detect`` and the ``mpaid scan`` and ``mpaid fetch`` commands.

A toy fusion and toy passes stand in for the real ones, so no weights are needed.
"""

from __future__ import annotations

import io
import json
from collections.abc import Mapping
from pathlib import Path

import pytest
from PIL import Image

from mpaid import cli, detect, device, paths
from mpaid.fusion.base import Component, FusionMeta, Verdict
from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile


class _Bright:
    """P(AI) is the image's mean brightness; abstains below 16 px."""

    meta = PassMeta(id="bright", version="1", family=Family.FORENSIC, license="MIT")

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < 16:
            return self.meta.abstain("too small")
        return self.meta.result(float(image.rgb.mean()) / 255)


class _Mean:
    meta = FusionMeta(id="mean", version="1", license="MIT", components=(Component("bright", "1"),))

    def fuse(self, results: Mapping[str, PassResult]) -> PassResult:
        score = results["bright"].score
        if score is None:
            return self.meta.inconclusive("no component scored")
        verdict = Verdict.AI if score > 0.5 else Verdict.REAL
        return self.meta.result(
            score, verdict, evidence={"votes": ["bright"] if score > 0.5 else []}
        )


_WEIGHT = WeightFile(
    model_id="toy",
    url="https://example.invalid/toy.bin",
    filename="toy.bin",
    sha256="0" * 64,
    size=3,
)


@pytest.fixture(autouse=True)
def _toy_detector(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path / "data"))
    monkeypatch.delenv(device.DEVICE_ENV_VAR, raising=False)
    monkeypatch.setattr(detect, "load_fusion", lambda fusion_id: _Mean())
    monkeypatch.setattr(detect, "load_pass", lambda pass_id: _Bright())
    monkeypatch.setattr(detect, "weights_of", lambda pass_id: ())


def _png(path: Path, value: int, size: int = 32) -> Path:
    buffer = io.BytesIO()
    Image.new("RGB", (size, size), (value, value, value)).save(buffer, "PNG")
    path.write_bytes(buffer.getvalue())
    return path


def test_detect_returns_the_fused_verdict_and_each_pass(tmp_path: Path) -> None:
    found = detect.detect(_png(tmp_path / "white.png", 255))
    assert found.verdict == "ai"
    assert found.score == pytest.approx(1.0)
    assert found.evidence == {"votes": ["bright"]}
    assert set(found.passes) == {"bright"}
    assert found.path == str(tmp_path / "white.png")
    assert found.sha256 is not None
    assert len(found.sha256) == 64
    json.dumps(found.to_json(), allow_nan=False)


def test_an_image_no_pass_can_score_is_inconclusive_with_no_score(tmp_path: Path) -> None:
    found = detect.detect(_png(tmp_path / "tiny.png", 255, size=8))
    assert (found.verdict, found.score) == ("inconclusive", None)
    assert found.to_json()["passes"]["bright"]["abstain_reason"] == "too small"


def test_a_folder_scan_finds_its_images_and_reports_unreadable_files(tmp_path: Path) -> None:
    _png(tmp_path / "b.png", 0)
    _png(tmp_path / "a.PNG", 255)
    (tmp_path / "notes.txt").write_text("not an image")
    (tmp_path / "broken.jpg").write_bytes(b"not an image")
    (tmp_path / "sub").mkdir()
    _png(tmp_path / "sub" / "c.png", 0)
    files = detect.image_files([tmp_path])
    assert [f.name for f in files] == ["a.PNG", "b.png", "broken.jpg"]
    assert len(detect.image_files([tmp_path], recursive=True)) == 4
    found = list(detect.Detector().scan(files))
    assert [d.verdict for d in found] == ["ai", "real", "error"]
    assert found[2].error is not None
    assert found[2].score is None


def test_a_missing_path_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        detect.image_files([tmp_path / "nowhere"])


def test_missing_weights_are_listed_until_downloaded(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(detect, "weights_of", lambda pass_id: (_WEIGHT,))
    detector = detect.Detector()
    assert detector.weights() == (_WEIGHT,)
    assert detector.missing_weights() == (_WEIGHT,)
    _WEIGHT.path.parent.mkdir(parents=True)
    _WEIGHT.path.write_bytes(b"abc")
    assert detector.missing_weights() == ()


def test_scan_prints_one_line_per_image_and_writes_json(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _png(tmp_path / "dark.png", 10)
    _png(tmp_path / "light.png", 250)
    out = tmp_path / "out.json"
    assert cli.main(["scan", str(tmp_path), "--json", str(out)]) == 0
    captured = capsys.readouterr()
    lines = captured.out.splitlines()
    assert lines[0].split()[:2] == ["real", "0.039"]
    assert lines[1].split()[:2] == ["ai", "0.980"]
    assert "(votes: bright)" in lines[1]
    assert "2 image(s): 1 ai, 1 real, 0 inconclusive, 0 unreadable" in captured.err
    report = json.loads(out.read_text())
    assert report["fusion"] == {"id": "mean", "version": "1"}
    assert [i["verdict"] for i in report["images"]] == ["real", "ai"]


def test_scan_writes_a_self_contained_html_report(tmp_path: Path) -> None:
    _png(tmp_path / "dark.png", 10)
    _png(tmp_path / "light.png", 250)
    out = tmp_path / "report.html"
    assert cli.main(["scan", str(tmp_path), "--report", str(out)]) == 0
    page = out.read_text(encoding="utf-8")
    assert "2 image(s): 1 ai, 1 real" in page
    assert str(tmp_path / "light.png") in page
    assert page.count("data:image/jpeg;base64,") == 4  # two images, table and card
    assert cli.main(["scan", str(tmp_path), "--report", str(out), "--no-thumbnails"]) == 0
    assert "data:image/" not in out.read_text(encoding="utf-8")


def test_scan_json_to_stdout_prints_only_json(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _png(tmp_path / "x.png", 250)
    assert cli.main(["scan", str(tmp_path / "x.png"), "--json", "-"]) == 0
    assert json.loads(capsys.readouterr().out)["images"][0]["verdict"] == "ai"


def test_scan_exits_1_when_an_image_is_unreadable(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "broken.png").write_bytes(b"not an image")
    assert cli.main(["scan", str(tmp_path / "broken.png")]) == 1
    assert capsys.readouterr().out.startswith("error")


def test_scan_asks_for_mpaid_fetch_when_weights_are_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(detect, "weights_of", lambda pass_id: (_WEIGHT,))
    assert cli.main(["scan", str(_png(tmp_path / "x.png", 0))]) == 2
    assert "run `mpaid fetch` first" in capsys.readouterr().err


def test_scan_rejects_a_missing_path_or_an_empty_folder(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert cli.main(["scan", str(tmp_path / "nowhere")]) == 2
    assert cli.main(["scan", str(tmp_path)]) == 2
    assert "no image files found" in capsys.readouterr().err


def test_fetch_downloads_the_fusions_weights(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(detect, "weights_of", lambda pass_id: (_WEIGHT,))
    fetched: list[WeightFile] = []

    def fake_fetch(w: WeightFile) -> Path:
        fetched.append(w)
        return w.path

    monkeypatch.setattr("mpaid.weights.fetch_weights", fake_fetch)
    assert cli.main(["fetch"]) == 0
    assert fetched == [_WEIGHT]
    assert "ok toy/toy.bin" in capsys.readouterr().out


def test_the_default_fusions_parameters_ship_with_the_package(tmp_path: Path) -> None:
    """With an empty data root, the real default fusion still has its fitted parameters."""
    from mpaid.fusion.registry import load_fusion
    from mpaid.fusion.stacker import Stacker

    fusion = load_fusion(detect.DEFAULT_FUSION)
    assert isinstance(fusion, Stacker)
    assert not (tmp_path / "data").exists()
    assert set(fusion.params.regimes) == {"small", "large"}
