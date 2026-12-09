"""Tests for mpaid.licenses, the license registry of the locked Python packages (rule 8)."""

from __future__ import annotations

from email.message import Message
from pathlib import Path

import pytest
import yaml

from mpaid import licenses

REPO = Path(__file__).resolve().parents[1]


def metadata(**fields: str | list[str]) -> Message:
    message = Message()
    for key, value in fields.items():
        for item in value if isinstance(value, list) else [value]:
            message[key.replace("_", "-")] = item
    return message


def test_the_repository_registry_matches_the_lock_and_this_environment() -> None:
    problems = licenses.check(REPO / "registry" / "dependencies.yaml", REPO / "uv.lock")
    assert problems == []


@pytest.mark.parametrize(
    ("fields", "expected"),
    [
        ({"License_Expression": "MIT", "License": "BSD"}, "MIT"),
        ({"License": "BSD", "Classifier": ["License :: OSI Approved :: MIT License"]}, "BSD"),
        ({"License": "UNKNOWN", "Classifier": ["License :: OSI Approved :: MIT License"]}, "MIT License"),
        ({"License": "Line one\nline two", "Classifier": ["License :: OSI Approved :: BSD License"]}, "BSD License"),
        ({"License": "x" * 81}, None),
        ({"Classifier": ["Topic :: Science", "License :: OSI Approved :: BSD License", "License :: OSI Approved :: Apache Software License"]}, "Apache Software License OR BSD License"),
        ({}, None),
    ],
)  # fmt: skip
def test_the_declared_license_prefers_the_expression_then_the_field_then_classifiers(
    fields: dict[str, str | list[str]], expected: str | None
) -> None:
    assert licenses.declared_license(metadata(**fields)) == expected


@pytest.mark.parametrize(
    ("expression", "permissive"),
    [
        ("MIT", True),
        ("Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND BSD-3-Clause", True),
        ("Apache-2.0 OR BSD-2-Clause", True),
        ("(GPL-3.0-only OR MIT)", True),
        ("MPL-2.0 AND MIT", False),
        ("LGPL-3.0-or-later", False),
        ("CC-BY-NC-4.0", False),
        ("unknown", False),
    ],
)
def test_a_license_is_permissive_when_one_alternative_is_wholly_permissive(
    expression: str, permissive: bool
) -> None:
    assert licenses.is_permissive(expression) is permissive


def test_names_compare_as_pep_503_does() -> None:
    assert licenses.normalize("Typing_Extensions") == licenses.normalize("typing-extensions")
    assert licenses.normalize("zope.interface") == "zope-interface"


def write_lock(path: Path, *names: str) -> Path:
    body = "".join(f'[[package]]\nname = "{name}"\nversion = "1.0"\n\n' for name in names)
    path.write_text(body, encoding="utf-8")
    return path


def write_registry(path: Path, entries: list[dict[str, object]]) -> Path:
    document = {"schema_version": licenses.SCHEMA_VERSION, "entries": entries}
    path.write_text(yaml.safe_dump(document), encoding="utf-8")
    return path


def test_the_check_passes_when_lock_registry_and_metadata_agree(tmp_path: Path) -> None:
    lock = write_lock(tmp_path / "uv.lock", "mpaid", "numpy", "tqdm", "colorama")
    registry = write_registry(
        tmp_path / "dependencies.yaml",
        [
            {"name": "numpy", "license": "BSD-3-Clause"},
            {"name": "tqdm", "license": "MPL-2.0 AND MIT", "license_flags": ["copyleft"]},
            {"name": "colorama", "license": "BSD License", "notes": "Windows only"},
        ],
    )
    installed = {"numpy": "BSD-3-Clause", "tqdm": "MPL-2.0 AND MIT", "pytest": "MIT"}
    assert licenses.check(registry, lock, installed) == []


def test_the_check_reports_every_mismatch(tmp_path: Path) -> None:
    lock = write_lock(tmp_path / "uv.lock", "mpaid", "numpy", "tqdm", "pyyaml", "odd", "new")
    registry = write_registry(
        tmp_path / "dependencies.yaml",
        [
            {"name": "numpy", "license": "BSD-3-Clause"},
            {"name": "tqdm", "license": "MPL-2.0 AND MIT"},
            {"name": "PyYAML", "license": "MIT", "license_flags": ["custom"]},
            {"name": "odd", "license": "unknown"},
            {"name": "gone", "license": "MIT"},
        ],
    )
    installed = {"numpy": "BSD-3-Clause AND MIT", "tqdm": "MPL-2.0 AND MIT", "odd": None}
    problems = licenses.check(registry, lock, installed)
    assert problems == [
        "new: in uv.lock but not in dependencies.yaml",
        "gone: in dependencies.yaml but not in uv.lock",
        "numpy: installed version declares 'BSD-3-Clause AND MIT', registry says 'BSD-3-Clause'",
        "odd: declares no license; add a note saying where it is",
        "odd: 'unknown' is not wholly permissive; flag it",
        "PyYAML: 'MIT' is permissive but flagged",
        "tqdm: 'MPL-2.0 AND MIT' is not wholly permissive; flag it",
    ]


def test_a_malformed_entry_is_reported(tmp_path: Path) -> None:
    lock = write_lock(tmp_path / "uv.lock", "numpy")
    registry = write_registry(
        tmp_path / "dependencies.yaml",
        [{"name": "numpy", "license": "MIT", "license_flags": ["permissive"], "url": "x"}],
    )
    problems = licenses.check(registry, lock, {})
    assert any("unknown fields ['url']" in p for p in problems)
    assert any("'license_flags' must be a list" in p for p in problems)
