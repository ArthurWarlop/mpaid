"""The files that define the benchmark match the record of its version (scripts/freeze.py)."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from types import ModuleType

from mpaid import benchmark

REPO = Path(__file__).resolve().parents[1]


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("freeze", REPO / "scripts" / "freeze.py")
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


freeze = _load()


def test_version_is_semantic() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", benchmark.VERSION)


def test_the_defining_files_match_the_recorded_version() -> None:
    assert freeze.problems() == []


def test_recorded_counts_match_the_splits() -> None:
    entry = freeze.load()["versions"][benchmark.VERSION]
    assert entry["images"] == freeze.images()


def test_a_minor_version_keeps_the_files_of_the_version_it_extends(tmp_path: Path) -> None:
    digests = {"manifests/splits.parquet": "a"}
    record = tmp_path / "benchmark.json"
    record.write_text(
        json.dumps(
            {
                "versions": {
                    "0.9.0": {"sha256": {"manifests/splits.parquet": "old"}},
                    "1.0.0": {"sha256": digests},
                    benchmark.VERSION: {"sha256": digests},
                }
            }
        )
    )
    assert benchmark.same_data(benchmark.VERSION, record)
    assert benchmark.same_data("1.0.0", record)
    assert not benchmark.same_data("0.9.0", record)
    assert not benchmark.same_data("7.0.0", record)
