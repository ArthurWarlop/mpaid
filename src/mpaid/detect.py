"""Detect AI-generated images with the default fusion, from image files alone.

This is the Python side of ``mpaid scan`` (``docs/PLAN.md`` section 3.4). It needs the weights of
the fusion's passes (``mpaid fetch``), never the benchmark's datasets: the fusion's fitted
parameters ship with the package (``mpaid/fusion/params``).

    from mpaid.detect import detect

    found = detect("photo.jpg")
    print(found.verdict, found.score)

To scan many images, build one :class:`Detector` and call it on each: the passes' weights load
once, on the first image.
"""

from __future__ import annotations

import time
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Final

from mpaid.fusion.base import VERDICT_KEY, Fusion
from mpaid.fusion.registry import DEFAULT, load_fusion
from mpaid.image import LoadedImage, load_image
from mpaid.passes.base import Pass, PassResult
from mpaid.passes.registry import load_pass, weights_of
from mpaid.weights import WeightFile

DEFAULT_FUSION: Final = DEFAULT[0]
"""The fusion ``mpaid scan`` and :func:`detect` use unless told otherwise."""
IMAGE_SUFFIXES: Final = frozenset(
    {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff", ".gif", ".heic", ".avif"}
)
"""File extensions a folder scan picks up (case ignored). Files named directly are always read."""


@dataclass(frozen=True, slots=True)
class Detection:
    """The answer for one image: the fused verdict and score, and what each pass found."""

    verdict: str
    """``ai``, ``real`` or ``inconclusive``; ``error`` when the file could not be read."""
    score: float | None
    """The fused P(AI), or ``None`` when no pass scored (or on an error)."""
    evidence: Mapping[str, object] = field(default_factory=dict[str, object])
    """The fusion's evidence: regime, votes, short-circuits and the model it used."""
    passes: Mapping[str, PassResult] = field(default_factory=dict[str, PassResult])
    path: str | None = None
    sha256: str | None = None
    error: str | None = None
    runtime_ms: float = 0.0

    def to_json(self) -> dict[str, Any]:
        """A JSON-serializable summary, one entry per pass included."""
        return {
            "path": self.path,
            "sha256": self.sha256,
            "verdict": self.verdict,
            "score": self.score,
            "evidence": dict(self.evidence),
            "passes": {
                p: {
                    "version": r.version,
                    "score": r.score,
                    "abstain_reason": r.abstain_reason,
                    "evidence": dict(r.evidence),
                    "runtime_ms": round(r.runtime_ms, 1),
                }
                for p, r in self.passes.items()
            },
            "error": self.error,
            "runtime_ms": round(self.runtime_ms, 1),
        }


class Detector:
    """A fusion and the passes it reads, loaded once and reused for every image."""

    def __init__(self, fusion: str = DEFAULT_FUSION) -> None:
        self.fusion: Fusion = load_fusion(fusion)
        self.passes: dict[str, Pass] = {
            c.pass_id: load_pass(c.pass_id) for c in self.fusion.meta.components
        }

    def weights(self) -> tuple[WeightFile, ...]:
        """Every weight file the passes load, each once."""
        out: list[WeightFile] = []
        for pass_id in self.passes:
            out.extend(w for w in weights_of(pass_id) if w not in out)
        return tuple(out)

    def missing_weights(self) -> tuple[WeightFile, ...]:
        """The weight files not yet downloaded (``mpaid fetch`` gets them)."""
        return tuple(w for w in self.weights() if not w.path.is_file())

    def __call__(self, image: str | Path | bytes | LoadedImage) -> Detection:
        """Run every pass and the fusion on one image. Raises on an unreadable image."""
        start = time.perf_counter()
        loaded = image if isinstance(image, LoadedImage) else load_image(image)
        results = {pass_id: p.run(loaded) for pass_id, p in self.passes.items()}
        fused = self.fusion.fuse(results)
        evidence = dict(fused.evidence)
        verdict = str(evidence.pop(VERDICT_KEY, "inconclusive"))
        return Detection(
            verdict=verdict,
            score=fused.score,
            evidence=evidence,
            passes=results,
            path=None if loaded.path is None else str(loaded.path),
            sha256=loaded.sha256,
            runtime_ms=(time.perf_counter() - start) * 1000,
        )

    def scan(self, paths: Iterable[Path]) -> Iterable[Detection]:
        """One :class:`Detection` per image, in order; an unreadable file gives ``error``."""
        for path in paths:
            try:
                yield self(path)
            except (OSError, ValueError) as exc:  # ImageLoadError is a ValueError
                yield Detection(verdict="error", score=None, path=str(path), error=str(exc))


def image_files(targets: Iterable[str | Path], *, recursive: bool = False) -> list[Path]:
    """The files to scan: each file named, and the image files of each folder, sorted."""
    out: list[Path] = []
    for target in targets:
        path = Path(target)
        if path.is_dir():
            found = path.rglob("*") if recursive else path.iterdir()
            out.extend(
                sorted(f for f in found if f.is_file() and f.suffix.lower() in IMAGE_SUFFIXES)
            )
        elif path.exists():
            out.append(path)
        else:
            raise FileNotFoundError(f"{path}: no such file or folder")
    return out


def detect(image: str | Path | bytes | LoadedImage, fusion: str = DEFAULT_FUSION) -> Detection:
    """Detect one image with a new :class:`Detector` (for many images, reuse one instead)."""
    return Detector(fusion)(image)
