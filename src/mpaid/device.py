"""The one place that picks the compute device: ``cuda`` > ``mps`` > ``cpu``.

PyTorch is optional (the ``ml`` extra) and imported lazily, so this module imports on
machines without it, and ``import mpaid`` never pulls in torch.
"""

from __future__ import annotations

import importlib
import importlib.util
import os
from types import ModuleType
from typing import Final, Literal

Device = Literal["cuda", "mps", "cpu"]
DEVICES: Final[tuple[Device, ...]] = ("cuda", "mps", "cpu")
"""All device names, in auto-selection order."""
DEVICE_ENV_VAR: Final = "MPAID_DEVICE"


class DeviceUnavailableError(RuntimeError):
    """A specific device was requested but cannot be used on this machine."""


def _torch() -> ModuleType | None:
    if importlib.util.find_spec("torch") is None:
        return None
    return importlib.import_module("torch")


def torch_version() -> str | None:
    """The installed PyTorch version, or ``None`` without PyTorch."""
    torch = _torch()
    return None if torch is None else str(torch.__version__)


def available_devices() -> list[Device]:
    """Usable devices on this machine, best first. Always ends with ``"cpu"``."""
    torch = _torch()
    found: list[Device] = []
    if torch is not None:
        if torch.cuda.is_available():
            found.append("cuda")
        if torch.backends.mps.is_available():
            found.append("mps")
    found.append("cpu")
    return found


def get_device(requested: str | None = None) -> Device:
    """Pick the device to run on.

    ``requested``, or else the ``MPAID_DEVICE`` environment variable, may be ``"auto"``,
    ``"cuda"``, ``"mps"`` or ``"cpu"``; unset means ``"auto"``, the best available device.
    A specific device that is not available raises :class:`DeviceUnavailableError` rather
    than silently falling back, so CPU results are never reported as MPS ones.
    """
    choice = (requested or os.environ.get(DEVICE_ENV_VAR) or "auto").strip().lower()
    if choice == "auto":
        return available_devices()[0]
    if choice not in DEVICES:
        raise ValueError(f"unknown device {choice!r}; expected auto, {', '.join(DEVICES)}")
    available = available_devices()
    if choice not in available:
        raise DeviceUnavailableError(
            f"device {choice!r} was requested but is not available "
            f"(available: {', '.join(available)})"
        )
    return choice


def check_device(device: Device) -> str:
    """Run a tiny bf16 matrix product on ``device`` and describe the outcome.

    Raises:
        DeviceUnavailableError: PyTorch is not installed.
        RuntimeError: the product ran but returned a wrong value.
    """
    torch = _torch()
    if torch is None:
        raise DeviceUnavailableError("PyTorch is not installed (run `make install-ml`)")
    a = torch.ones((64, 64), dtype=torch.bfloat16, device=device)
    value = float((a @ a)[0, 0].float().item())
    if value != 64.0:
        raise RuntimeError(f"bf16 matmul on {device} returned {value}, expected 64.0")
    return f"bf16 matmul ok on {device}"


def total_memory_gb() -> float | None:
    """Physical memory in GB of 2**30 bytes (the unit behind Apple's "24 GB"), or None."""
    try:
        pages = os.sysconf("SC_PHYS_PAGES")
        page_size = os.sysconf("SC_PAGE_SIZE")
    except (ValueError, OSError, AttributeError):
        return None
    if pages <= 0 or page_size <= 0:
        return None
    return pages * page_size / 2**30
