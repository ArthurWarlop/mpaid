"""Downloaded model weights: fetched on request, checked against their SHA-256, loaded safely.

Weights are never fetched while a pass runs: ``scripts/fetch_weights.py`` downloads them into
``<data root>/models/<model id>/`` (``CLAUDE.md``, "Network"), and a pass that finds its file
missing says which command to run. Every load recomputes the file's SHA-256 against the value a
pass declares, which ``make test`` checks against ``registry/models.yaml``.

Safetensors files load as plain tensors. A pickle checkpoint loads only through
:func:`load_pickle`, :func:`load_pickle_member` for one published inside a zip archive, or
:func:`load_pickle_tensor` for a file that is one bare tensor. All go through ``_load``, the one
audited ``torch.load`` call in MPAID: ``weights_only=True``, after the SHA-256 check, on the CPU
(``CLAUDE.md`` rule 10).

PyTorch and safetensors are imported inside the functions that need them, so this module
imports without the ``ml`` extra.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import urllib.parse
import zipfile
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Final

from mpaid import paths
from mpaid.data.download import RemoteFile, fetch

if TYPE_CHECKING:
    import torch

_CHUNK: Final = 8 << 20


class WeightsError(RuntimeError):
    """A weight file is missing or does not match its recorded SHA-256."""


@dataclass(frozen=True, slots=True)
class WeightFile:
    """One downloaded weight file of a model in ``registry/models.yaml``."""

    model_id: str
    """The model's id in ``registry/models.yaml``."""
    url: str
    """Where the file is fetched from, pinned to a revision."""
    filename: str
    """The file's name in the model's directory, and its key in the registry's ``sha256`` map."""
    sha256: str
    size: int

    def __post_init__(self) -> None:
        if len(self.sha256) != 64 or any(c not in "0123456789abcdef" for c in self.sha256):
            raise ValueError(f"{self.model_id}: sha256 must be 64 lowercase hex characters")
        if "/" in self.filename or self.filename in ("", ".", ".."):
            raise ValueError(f"{self.model_id}: filename must be a plain file name")
        if self.size <= 0:
            raise ValueError(f"{self.model_id}: size must be positive")

    @classmethod
    def hugging_face(
        cls, model_id: str, repo: str, revision: str, filename: str, *, sha256: str, size: int
    ) -> WeightFile:
        """A file of a Hugging Face model repository at a pinned revision."""
        url = f"https://huggingface.co/{repo}/resolve/{revision}/{urllib.parse.quote(filename)}"
        return cls(model_id, url, filename, sha256, size)

    @property
    def path(self) -> Path:
        return models_dir() / self.model_id / self.filename


def models_dir() -> Path:
    """``<data root>/models``."""
    return paths.data_root() / "models"


def fetch_weights(weights: WeightFile, *, progress: Callable[[int], None] | None = None) -> Path:
    """Download ``weights`` if needed (resumable) and return its verified path."""
    item = RemoteFile(
        url=weights.url,
        path=f"{weights.model_id}/{weights.filename}",
        size=weights.size,
        sha256=weights.sha256,
    )
    fetch(item, models_dir(), progress=progress)
    return weights.path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(_CHUNK):
            digest.update(block)
    return digest.hexdigest()


def verified_path(weights: WeightFile) -> Path:
    """The weight file's path, after checking it exists and matches its SHA-256."""
    path = weights.path
    if not path.is_file():
        raise WeightsError(
            f"{weights.model_id}: {path} is missing; fetch it with "
            f"`uv run python scripts/fetch_weights.py {weights.model_id}`"
        )
    actual = sha256_of(path)
    if actual != weights.sha256:
        raise WeightsError(
            f"{weights.model_id}: {path} has SHA-256 {actual}, expected {weights.sha256}; "
            "delete it and fetch it again"
        )
    return path


def load_safetensors(weights: WeightFile) -> dict[str, torch.Tensor]:
    """The tensors of a verified safetensors file, on the CPU."""
    from safetensors.torch import load_file  # pyright: ignore[reportUnknownVariableType]

    return load_file(str(verified_path(weights)), device="cpu")


def load_pickle(weights: WeightFile) -> Mapping[str, object]:
    """A verified pickle checkpoint, unpickled with ``weights_only=True`` on the CPU.

    ``weights_only=True`` restricts unpickling to tensors and plain containers, so a checkpoint
    cannot run code; the SHA-256 check makes sure it is the file recorded in the registry.
    """
    path = verified_path(weights)
    return _unpickle(weights, path, str(path))


def load_pickle_member(weights: WeightFile, member: str) -> Mapping[str, object]:
    """A pickle checkpoint stored as ``member`` of a verified zip archive, loaded as above.

    The archive's SHA-256 covers the member, which is read into memory, never extracted.
    """
    path = verified_path(weights)
    try:
        with zipfile.ZipFile(path) as archive:
            data = archive.read(member)
    except KeyError:
        raise WeightsError(f"{weights.model_id}: {path} has no member {member!r}") from None
    except zipfile.BadZipFile as error:
        raise WeightsError(f"{weights.model_id}: {path} is not a zip archive") from error
    return _unpickle(weights, io.BytesIO(data), f"{path}:{member}")


def load_pickle_tensor(weights: WeightFile) -> torch.Tensor:
    """A verified pickle that holds one tensor and nothing else, loaded as above."""
    import torch

    path = verified_path(weights)
    loaded = _load(path)
    if not isinstance(loaded, torch.Tensor):
        raise WeightsError(f"{weights.model_id}: {path} is not a tensor")
    return loaded


SAFE_GLOBALS: Final = (argparse.Namespace,)
"""Classes a checkpoint may hold besides tensors and plain containers. ``argparse.Namespace``
only stores attributes and runs no code when it is rebuilt; training scripts save their
arguments with it (OmniAID)."""


def _load(source: Path | io.BytesIO) -> object:
    """The one call to ``torch.load``, restricted to tensors, plain containers and
    :data:`SAFE_GLOBALS`."""
    import torch

    with torch.serialization.safe_globals(list(SAFE_GLOBALS)):
        return torch.load(source, map_location="cpu", weights_only=True)  # noqa: TID251


def _unpickle(weights: WeightFile, source: Path | io.BytesIO, name: str) -> Mapping[str, object]:
    loaded = _load(source)
    if not isinstance(loaded, Mapping):
        raise WeightsError(f"{weights.model_id}: {name} is not a mapping of names to values")
    items: list[tuple[object, object]] = list(loaded.items())  # pyright: ignore[reportUnknownArgumentType]
    return {str(k): v for k, v in items}
