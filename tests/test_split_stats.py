"""The split statistics page matches the splits and tracks (scripts/split_stats.py)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "split_stats.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("split_stats", SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ss = _load()


def test_the_page_is_current() -> None:
    assert ss.DOC.read_text() == ss.render(ss.load()), (
        "rerun `uv run python scripts/split_stats.py write`"
    )


def test_the_page_never_reads_test_sealed() -> None:
    assert {r["split"] for r in ss.load()} == {"train", "calib", "val"}


def test_effective_n() -> None:
    assert ss.effective_n([1, 2, 3, 4]) == 4
    assert ss.effective_n([1, 1, 1, 1]) == 1
    assert ss.effective_n([1, 1, 2, 3]) == pytest.approx(16 / 6)
    assert ss.effective_n([]) == 0


def test_half_width() -> None:
    assert ss.half_width(0.5, 100) == pytest.approx(9.8)
    assert ss.half_width(0.01, 10_000) == pytest.approx(0.195, abs=1e-3)
