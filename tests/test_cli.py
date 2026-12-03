"""Tests for the ``mpaid`` command line."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

import mpaid
from mpaid import cli, device, paths


@pytest.fixture(autouse=True)
def _isolated_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path / "data"))
    monkeypatch.delenv(device.DEVICE_ENV_VAR, raising=False)


def test_the_version_flag_prints_the_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        cli.main(["--version"])
    assert excinfo.value.code == 0
    assert capsys.readouterr().out.strip() == f"mpaid {mpaid.__version__}"


def test_a_command_is_required(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        cli.main([])
    assert excinfo.value.code == 2
    assert "COMMAND" in capsys.readouterr().err


def test_info_json_describes_the_environment(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    assert cli.main(["info", "--json"]) == 0
    info = json.loads(capsys.readouterr().out)
    assert info["mpaid"] == mpaid.__version__
    assert info["device"] in device.DEVICES
    assert info["devices"][-1] == "cpu"
    assert info["data_root"] == str(tmp_path / "data")
    assert info["data_root_exists"] is False
    assert "device_check" not in info


def test_info_prints_readable_text(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["info", "--device", "cpu"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert any(line.startswith("device ") and line.rstrip().endswith("cpu") for line in lines)
    assert any(line.startswith("data root ") for line in lines)


def test_info_reports_a_bad_device_and_exits_1(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(device.DEVICE_ENV_VAR, "tpu")
    assert cli.main(["info", "--json"]) == 1
    assert json.loads(capsys.readouterr().out)["device"].startswith("error: unknown device")


def test_info_check_reports_a_failure_instead_of_crashing(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    def broken_check(_: str) -> str:
        raise RuntimeError("no bf16 here")

    monkeypatch.setattr(device, "check_device", broken_check)
    assert cli.main(["info", "--device", "cpu", "--check", "--json"]) == 1
    info = json.loads(capsys.readouterr().out)
    assert info["device_check"] == "error: RuntimeError: no bf16 here"


def test_python_dash_m_runs_the_cli() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "mpaid", "--version"], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == f"mpaid {mpaid.__version__}"
