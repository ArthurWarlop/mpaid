"""``scripts/release.py``: the tag check, the tracks, the notes, the bundle and the guard."""

from __future__ import annotations

import importlib.util
import json
import tarfile
from pathlib import Path
from types import ModuleType
from typing import Any

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from mpaid.eval import slices
from mpaid.paths import DATA_ROOT_ENV_VAR

REPO = Path(__file__).resolve().parent.parent


def _script() -> ModuleType:
    spec = importlib.util.spec_from_file_location("release", REPO / "scripts" / "release.py")
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


release = _script()


def _metric(value: float) -> dict[str, float]:
    return {"value": value, "low": value - 0.01, "high": value + 0.01, "n": 1000}


def _summary() -> dict[str, Any]:
    rows: list[dict[str, Any]] = [
        {
            "split": "test_sealed",
            "track": "metadata",
            "detector": "cure",
            "version": "1",
            "macro_tpr_at_1pct_fpr": _metric(0.5),
            "roc_auc": _metric(0.8),
            "excluded_datasets": ["genimage-sd14-test"],
        },
        {
            "split": "test_sealed",
            "track": "metadata",
            "detector": "stacker",
            "version": "2",
            "macro_tpr_at_1pct_fpr": _metric(0.9),
            "roc_auc": _metric(0.97),
            "excluded_datasets": ["genimage-sd14-test"],
            "ai_rate_fake": _metric(0.85),
            "ai_rate_real": _metric(0.02),
        },
    ]
    counts = {"test_sealed": {"ok": 900, "too-small": 100}}
    return {"benchmark_version": "2.0.0", "rows": rows, "track_images": counts}


def test_the_tag_must_name_the_package_version(tmp_path: Path) -> None:
    release.check_tag("v0.1.0", "0.1.0", tmp_path)
    with pytest.raises(SystemExit, match="does not name"):
        release.check_tag("v0.1.0", "0.1.0.dev0", tmp_path)
    with pytest.raises(SystemExit, match="does not name"):
        release.check_tag("0.1.0", "0.1.0", tmp_path)


def test_a_release_is_scored_once(tmp_path: Path) -> None:
    (tmp_path / "v0.1.0").mkdir()
    with pytest.raises(SystemExit, match="already scored"):
        release.check_tag("v0.1.0", "0.1.0", tmp_path)


def test_pixel_tracks_count_only_where_built(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(DATA_ROOT_ENV_VAR, str(tmp_path / "data"))
    table = pa.table({"split": ["val", "calib", "val"], "status": ["ok", "ok", "too-small"]})
    pq.write_table(table, tmp_path / "tracks.parquet")
    assert release.tracks_of("val", tmp_path) == ["robust", "clean", "metadata"]
    assert release.tracks_of("test_sealed", tmp_path) == ["metadata"]
    assert release.track_counts("val", tmp_path) == {"ok": 1, "too-small": 1}
    sealed = slices.tracks_record(tmp_path, "test_sealed")
    assert sealed.parent == tmp_path / "data" / "derived"
    sealed.parent.mkdir(parents=True)
    pq.write_table(pa.table({"split": ["test_sealed"], "status": ["ok"]}), sealed)
    assert release.tracks_of("test_sealed", tmp_path) == ["robust", "clean", "metadata"]


def test_the_sealed_splits_and_the_rehearsal() -> None:
    assert release.splits_to_score(rehearse=True) == ["val"]
    sealed = release.splits_to_score(rehearse=False)
    assert "test_sealed" in sealed
    assert "val" not in sealed
    assert "calib" not in sealed
    assert all(s in slices.SPLITS for s in sealed)


def test_the_notes_put_the_fusion_first_with_its_verdicts() -> None:
    text = release.notes("v0.1.0", _summary(), "stacker", ["`fresh` (no such split yet)"])
    assert text.startswith("# MPAID v0.1.0\n")
    table = [line for line in text.splitlines() if line.startswith("| `")]
    assert table[0].startswith("| `stacker` v2 | metadata | 90.0% [89.0, 91.0]")
    assert "AI images 85.0% [84.0, 86.0], real images 2.0% [1.0, 3.0]" in text
    assert "Left out (contamination): genimage-sd14-test." in text
    assert "Not scored: `fresh` (no such split yet)." in text
    assert "Pixel tracks: 900 images; left out: 100 too-small." in text


def test_the_bundle_holds_the_parameters_and_the_weight_pins(tmp_path: Path) -> None:
    path = tmp_path / "mpaid-v0.1.0-bundle.tar.gz"
    release.bundle(path, "stacker", _summary())
    with tarfile.open(path) as tar:
        names = tar.getnames()
        member = tar.extractfile("mpaid-v0.1.0-bundle/weights.json")
        assert member is not None
        weights = json.loads(member.read())
    assert "mpaid-v0.1.0-bundle/benchmark.json" in names
    assert any(n.startswith("mpaid-v0.1.0-bundle/fusion/stacker-") for n in names)
    assert weights
    assert all(len(w["sha256"]) == 64 for w in weights)
    assert all(w["url"].startswith("https://") for w in weights)


def test_a_tagged_run_needs_the_release_workflow(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv(slices.RELEASE_ENV_VAR, raising=False)
    monkeypatch.setattr(release, "package_version", lambda: "0.1.0")
    with pytest.raises(SystemExit, match="release workflow"):
        release.score("v0.1.0", tmp_path / "out", rehearse=False)
