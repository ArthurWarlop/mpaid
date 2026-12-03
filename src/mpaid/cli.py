"""The ``mpaid`` command line.

Pre-alpha: only ``mpaid info`` exists. ``mpaid scan`` arrives with the first detection
passes (docs/PLAN.md, Phase 5).
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from collections.abc import Sequence
from typing import cast

from mpaid import __version__, device, paths


def _collect_info(requested_device: str | None, check: bool) -> tuple[dict[str, object], bool]:
    """Gather environment facts. Returns them and whether everything looked healthy."""
    ok = True
    torch_version = device.torch_version()
    info: dict[str, object] = {
        "mpaid": __version__,
        "python": (
            f"{platform.python_version()} "
            f"({platform.python_implementation()}, {sys.platform}, {platform.machine()})"
        ),
        "torch": torch_version or "not installed (run `make install-ml`)",
        "devices": device.available_devices(),
    }
    try:
        selected = device.get_device(requested_device)
    except (ValueError, device.DeviceUnavailableError) as exc:
        info["device"] = f"error: {exc}"
        ok = False
    else:
        info["device"] = selected
        if check:
            try:
                info["device_check"] = device.check_device(selected)
            except Exception as exc:  # a health check reports every failure instead of crashing
                info["device_check"] = f"error: {type(exc).__name__}: {exc}"
                ok = False
    memory = device.total_memory_gb()
    info["memory_gb"] = None if memory is None else round(memory, 1)
    root = paths.data_root()
    info["data_root"] = str(root)
    info["data_root_exists"] = root.is_dir()
    return info, ok


def _cmd_info(args: argparse.Namespace) -> int:
    info, ok = _collect_info(args.device, check=bool(args.check))
    if args.json:
        print(json.dumps(info, indent=2))
    else:
        width = max(len(key) for key in info)
        for key, value in info.items():
            if isinstance(value, list):
                value = ", ".join(str(item) for item in cast(list[object], value))
            print(f"{key.replace('_', ' '):<{width}}  {value}")
    return 0 if ok else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mpaid",
        description=(
            "MPAID: Multi-Pass AI Image Detector. Pre-alpha: no detection passes yet; "
            "see docs/PLAN.md for the roadmap."
        ),
    )
    parser.add_argument("--version", action="version", version=f"mpaid {__version__}")
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    info = commands.add_parser(
        "info",
        help="show version, compute device, memory and data root",
        description="Show version, compute device, memory and data root. Exits 1 on a device problem.",
    )
    info.add_argument(
        "--device",
        help=f"auto, cuda, mps or cpu (default: ${device.DEVICE_ENV_VAR}, else auto)",
    )
    info.add_argument(
        "--check", action="store_true", help="run a tiny bf16 computation on the device"
    )
    info.add_argument("--json", action="store_true", help="print JSON instead of text")
    info.set_defaults(handler=_cmd_info)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.handler(args))


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
