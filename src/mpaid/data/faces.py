"""Face filter for real photo sets that may show private individuals (``CLAUDE.md`` rule 9).

Some established datasets of camera photos include people who never agreed to be in a benchmark:
HDR+ shows its authors' friends and family, and MIT-Adobe FiveK's own 'person' tags miss some.
Every image of those datasets is checked with YuNet, a small face detector (MIT license), and an
image with a detected face is excluded from every split. Nothing about a face is stored: only how
many were found, the best score and the largest face's size in pixels.

YuNet finds faces of about 10 to 300 pixels, so each image is searched at several scales (its
long side at most 2048, 640 and 320 pixels): small faces at the largest, faces that fill the
frame at the smallest. It misses faces that lie on their side, so a photo with an EXIF orientation is
searched both upright and as stored. The score threshold is lower than YuNet's usual 0.9, because a missed
face matters more here than a dropped landscape.

The model is fetched from upstream at a pinned commit into ``<data root>/models/`` and checked
against its SHA-256 (registry id ``yunet-2026may``). OpenCV is an optional dependency (the
``data`` extra), imported only here, when a detector is built.
"""

from __future__ import annotations

import importlib
import io
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Final

import numpy as np
from PIL import Image, ImageOps

from mpaid import paths
from mpaid.data import manifest as mf
from mpaid.data.download import RemoteFile, fetch

MODEL_ID: Final = "yunet-2026may"
MODEL: Final = RemoteFile(
    url=(
        "https://media.githubusercontent.com/media/opencv/opencv_zoo/"
        "eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet/"
        "face_detection_yunet_2026may.onnx"
    ),
    path="yunet/face_detection_yunet_2026may.onnx",
    size=229738,
    sha256="ebafce4e3c118d6554634be5c27ab333b4c047a9a8c3faf1d7cf93101c22f0f0",
)

SCALES: Final = (2048, 640, 320)
"""Long sides, in pixels, at which an image is searched (never upscaled)."""
ORIENTATION: Final = 0x0112
"""The EXIF tag that says how to turn the stored pixels upright."""
SCORE_THRESHOLD: Final = 0.6
NMS_THRESHOLD: Final = 0.3

FILTERED_DATASETS: Final = frozenset(
    {
        "commons-phone-photos",
        "frontier-2026-10",
        "hdrplus-final",
        "mit-adobe-fivek",
        "raise-1k",
        "scmi30-iitrpr",
    }
)
"""Datasets whose images with a detected face are excluded."""

REAL_ONLY: Final = frozenset({"frontier-2026-10"})
"""Datasets of :data:`FILTERED_DATASETS` whose real images alone are checked: their AI images
show no real person."""


@dataclass(frozen=True)
class Faces:
    """What the filter keeps about an image: never the faces themselves."""

    count: int
    """Most faces found at any one scale."""
    score: float
    """Best detection score, 0 when there is none."""
    size: int
    """Longer side of the largest face found, in pixels of the original image."""

    @property
    def found(self) -> bool:
        return self.count > 0


def parameters() -> dict[str, Any]:
    """Everything the filter's result depends on besides the images; stored with it."""
    return {
        "model": MODEL_ID,
        "scales": list(SCALES),
        "score_threshold": SCORE_THRESHOLD,
        "nms_threshold": NMS_THRESHOLD,
        "exif_orientation": "upright and as stored",
        "datasets": sorted(FILTERED_DATASETS),
    }


def models_dir() -> Path:
    return paths.data_root() / "models"


def fetch_model() -> Path:
    """Download the model if needed and return its verified path."""
    fetch(MODEL, models_dir())
    return models_dir() / MODEL.path


def scaled_sizes(width: int, height: int) -> list[tuple[int, int]]:
    """The (width, height) at which an image is searched, largest first, without repeats."""
    out: list[tuple[int, int]] = []
    for side in SCALES:
        s = min(1.0, side / max(width, height))
        size = (max(1, round(width * s)), max(1, round(height * s)))
        if size not in out:
            out.append(size)
    return out


def merge(detections: list[tuple[int, float, float]]) -> Faces:
    """Combine per-scale results ``(count, best score, largest face side in original pixels)``."""
    if not detections:
        return Faces(0, 0.0, 0)
    return Faces(
        count=max(c for c, _s, _z in detections),
        score=max(s for _c, s, _z in detections),
        size=round(max(z for _c, _s, z in detections)),
    )


class Detector:
    """YuNet through OpenCV's ``FaceDetectorYN``."""

    def __init__(self, model: Path) -> None:
        cv2: Any = importlib.import_module("cv2")
        self._detector: Any = cv2.FaceDetectorYN.create(
            str(model), "", (320, 320), SCORE_THRESHOLD, NMS_THRESHOLD, 5000
        )

    def detect(self, image: Image.Image) -> Faces:
        rgb = mf.rgb_image(image)
        width, height = rgb.size
        found: list[tuple[int, float, float]] = []
        for w, h in scaled_sizes(width, height):
            scaled = rgb if (w, h) == (width, height) else rgb.resize((w, h), Image.Resampling.BOX)
            bgr = np.ascontiguousarray(np.asarray(scaled)[:, :, ::-1])
            self._detector.setInputSize((w, h))
            _ok, faces = self._detector.detect(bgr)
            if faces is None or len(faces) == 0:
                continue
            table = np.asarray(faces, dtype=np.float64)
            side = float(np.maximum(table[:, 2], table[:, 3]).max()) * width / w
            found.append((len(table), float(table[:, -1].max()), side))
        return merge(found)

    def detect_bytes(self, data: bytes) -> Faces | None:
        """``None`` when the bytes cannot be decoded."""
        try:
            with Image.open(io.BytesIO(data)) as im:
                im.load()
                upright = ImageOps.exif_transpose(im)
                found = [self.detect(upright)]
                if im.getexif().get(ORIENTATION, 1) != 1:
                    found.append(self.detect(im))
                return merge([(f.count, f.score, f.size) for f in found if f.found])
        except mf.DECODE_ERRORS:
            return None
