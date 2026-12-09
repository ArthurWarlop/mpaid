"""Check or update ``registry/dependencies.yaml``, the licenses of the locked Python packages.

Usage (from the repository root):

    uv run python scripts/dependency_licenses.py check
    uv run python scripts/dependency_licenses.py write

``check`` lists every mismatch between ``uv.lock``, the registry and the installed packages'
metadata, and exits 1 if there is one (``make test`` runs the same check). ``write`` adds an
entry for each locked package the registry lacks and drops entries no longer locked; for each
installed package it records the license its metadata declares, keeping flags and notes. Install
every extra first (``uv sync --extra ml --extra data``) so that it can read them all; a package
of another platform has to be entered by hand. Flags are never set automatically: review what
``check`` reports after a ``write``.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import sys
from pathlib import Path

import yaml

from mpaid import licenses

REPO = Path(__file__).resolve().parent.parent
REGISTRY = REPO / "registry" / "dependencies.yaml"
LOCK = REPO / "uv.lock"

HEADER = """\
# Licenses of the Python packages locked in uv.lock: every platform, extra and dependency group
# (CLAUDE.md rule 8). Checked by `make test` (src/mpaid/licenses.py); update with
# `uv run python scripts/dependency_licenses.py write`, then review.
#
# Required:
#   name     the package's name on PyPI
#   license  what the package's metadata declares: its License-Expression, else a one-line
#            License field, else its License classifiers joined with OR
# Optional:
#   license_flags  any of: non-commercial, research-only, no-redistribution, copyleft, custom;
#                  required when the license is not wholly permissive
#   notes    free text; required when the metadata declares no license (say where it was read)
"""


def render(entries: list[licenses.Dependency]) -> str:
    rows: list[dict[str, object]] = []
    for entry in sorted(entries, key=lambda e: licenses.normalize(e.name)):
        row: dict[str, object] = {"name": entry.name, "license": entry.license}
        if entry.license_flags:
            row["license_flags"] = list(entry.license_flags)
        if entry.notes:
            row["notes"] = entry.notes
        rows.append(row)
    body = yaml.safe_dump(
        {"schema_version": licenses.SCHEMA_VERSION, "entries": rows},
        sort_keys=False,
        width=100,
        allow_unicode=False,
    )
    return HEADER + body


def write() -> int:
    current, errors = licenses.load_dependencies(REGISTRY) if REGISTRY.exists() else ({}, [])
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    locked = licenses.locked_packages(LOCK)
    installed = licenses.installed_licenses()
    names = {
        licenses.normalize(d.metadata["Name"]): d.metadata["Name"]
        for d in importlib.metadata.distributions()
    }
    entries: list[licenses.Dependency] = []
    for key in sorted(locked):
        old = current.get(key)
        declared = installed.get(key)
        if old is None:
            entries.append(licenses.entry_for(names.get(key, key), declared))
        elif key in installed and declared is not None and declared != old.license:
            entries.append(licenses.Dependency(old.name, declared, old.license_flags, old.notes))
        else:
            entries.append(old)
    REGISTRY.write_text(render(entries), encoding="utf-8")
    print(f"wrote {len(entries)} entries to {REGISTRY.relative_to(REPO)}")
    return check()


def check() -> int:
    problems = licenses.check(REGISTRY, LOCK)
    for problem in problems:
        print(problem, file=sys.stderr)
    if not problems:
        print(f"{REGISTRY.relative_to(REPO)} matches uv.lock and the installed packages")
    return 1 if problems else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("command", choices=("check", "write"))
    args = parser.parse_args(argv)
    return write() if args.command == "write" else check()


if __name__ == "__main__":
    sys.exit(main())
