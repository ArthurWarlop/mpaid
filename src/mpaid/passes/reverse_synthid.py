"""SynthID spectral detection with reverse-SynthID's v4 codebook (experimental, Gemini only).

reverse-SynthID by Alosh Denny - github.com/aloshdenny/reverse-SynthID (reverse-SynthID Research
License v1.0: non-commercial use only, attribution required). Only its detection code is used,
never its removal code (``CLAUDE.md`` rule 6), and nothing of it is copied into this repository
(rule 8): ``scripts/fetch_weights.py reverse_synthid`` downloads, at commit ``b110836``,

- ``src/extraction/robust_extractor.py``, whose ``detect_from_v4_codebook`` this pass calls, and
- ``artifacts/spectral_codebook_v4.npz``, the v4 codebook,

both checked against their SHA-256 before every load. The codebook is a zip of ``.npy`` arrays;
:class:`Codebook` reads only its numeric arrays, with ``allow_pickle=False``. Its object arrays
(profile keys, colour names) are pickles and are never loaded: a profile's model and size come
from the member names instead.

The codebook has one profile per (Gemini model, height, width): Nano Banana 2
(``gemini-3.1-flash-image-preview``) and Nano Banana Pro (``nano-banana-pro-preview``), at 7
resolutions each. For each profile at the image's exact size, the detector compares the image's
FFT phase with the codebook's consensus phase at the 128 most coherent carrier bins of each
channel, and maps the weighted phase match through upstream's sigmoid. The pass reports the best
profile. Unlike upstream, which resizes to the nearest profile, it abstains on any other size,
and it abstains when no profile finds a watermark: the absence of SynthID says nothing about
whether an image is real.
"""

from __future__ import annotations

import importlib.util
import io
import re
import sys
import zipfile
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from types import ModuleType
from typing import Any, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.image import LoadedImage
from mpaid.passes.base import Family, Input, PassMeta, PassResult
from mpaid.weights import WeightFile, verified_path

MODEL_ID: Final = "reverse-synthid-v4-b110836"
_COMMIT: Final = "b11083676fd3ee3ff97ce9d03c0e409e46905902"
_RAW: Final = f"https://raw.githubusercontent.com/aloshdenny/reverse-SynthID/{_COMMIT}/"

WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        _RAW + "src/extraction/robust_extractor.py",
        "robust_extractor.py",
        sha256="cd294938e2c23162da34e133b7e62dc237a4febd154e1b22bd5fa09de154ad4f",
        size=39_030,
    ),
    WeightFile(
        MODEL_ID,
        _RAW + "artifacts/spectral_codebook_v4.npz",
        "spectral_codebook_v4.npz",
        sha256="f105de83ae3aca85330793bf8780d4bcd364a1df009685c1abf24af26dbe5366",
        size=24_320_656,
    ),
)

THRESHOLD: Final = 0.5
"""Upstream's ``is_watermarked``: confidence above 0.5, a weighted phase match above 0.52."""

_MEMBER: Final = re.compile(r"(?P<model>[^/|]+)\|(?P<h>\d+)x(?P<w>\d+)/cons\.npy")
_MIN_FORMAT: Final = 5


@dataclass(frozen=True)
class Profile:
    """The arrays of one codebook profile that detection reads, at full spectrum size."""

    model: str
    shape: tuple[int, int]
    consensus_coherence: NDArray[np.float32]
    consensus_phase: NDArray[np.float32]


def _full_spectrum(half: NDArray[np.float64], h: int, w: int, *, odd: bool) -> NDArray[np.float64]:
    """Expand an rfft half spectrum (h, w // 2 + 1, c) to (h, w, c) by conjugate symmetry.

    ``X[k, l] = conj(X[-k mod h, -l mod w])``: a magnitude-like array is mirrored, a phase is
    mirrored and negated (``odd``).
    """
    rw = w // 2 + 1
    full = np.zeros((h, w, *half.shape[2:]), dtype=half.dtype)
    full[:, :rw] = half
    if w > 2:
        rows = (h - np.arange(h)) % h
        cols = w - np.arange(rw, w)
        mirrored = full[rows[:, None], cols[None, :]]
        full[:, rw:] = -mirrored if odd else mirrored
    return full


class Codebook:
    """reverse-SynthID's v4 codebook, read without unpickling anything.

    Offers the ``get_profile(h, w, model)`` that upstream's detector calls, for exact sizes only.
    """

    def __init__(self, path: Path) -> None:
        self._zip = zipfile.ZipFile(path)
        version = int(self._array("format_version.npy"))
        if version < _MIN_FORMAT:
            raise ValueError(f"{path.name}: codebook format {version}, expected >= {_MIN_FORMAT}")
        keys: list[tuple[str, int, int]] = []
        for name in self._zip.namelist():
            m = _MEMBER.fullmatch(name)
            if m:
                keys.append((m["model"], int(m["h"]), int(m["w"])))
        self.keys: tuple[tuple[str, int, int], ...] = tuple(sorted(keys))
        self._profiles: dict[tuple[str, int, int], Profile] = {}

    def _array(self, name: str) -> NDArray[Any]:
        with self._zip.open(name) as member:
            return cast(NDArray[Any], np.load(io.BytesIO(member.read()), allow_pickle=False))

    def models_for(self, h: int, w: int) -> list[str]:
        """The models with a profile at exactly this size."""
        return [m for (m, kh, kw) in self.keys if (kh, kw) == (h, w)]

    def profile(self, model: str, h: int, w: int) -> Profile:
        key = (model, h, w)
        if key not in self._profiles:
            if key not in self.keys:
                raise KeyError(f"no profile {model} {h}x{w}")
            prefix = f"{model}|{h}x{w}/"
            # The same dtype steps as upstream's loader, so that ties among the top carriers
            # break the same way.
            cons = self._array(prefix + "cons.npy").astype(np.float64) / 255.0
            scale = float(self._array(prefix + "phase__scale.npy"))
            phase = self._array(prefix + "phase.npy").astype(np.float64) * scale
            self._profiles[key] = Profile(
                model=model,
                shape=(h, w),
                consensus_coherence=_full_spectrum(cons, h, w, odd=False).astype(np.float32),
                consensus_phase=_full_spectrum(phase, h, w, odd=True).astype(np.float32),
            )
        return self._profiles[key]

    def get_profile(
        self, h: int, w: int, model: str | None = None
    ) -> tuple[Profile, tuple[str, int, int], bool]:
        """Upstream's interface; only exact (model, h, w) matches exist here."""
        if model is None:
            models = self.models_for(h, w)
            if not models:
                raise KeyError(f"no profile at {h}x{w}")
            model = models[0]
        return self.profile(model, h, w), (model, h, w), True


@cache
def _upstream(path: str) -> ModuleType:
    """reverse-SynthID's ``robust_extractor`` module, from its verified download."""
    spec = importlib.util.spec_from_file_location("mpaid_upstream_robust_extractor", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # its dataclass needs to find its own module
    spec.loader.exec_module(module)
    return module


class ReverseSynthID:
    """P(AI) when a Gemini SynthID carrier pattern matches; abstains otherwise."""

    meta: Final = PassMeta(
        id="reverse_synthid",
        version="1",
        family=Family.WATERMARK,
        license="reverse-SynthID Research License v1.0",
        inputs=frozenset({Input.PIXELS}),
    )

    def __init__(self) -> None:
        self._codebook: Codebook | None = None
        self._extractor: Any = None

    def _load(self) -> tuple[Codebook, Any]:
        if self._codebook is None:
            module = _upstream(str(verified_path(WEIGHTS[0])))
            self._codebook = Codebook(verified_path(WEIGHTS[1]))
            self._extractor = module.RobustSynthIDExtractor()
        return self._codebook, self._extractor

    def run(self, image: LoadedImage) -> PassResult:
        codebook, extractor = self._load()
        h, w = image.height, image.width
        models = codebook.models_for(h, w)
        if not models:
            return self.meta.abstain(f"no codebook profile at {h}x{w}")
        found: dict[str, dict[str, object]] = {}
        for model in models:
            result = extractor.detect_from_v4_codebook(np.asarray(image.rgb), codebook, model=model)
            details = cast(dict[str, object], result.details)
            found[model] = {
                "confidence": round(float(result.confidence), 4),
                "phase_match": round(float(result.phase_match), 4),
                "per_channel": [
                    round(float(s), 4)
                    for s in cast(list[float], details.get("per_channel_scores", []))
                ],
            }
        best = max(found, key=lambda m: cast(float, found[m]["confidence"]))
        confidence = cast(float, found[best]["confidence"])
        evidence: dict[str, object] = {"profile": f"{best}/{h}x{w}", "profiles": found}
        if confidence <= THRESHOLD:
            return self.meta.abstain("no SynthID match", evidence=evidence)
        return self.meta.result(confidence, evidence=evidence)
