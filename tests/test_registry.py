"""Tests for mpaid.registry, the license and provenance registry (CLAUDE.md rule 8)."""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

import pytest
import yaml

from mpaid import registry

REPO_REGISTRY = Path(__file__).resolve().parents[1] / "registry"

MODEL: dict[str, Any] = {
    "id": "toy-detector-v1",
    "name": "Toy detector",
    "url": "https://example.org/toy-detector",
    "version": "0123456789abcdef0123456789abcdef01234567",
    "license": "Apache-2.0",
    "gating": "none",
    "size": "12 MB",
    "sha256": {"model.safetensors": "a" * 64},
    "format": "safetensors",
    "family": "vfm",
    "trained_on": ["toy-dataset"],
}


def write(directory: Path, kind: str, entries: list[Any]) -> None:
    document = {"schema_version": registry.SCHEMA_VERSION, "entries": entries}
    (directory / f"{kind}.yaml").write_text(yaml.safe_dump(document), encoding="utf-8")


def errors_for(directory: Path) -> list[str]:
    with pytest.raises(registry.RegistryError) as excinfo:
        registry.load_registry(directory)
    return excinfo.value.errors


@pytest.fixture
def registry_dir(tmp_path: Path) -> Path:
    for kind in registry.KINDS:
        write(tmp_path, kind, [])
    return tmp_path


def test_the_repository_registry_is_valid() -> None:
    loaded = registry.load_registry(REPO_REGISTRY)
    assert set(loaded) == set(registry.KINDS)


def test_a_complete_model_entry_is_accepted(registry_dir: Path) -> None:
    write(registry_dir, "models", [MODEL])
    assert registry.load_registry(registry_dir)["models"] == [MODEL]


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("url", "http://example.org/x", "https://"),
        ("sha256", {"model.safetensors": "abc"}, "64 lowercase hex"),
        ("family", "magic", "must be one of"),
        ("license_flags", ["free-for-all"], "free-for-all"),
        ("trained_on", "toy-dataset", "list of non-empty strings"),
        ("id", "Toy Detector", "must match"),
        ("license", "", "non-empty string"),
    ],
)
def test_invalid_fields_are_reported(
    registry_dir: Path, field: str, value: object, message: str
) -> None:
    write(registry_dir, "models", [{**MODEL, field: value}])
    [error] = errors_for(registry_dir)
    assert repr(field) in error
    assert message in error


def test_a_missing_required_field_is_reported(registry_dir: Path) -> None:
    entry = {key: value for key, value in MODEL.items() if key != "license"}
    write(registry_dir, "models", [entry])
    assert errors_for(registry_dir) == [
        "models[0] (toy-detector-v1): missing required field 'license'"
    ]


def test_unknown_fields_are_reported(registry_dir: Path) -> None:
    write(registry_dir, "models", [{**MODEL, "lisence": "MIT"}])
    assert "unknown field 'lisence'" in errors_for(registry_dir)[0]


def test_ids_are_unique_across_files(registry_dir: Path) -> None:
    repo = {
        "id": "toy-detector-v1",
        "name": "Toy",
        "url": "https://example.org/repo",
        "commit": "abc1234",
        "license": "MIT",
        "usage": "reference",
    }
    write(registry_dir, "models", [MODEL])
    write(registry_dir, "repos", [repo])
    assert errors_for(registry_dir) == ["repos: duplicate id 'toy-detector-v1' (also in models)"]


def test_every_problem_is_reported_at_once(registry_dir: Path) -> None:
    write(registry_dir, "models", [{**MODEL, "url": "ftp://x", "format": "zip"}])
    write(registry_dir, "papers", [{"id": "toy-paper"}])
    # 2 bad model fields + 5 missing paper fields (title, url, year, venue, topics)
    assert len(errors_for(registry_dir)) == 7


def test_paper_topics_must_be_known_and_non_empty(registry_dir: Path) -> None:
    paper = {
        "id": "toy-paper",
        "title": "A toy paper",
        "url": "https://example.org/paper",
        "year": 2026,
        "venue": "arXiv",
        "topics": [],
    }
    write(registry_dir, "papers", [paper])
    assert "'topics' must not be empty" in errors_for(registry_dir)[0]
    write(registry_dir, "papers", [{**paper, "topics": ["vfm", "astrology"]}])
    assert "astrology" in errors_for(registry_dir)[0]


def test_a_missing_file_and_a_wrong_schema_version_are_reported(registry_dir: Path) -> None:
    (registry_dir / "papers.yaml").unlink()
    (registry_dir / "repos.yaml").write_text("schema_version: 2\nentries: []\n", encoding="utf-8")
    errors = errors_for(registry_dir)
    assert "papers.yaml: file is missing" in errors
    assert "repos.yaml: schema_version must be 1" in errors


def test_pinned_checksum_files_match_their_registry_digests() -> None:
    """A dataset's SHA256SUMS copied to registry/checksums/ must hash to the digest it pins."""
    import hashlib

    repo = REPO_REGISTRY.parent
    loaded = registry.load_registry(REPO_REGISTRY)
    pinned = {
        str(name): str(digest)
        for entry in loaded["datasets"]
        for name, digest in cast(dict[object, object], entry["sha256"]).items()
        if str(name).startswith("registry/checksums/")
    }
    for name, digest in pinned.items():
        assert hashlib.sha256((repo / name).read_bytes()).hexdigest() == digest, name
    on_disk = {f"registry/checksums/{p.name}" for p in (REPO_REGISTRY / "checksums").glob("*")}
    assert on_disk <= set(pinned), f"unpinned checksum files: {sorted(on_disk - set(pinned))}"
