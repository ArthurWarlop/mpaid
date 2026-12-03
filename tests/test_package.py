"""Package-level guarantees: version metadata and cheap imports (CLAUDE.md, Environment)."""

from __future__ import annotations

import importlib.metadata
import subprocess
import sys

import mpaid

HEAVY_MODULES = ("torch", "torchvision", "transformers", "timm")


def test_version_comes_from_the_installed_metadata() -> None:
    assert mpaid.__version__ == importlib.metadata.version("mpaid")


def test_imports_and_help_do_not_load_heavy_ml_libraries() -> None:
    code = (
        "import contextlib, io, sys\n"
        "import mpaid, mpaid.cli, mpaid.device, mpaid.image, mpaid.paths, mpaid.passes\n"
        "import mpaid.registry\n"
        "with contextlib.redirect_stdout(io.StringIO()), contextlib.suppress(SystemExit):\n"
        "    mpaid.cli.main(['--help'])\n"
        f"print(sorted(m for m in {HEAVY_MODULES!r} if m in sys.modules))\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == "[]"
