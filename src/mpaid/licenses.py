"""The licenses of MPAID's locked Python dependencies: ``registry/dependencies.yaml``.

CLAUDE.md rule 8 asks for the license of every code dependency in ``registry/``. Each package
of ``uv.lock`` (every platform, extra and dependency group) has one entry there, with the license
its own metadata declares: the ``License-Expression`` field, else a one-line ``License`` field,
else its ``License ::`` classifiers. A license that is not wholly permissive needs a flag.

:func:`check` compares the three sources: the lock file's package names, the registry, and the
metadata of the packages installed in the running environment (packages the environment lacks,
such as another platform's, are checked where they are installed). It needs no network.
"""

from __future__ import annotations

import importlib.metadata
import re
import tomllib
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from email.message import Message
from pathlib import Path
from typing import Final, cast

import yaml

from mpaid.registry import LICENSE_FLAGS

SCHEMA_VERSION: Final = 1
PROJECT: Final = "mpaid"
"""The project's own package, which ``uv.lock`` lists and the registry does not."""

PERMISSIVE: Final = frozenset(
    {
        # SPDX identifiers
        "0BSD",
        "Apache-2.0",
        "BSD-2-Clause",
        "BSD-3-Clause",
        "BSL-1.0",
        "CC0-1.0",
        "CNRI-Python",
        "ISC",
        "MIT",
        "MIT-0",
        "MIT-CMU",
        "PSF-2.0",
        "PSFL",
        "Unlicense",
        "Zlib",
        # names used by legacy License fields and trove classifiers
        "Apache 2.0",
        "Apache 2.0 License",
        "Apache Software License",
        "BSD",
        "BSD License",
        "ISC License",
        "ISC License (ISCL)",
        "MIT License",
        "Python Software Foundation License",
    }
)
"""License names that put no condition on MPAID beyond attribution."""

_CLASSIFIER_PREFIX: Final = "License :: "
_MAX_LICENSE_FIELD: Final = 80
"""A longer ``License`` field is the license's full text, not its name."""


def normalize(name: str) -> str:
    """A package name as PEP 503 compares it: lowercase, runs of ``-_.`` as one ``-``."""
    return re.sub(r"[-_.]+", "-", name).lower()


def declared_license(metadata: Message) -> str | None:
    """The license a distribution's metadata declares, or None when it declares none."""
    expression = metadata.get("License-Expression")
    if expression and expression.strip():
        return " ".join(expression.split())
    field = (metadata.get("License") or "").strip()
    if field and "\n" not in field and len(field) <= _MAX_LICENSE_FIELD and field != "UNKNOWN":
        return field
    values: Sequence[object] = metadata.get_all("Classifier") or []
    classifiers = [
        value.removeprefix(_CLASSIFIER_PREFIX).removeprefix("OSI Approved :: ")
        for value in (str(v) for v in values)
        if value.startswith(_CLASSIFIER_PREFIX)
    ]
    names = [name for name in classifiers if name != "OSI Approved"]
    return " OR ".join(sorted(set(names))) if names else None


def is_permissive(expression: str) -> bool:
    """True when every term of some ``OR`` alternative of ``expression`` is permissive.

    ``WITH`` exceptions only widen a license, so ``Apache-2.0 WITH LLVM-exception`` counts as
    ``Apache-2.0``. Parentheses are ignored: no declared expression nests them.
    """
    flat = expression.replace("(", " ").replace(")", " ")
    for alternative in re.split(r"\s+OR\s+", flat.strip()):
        terms = [re.split(r"\s+WITH\s+", t.strip())[0] for t in re.split(r"\s+AND\s+", alternative)]
        if terms and all(term.strip() in PERMISSIVE for term in terms):
            return True
    return False


def locked_packages(lock_file: Path) -> set[str]:
    """The normalized names of every package in ``uv.lock``, the project's own excluded."""
    with lock_file.open("rb") as handle:
        document = tomllib.load(handle)
    packages = cast(list[dict[str, object]], document.get("package", []))
    return {normalize(str(p["name"])) for p in packages} - {PROJECT}


@dataclass(frozen=True)
class Dependency:
    """One entry of ``registry/dependencies.yaml``."""

    name: str
    license: str
    license_flags: tuple[str, ...] = ()
    notes: str = ""


_FIELDS: Final = frozenset({"name", "license", "license_flags", "notes"})


def load_dependencies(path: Path) -> tuple[dict[str, Dependency], list[str]]:
    """The registry's entries by normalized name, and the problems in the file itself."""
    with path.open(encoding="utf-8") as handle:
        document: object = yaml.safe_load(handle)
    if not isinstance(document, dict):
        return {}, [f"{path.name}: must be a mapping with 'schema_version' and 'entries'"]
    top = cast(dict[str, object], document)
    if set(top) != {"schema_version", "entries"} or top["schema_version"] != SCHEMA_VERSION:
        return {}, [f"{path.name}: needs exactly schema_version: {SCHEMA_VERSION} and entries"]
    entries: dict[str, Dependency] = {}
    errors: list[str] = []
    for index, raw in enumerate(cast(list[object], top["entries"] or [])):
        label = f"{path.name}[{index}]"
        if not isinstance(raw, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        entry = cast(dict[str, object], raw)
        unknown = sorted(set(entry) - _FIELDS)
        name, license_ = entry.get("name"), entry.get("license")
        flags: object = entry.get("license_flags", [])
        notes = entry.get("notes", "")
        if unknown:
            errors.append(f"{label}: unknown fields {unknown}")
        if not (isinstance(name, str) and name.strip()):
            errors.append(f"{label}: 'name' must be a non-empty string")
            continue
        label = f"{path.name} ({name})"
        if not (isinstance(license_, str) and license_.strip()):
            errors.append(f"{label}: 'license' must be a non-empty string")
            continue
        if not isinstance(flags, list) or not all(
            f in LICENSE_FLAGS for f in cast(list[object], flags)
        ):
            errors.append(f"{label}: 'license_flags' must be a list of {sorted(LICENSE_FLAGS)}")
            continue
        if not isinstance(notes, str):
            errors.append(f"{label}: 'notes' must be a string")
            continue
        key = normalize(name)
        if key in entries:
            errors.append(f"{label}: listed twice")
        entries[key] = Dependency(name, license_, tuple(cast(list[str], flags)), notes)
    return entries, errors


def installed_licenses(
    distributions: Iterable[importlib.metadata.Distribution] | None = None,
) -> dict[str, str | None]:
    """The declared license of each installed distribution, by normalized name."""
    found = importlib.metadata.distributions() if distributions is None else distributions
    return {
        normalize(dist.metadata["Name"]): declared_license(cast(Message, dist.metadata))
        for dist in found
    }


def check(
    registry_file: Path, lock_file: Path, installed: Mapping[str, str | None] | None = None
) -> list[str]:
    """Every problem with ``registry_file``: empty when it matches the lock and the environment.

    - Every locked package has an entry, and every entry is a locked package.
    - An installed package's declared license is the one recorded (so an upgrade that changes
      it fails until the registry is updated); one that declares none needs a note saying where
      its license was read.
    - A license that is not wholly permissive carries a flag, and a permissive one none.
    """
    entries, errors = load_dependencies(registry_file)
    locked = locked_packages(lock_file)
    errors += [
        f"{name}: in uv.lock but not in {registry_file.name}"
        for name in sorted(locked - set(entries))
    ]
    errors += [
        f"{name}: in {registry_file.name} but not in uv.lock"
        for name in sorted(set(entries) - locked)
    ]
    current = installed_licenses() if installed is None else installed
    for key, entry in sorted(entries.items()):
        if key in current:
            declared = current[key]
            if declared is None and not entry.notes:
                errors.append(f"{entry.name}: declares no license; add a note saying where it is")
            elif declared is not None and declared != entry.license:
                errors.append(
                    f"{entry.name}: installed version declares {declared!r}, registry says "
                    f"{entry.license!r}"
                )
        permissive = is_permissive(entry.license)
        if not permissive and not entry.license_flags:
            errors.append(f"{entry.name}: {entry.license!r} is not wholly permissive; flag it")
        if permissive and entry.license_flags:
            errors.append(f"{entry.name}: {entry.license!r} is permissive but flagged")
    return errors


def entry_for(name: str, declared: str | None) -> Dependency:
    """A new registry entry from a package's declared license (flags left to a human)."""
    return Dependency(name, declared or "unknown")
