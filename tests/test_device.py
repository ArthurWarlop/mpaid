"""Tests for mpaid.device, the one device helper."""

from __future__ import annotations

import pytest

from mpaid import device


@pytest.fixture(autouse=True)
def _no_device_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(device.DEVICE_ENV_VAR, raising=False)


def pretend_available(monkeypatch: pytest.MonkeyPatch, *names: str) -> None:
    monkeypatch.setattr(device, "available_devices", lambda: list(names))


def test_cpu_is_always_available_and_last() -> None:
    assert device.available_devices()[-1] == "cpu"
    assert device.get_device("cpu") == "cpu"


def test_auto_picks_the_best_available_device(monkeypatch: pytest.MonkeyPatch) -> None:
    pretend_available(monkeypatch, "mps", "cpu")
    assert device.get_device() == "mps"
    assert device.get_device("auto") == "mps"


def test_the_environment_variable_overrides_auto(monkeypatch: pytest.MonkeyPatch) -> None:
    pretend_available(monkeypatch, "mps", "cpu")
    monkeypatch.setenv(device.DEVICE_ENV_VAR, "cpu")
    assert device.get_device() == "cpu"


def test_an_explicit_request_beats_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    pretend_available(monkeypatch, "mps", "cpu")
    monkeypatch.setenv(device.DEVICE_ENV_VAR, "cpu")
    assert device.get_device("mps") == "mps"


def test_names_ignore_case_and_whitespace() -> None:
    assert device.get_device(" CPU ") == "cpu"


def test_an_unavailable_device_raises_instead_of_falling_back(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    pretend_available(monkeypatch, "cpu")
    with pytest.raises(device.DeviceUnavailableError, match="'cuda'"):
        device.get_device("cuda")


def test_an_unknown_device_name_raises() -> None:
    with pytest.raises(ValueError, match="unknown device"):
        device.get_device("tpu")


def test_without_torch_only_the_cpu_is_available(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(device, "_torch", lambda: None)
    assert device.available_devices() == ["cpu"]
    assert device.torch_version() is None
    with pytest.raises(device.DeviceUnavailableError, match="make install-ml"):
        device.check_device("cpu")


def test_total_memory_is_reported() -> None:
    memory = device.total_memory_gb()
    assert memory is not None
    assert memory > 0


@pytest.mark.skipif(device.torch_version() is None, reason="needs PyTorch (make install-ml)")
def test_the_bf16_check_runs_on_cpu() -> None:
    assert device.check_device("cpu") == "bf16 matmul ok on cpu"


@pytest.mark.mps
@pytest.mark.skipif("mps" not in device.available_devices(), reason="needs PyTorch with MPS")
def test_mps_is_picked_on_apple_silicon_and_runs_bf16() -> None:
    assert device.get_device() == "mps"
    assert device.check_device("mps") == "bf16 matmul ok on mps"
