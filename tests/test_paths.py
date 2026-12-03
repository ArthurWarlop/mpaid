"""Tests for mpaid.paths: the data root lives outside the repository."""

from __future__ import annotations

from pathlib import Path

import pytest

from mpaid import paths


def test_default_is_mpaid_data_in_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.delenv(paths.DATA_ROOT_ENV_VAR, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    assert paths.data_root() == tmp_path / "mpaid-data"


def test_the_environment_variable_overrides_and_expands_home(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, "~/elsewhere")
    assert paths.data_root() == tmp_path / "elsewhere"


def test_a_blank_environment_variable_means_the_default(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, "   ")
    assert paths.data_root() == tmp_path / "mpaid-data"


def test_a_relative_root_becomes_absolute(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, "relative/data")
    root = paths.data_root()
    assert root.is_absolute()
    assert root.resolve() == (tmp_path / "relative" / "data").resolve()


def test_the_cache_is_inside_the_data_root_and_nothing_is_created(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path / "root"))
    assert paths.cache_dir() == tmp_path / "root" / "cache"
    assert not (tmp_path / "root").exists()
