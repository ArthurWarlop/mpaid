"""MPAID: Multi-Pass AI Image Detector.

Open, local-first, multi-pass AI-image detection, with honest benchmarks.
Importing this package must stay cheap: no torch, no network (see CLAUDE.md).
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("mpaid")
except PackageNotFoundError:  # pragma: no cover - only when running from an uninstalled tree
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
