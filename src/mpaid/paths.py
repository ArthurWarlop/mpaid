"""Where MPAID keeps data: one data root outside the repository (docs/PLAN.md section 4.2)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Final

DATA_ROOT_ENV_VAR: Final = "MPAID_DATA_ROOT"
DEFAULT_DATA_ROOT: Final = "~/mpaid-data"


def data_root() -> Path:
    """The data root: ``$MPAID_DATA_ROOT`` if set and not blank, else ``~/mpaid-data``.

    Always absolute. Nothing is created here; downloaders create what they need.
    """
    raw = os.environ.get(DATA_ROOT_ENV_VAR, "").strip() or DEFAULT_DATA_ROOT
    return Path(raw).expanduser().absolute()


def cache_dir() -> Path:
    """The score-cache directory, ``<data root>/cache``."""
    return data_root() / "cache"
