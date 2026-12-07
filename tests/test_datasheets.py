"""The datasheets' generated blocks match the registry and manifests (scripts/datasheets.py)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import yaml

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "datasheets.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("datasheets", SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ds = _load()


def test_every_dataset_with_a_manifest_has_a_current_datasheet() -> None:
    stale = [
        str(path.relative_to(REPO))
        for path, text in ds.rendered().items()
        if path.read_text() != text
    ]
    assert not stale, f"rerun `uv run python scripts/datasheets.py write`: {stale}"


def test_datasheets_are_written_and_linked_from_the_registry() -> None:
    entries = yaml.safe_load((REPO / "registry" / "datasets.yaml").read_text())["entries"]
    linked = {e["id"]: e.get("datasheet") for e in entries}
    for dataset_id in ds.datasets():
        assert linked[dataset_id] == f"docs/datasets/{dataset_id}.md"
        text = (REPO / linked[dataset_id]).read_text()
        assert "TODO" not in text
        for section in ("Composition", "Shortcuts and biases", "Contamination", "Labels"):
            assert f"## {section}\n" in text
    for path in linked.values():
        if path is not None:
            assert (REPO / path).is_file(), path
