"""Load and validate the registry: ``registry/{datasets,models,papers,repos}.yaml``.

Every model, dataset, paper and third-party repository MPAID uses or evaluates is
recorded there with its license (CLAUDE.md rule 8). The fields of each file are
documented at its top; this module is the executable version of that documentation.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final, cast

import yaml

from mpaid.passes.base import Family

KINDS: Final = ("datasets", "models", "papers", "repos")
SCHEMA_VERSION: Final = 1

GATING: Final = frozenset({"none", "click-through", "approval"})
LICENSE_FLAGS: Final = frozenset(
    {"non-commercial", "research-only", "no-redistribution", "copyleft", "custom"}
)
MODEL_FORMATS: Final = frozenset({"safetensors", "pickle", "onnx", "other"})
REPO_USAGE: Final = frozenset({"reference", "wrapped", "vendored"})
FAMILIES: Final = frozenset(f.value for f in Family)
PAPER_TOPICS: Final = FAMILIES | {"fusion", "benchmark", "dataset", "survey", "backbone"}
MODEL_FAMILIES: Final = FAMILIES | {"data-tool"}
"""A model is a pass family, or ``data-tool`` when it only helps build the data."""

_ID: Final = re.compile(r"[a-z0-9][a-z0-9._-]*")
_SHA256: Final = re.compile(r"[0-9a-f]{64}")
_COMMIT: Final = re.compile(r"[0-9a-f]{7,40}")

Check = Callable[[object], str | None]
"""Returns an error message, or None when the value is valid."""


def _non_empty_str(value: object) -> str | None:
    return None if isinstance(value, str) and value.strip() else "must be a non-empty string"


def _identifier(value: object) -> str | None:
    if isinstance(value, str) and _ID.fullmatch(value):
        return None
    return "must match [a-z0-9][a-z0-9._-]*"


def _https_url(value: object) -> str | None:
    if isinstance(value, str) and value.startswith("https://") and len(value) > len("https://"):
        return None
    return "must be an https:// URL"


def _commit(value: object) -> str | None:
    if isinstance(value, str) and _COMMIT.fullmatch(value):
        return None
    return "must be a commit hash (7-40 lowercase hex characters)"


def _year(value: object) -> str | None:
    if isinstance(value, int) and not isinstance(value, bool) and 1990 <= value <= 2100:
        return None
    return "must be a year such as 2026"


def _string_list(value: object) -> str | None:
    if isinstance(value, list) and all(
        isinstance(item, str) and item.strip() for item in cast(list[object], value)
    ):
        return None
    return "must be a list of non-empty strings"


def _one_of(allowed: frozenset[str]) -> Check:
    def check(value: object) -> str | None:
        if isinstance(value, str) and value in allowed:
            return None
        return f"must be one of: {', '.join(sorted(allowed))}"

    return check


def _subset_of(allowed: frozenset[str], *, non_empty: bool = False) -> Check:
    def check(value: object) -> str | None:
        if _string_list(value) is not None:
            return "must be a list of strings"
        items = cast(list[str], value)
        if non_empty and not items:
            return "must not be empty"
        unknown = sorted(set(items) - allowed)
        if unknown:
            return f"has unknown values {unknown}; allowed: {', '.join(sorted(allowed))}"
        return None

    return check


def _sha256_map(value: object) -> str | None:
    if not isinstance(value, dict):
        return "must be a mapping {file: sha256}, or {} before download"
    for name, digest in cast(dict[object, object], value).items():
        if not (isinstance(name, str) and name.strip()):
            return "has an empty or non-string file name"
        if not (isinstance(digest, str) and _SHA256.fullmatch(digest)):
            return f"has a digest for {name!r} that is not 64 lowercase hex characters"
    return None


_COMMON_LICENSE: Final[dict[str, tuple[Check, bool]]] = {
    "license": (_non_empty_str, True),
    "license_flags": (_subset_of(LICENSE_FLAGS), False),
}

# field -> (check, required)
SCHEMAS: Final[Mapping[str, Mapping[str, tuple[Check, bool]]]] = {
    "datasets": {
        "id": (_identifier, True),
        "name": (_non_empty_str, True),
        "url": (_https_url, True),
        "version": (_non_empty_str, True),
        **_COMMON_LICENSE,
        "gating": (_one_of(GATING), True),
        "size": (_non_empty_str, True),
        "sha256": (_sha256_map, True),
        "generators": (_string_list, True),
        "real_sources": (_string_list, True),
        "contamination": (_string_list, True),
        "datasheet": (_non_empty_str, False),
        "notes": (_non_empty_str, False),
    },
    "models": {
        "id": (_identifier, True),
        "name": (_non_empty_str, True),
        "url": (_https_url, True),
        "version": (_non_empty_str, True),
        **_COMMON_LICENSE,
        "gating": (_one_of(GATING), True),
        "size": (_non_empty_str, True),
        "sha256": (_sha256_map, True),
        "format": (_one_of(MODEL_FORMATS), True),
        "family": (_one_of(MODEL_FAMILIES), True),
        "trained_on": (_string_list, True),
        "backbone": (_non_empty_str, False),
        "paper": (_identifier, False),
        "repo": (_identifier, False),
        "notes": (_non_empty_str, False),
    },
    "papers": {
        "id": (_identifier, True),
        "title": (_non_empty_str, True),
        "url": (_https_url, True),
        "year": (_year, True),
        "venue": (_non_empty_str, True),
        "topics": (_subset_of(PAPER_TOPICS, non_empty=True), True),
        "code": (_https_url, False),
        "weights": (_https_url, False),
        "notes": (_non_empty_str, False),
    },
    "repos": {
        "id": (_identifier, True),
        "name": (_non_empty_str, True),
        "url": (_https_url, True),
        "commit": (_commit, True),
        **_COMMON_LICENSE,
        "usage": (_one_of(REPO_USAGE), True),
        "paper": (_identifier, False),
        "notes": (_non_empty_str, False),
    },
}

Entry = dict[str, object]
Registry = dict[str, list[Entry]]


class RegistryError(ValueError):
    """The registry is invalid. ``errors`` lists every problem found."""

    def __init__(self, errors: list[str]) -> None:
        super().__init__("invalid registry:\n  " + "\n  ".join(errors))
        self.errors = errors


def validate_entries(kind: str, entries: object) -> list[str]:
    """Check one file's ``entries`` against its schema; return the problems (empty if valid)."""
    schema = SCHEMAS[kind]
    if not isinstance(entries, list):
        return [f"{kind}: 'entries' must be a list"]
    errors: list[str] = []
    for index, raw in enumerate(cast(list[object], entries)):
        if not isinstance(raw, dict):
            errors.append(f"{kind}[{index}]: must be a mapping")
            continue
        entry = cast(dict[object, object], raw)
        label = f"{kind}[{index}] ({entry.get('id', '?')})"
        for key in entry:
            if key not in schema:
                errors.append(f"{label}: unknown field {key!r}")
        for name, (check, required) in schema.items():
            if name not in entry:
                if required:
                    errors.append(f"{label}: missing required field {name!r}")
                continue
            problem = check(entry[name])
            if problem is not None:
                errors.append(f"{label}: {name!r} {problem}")
    return errors


def load_registry(directory: Path) -> Registry:
    """Load and validate all four registry files in ``directory``.

    Raises:
        RegistryError: listing every problem found, across all files.
    """
    errors: list[str] = []
    registry: Registry = {}
    seen_ids: dict[str, str] = {}
    for kind in KINDS:
        path = directory / f"{kind}.yaml"
        if not path.is_file():
            errors.append(f"{path.name}: file is missing")
            continue
        with path.open(encoding="utf-8") as handle:
            document: object = yaml.safe_load(handle)
        if not isinstance(document, dict):
            errors.append(f"{path.name}: must be a mapping with 'schema_version' and 'entries'")
            continue
        top = cast(dict[object, object], document)
        if set(top) != {"schema_version", "entries"}:
            errors.append(f"{path.name}: top-level keys must be exactly schema_version and entries")
            continue
        if top["schema_version"] != SCHEMA_VERSION:
            errors.append(f"{path.name}: schema_version must be {SCHEMA_VERSION}")
            continue
        problems = validate_entries(kind, top["entries"])
        errors.extend(problems)
        if problems:
            continue
        entries = [
            {str(k): v for k, v in cast(dict[object, object], e).items()}
            for e in cast(list[object], top["entries"])
        ]
        for entry in entries:
            entry_id = str(entry["id"])
            if entry_id in seen_ids:
                errors.append(f"{kind}: duplicate id {entry_id!r} (also in {seen_ids[entry_id]})")
            seen_ids[entry_id] = kind
        registry[kind] = entries
    if errors:
        raise RegistryError(errors)
    return registry
