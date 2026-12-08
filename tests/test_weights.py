"""Weight files: their paths, the SHA-256 check and the safe loaders (mpaid.weights)."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from mpaid.weights import (
    WeightFile,
    WeightsError,
    load_pickle,
    load_safetensors,
    verified_path,
)


class NotATensor:
    """A custom class: a weights-only unpickler must refuse it."""

    def __init__(self) -> None:
        self.value = 1


@pytest.fixture(autouse=True)
def _data_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MPAID_DATA_ROOT", str(tmp_path / "data"))


def _weights_for(data: bytes, filename: str = "w.bin") -> WeightFile:
    weights = WeightFile(
        "toy-model", "https://example.org/w", filename, hashlib.sha256(data).hexdigest(), len(data)
    )
    weights.path.parent.mkdir(parents=True, exist_ok=True)
    weights.path.write_bytes(data)
    return weights


def test_hugging_face_url_is_pinned_to_the_revision(tmp_path: Path) -> None:
    w = WeightFile.hugging_face(
        "m", "Org/Repo", "abc123", "model file.safetensors", sha256="0" * 64, size=1
    )
    assert w.url == "https://huggingface.co/Org/Repo/resolve/abc123/model%20file.safetensors"
    assert w.path == tmp_path / "data" / "models" / "m" / "model file.safetensors"


@pytest.mark.parametrize(
    ("filename", "sha", "size"),
    [
        ("a/b", "0" * 64, 1),
        ("..", "0" * 64, 1),
        ("w", "A" * 64, 1),
        ("w", "0" * 63, 1),
        ("w", "0" * 64, 0),
    ],
)
def test_invalid_weight_files_are_refused(filename: str, sha: str, size: int) -> None:
    with pytest.raises(ValueError, match="m:"):
        WeightFile("m", "https://example.org", filename, sha, size)


def test_a_missing_file_names_the_fetch_command() -> None:
    w = WeightFile("toy-model", "https://example.org/w", "w.bin", "0" * 64, 1)
    with pytest.raises(WeightsError, match=r"fetch_weights\.py toy-model"):
        verified_path(w)


def test_a_changed_file_is_refused() -> None:
    w = _weights_for(b"original")
    w.path.write_bytes(b"tampered")
    with pytest.raises(WeightsError, match="expected"):
        verified_path(w)


def test_a_matching_file_is_returned() -> None:
    w = _weights_for(b"weights")
    assert verified_path(w) == w.path


def test_safetensors_load_on_the_cpu(tmp_path: Path) -> None:
    torch = pytest.importorskip("torch")
    save_file = pytest.importorskip("safetensors.torch").save_file
    source = tmp_path / "s.safetensors"
    save_file({"a": torch.arange(4.0)}, str(source))
    w = _weights_for(source.read_bytes(), "s.safetensors")
    loaded = load_safetensors(w)
    assert loaded["a"].device.type == "cpu"
    assert loaded["a"].tolist() == [0.0, 1.0, 2.0, 3.0]


def test_pickles_load_tensors_only(tmp_path: Path) -> None:
    torch = pytest.importorskip("torch")
    plain = tmp_path / "plain.pth"
    torch.save({"model": {"w": torch.ones(2)}, "epoch": 3}, plain)
    loaded = load_pickle(_weights_for(plain.read_bytes(), "plain.pth"))
    assert loaded["epoch"] == 3

    hostile = tmp_path / "hostile.pth"
    torch.save({"object": NotATensor()}, hostile)
    with pytest.raises(Exception, match="Weights only load failed"):
        load_pickle(_weights_for(hostile.read_bytes(), "hostile.pth"))


def test_every_pass_declares_the_weights_the_registry_records() -> None:
    from mpaid.passes import registry as passes
    from mpaid.registry import load_registry

    models = {
        str(e["id"]): e for e in load_registry(Path(__file__).parent.parent / "registry")["models"]
    }
    for pass_id in passes.PASSES:
        for w in passes.weights_of(pass_id):
            assert w.model_id in models, f"{pass_id}: {w.model_id} is not in registry/models.yaml"
            recorded = models[w.model_id]["sha256"]
            assert isinstance(recorded, dict)
            assert recorded.get(w.filename) == w.sha256, f"{pass_id}: {w.filename} SHA-256"
