"""Load an image once, for every pass.

A :class:`LoadedImage` keeps the original file bytes (for provenance, metadata and JPEG
forensics) next to the decoded RGB pixels (for watermark decoders and pixel detectors).
Loading never rotates, resizes or re-encodes anything: each pass does its own
preprocessing, so results can be keyed on the exact input file.

Inputs are untrusted. Pillow's decompression-bomb limit stays at its default, and files
that cannot be decoded raise :class:`ImageLoadError` instead of being half-read.
"""

from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final

import numpy as np
from numpy.typing import NDArray
from PIL import Image, UnidentifiedImageError

# Pillow modes that become 8-bit RGB without losing meaning. High-bit-depth modes
# ("I;16", "I", "F", ...) are refused rather than silently clipped; Phase 2 decides how
# to handle them (docs/PLAN.md).
_RGB_CONVERTIBLE_MODES: Final = frozenset(
    {"1", "L", "LA", "P", "PA", "RGB", "RGBA", "RGBX", "CMYK", "YCbCr"}
)
_PALETTE_MODES: Final = frozenset({"P", "PA"})

LOADER_VERSION: Final = "1"
"""Bump whenever :func:`load_image` would decode some file differently: it is part of the
score-cache key (``mpaid.cache``)."""
_DECODE_ERRORS: Final = (
    UnidentifiedImageError,
    Image.DecompressionBombError,
    OSError,
    EOFError,
    SyntaxError,  # Pillow raises it for some malformed PNG chunks
    ValueError,
)


class ImageLoadError(ValueError):
    """The input is not an image MPAID can decode."""


@dataclass(frozen=True, eq=False)
class LoadedImage:
    """An input image: its original bytes, their SHA-256, and its decoded RGB pixels."""

    data: bytes = field(repr=False)
    """The file exactly as read: container, metadata and compressed stream."""
    sha256: str
    """Hex SHA-256 of ``data``: the image's identity in manifests and the score cache."""
    format: str | None
    """Pillow format name, such as ``"JPEG"``, ``"PNG"`` or ``"WEBP"``."""
    mode: str
    """Pillow mode of the file before conversion, such as ``"RGB"``, ``"RGBA"`` or ``"P"``."""
    n_frames: int
    """Number of frames in the file. Only the first one is decoded."""
    rgb: NDArray[np.uint8] = field(repr=False)
    """Read-only ``(height, width, 3)`` array of the first frame: alpha dropped, no EXIF rotation."""
    path: Path | None = None
    """Where the file was read from, if it came from disk."""

    @property
    def width(self) -> int:
        return int(self.rgb.shape[1])

    @property
    def height(self) -> int:
        return int(self.rgb.shape[0])

    def pil(self) -> Image.Image:
        """A new, writable Pillow copy of :attr:`rgb`."""
        return Image.fromarray(self.rgb.copy())


def load_image(source: str | Path | bytes) -> LoadedImage:
    """Read and decode an image file, or an encoded image given as bytes.

    Raises:
        ImageLoadError: the data is not a decodable image, is truncated, exceeds Pillow's
            decompression-bomb limit, or uses a pixel mode that cannot become 8-bit RGB
            without losing meaning.
    """
    path: Path | None
    if isinstance(source, bytes):
        path, data = None, source
    else:
        path = Path(source)
        data = path.read_bytes()
    where = f"file {path}" if path is not None else "in-memory image"

    decoded: Image.Image | None = None
    try:
        with Image.open(io.BytesIO(data)) as im:
            fmt, mode = im.format, im.mode
            n_frames = int(getattr(im, "n_frames", 1))
            if mode in _RGB_CONVERTIBLE_MODES:
                # Palette images may carry transparency; going through RGBA applies it
                # the way Pillow recommends before dropping alpha.
                source_image = im.convert("RGBA") if mode in _PALETTE_MODES else im
                decoded = source_image.convert("RGB")
    except _DECODE_ERRORS as exc:
        raise ImageLoadError(f"cannot decode {where}: {exc}") from exc
    if decoded is None:
        raise ImageLoadError(
            f"unsupported pixel mode {mode!r} in {where}: high-bit-depth images are not handled yet"
        )

    rgb = np.asarray(decoded, dtype=np.uint8)
    rgb.setflags(write=False)
    return LoadedImage(
        data=data,
        sha256=hashlib.sha256(data).hexdigest(),
        format=fmt,
        mode=mode,
        n_frames=n_frames,
        rgb=rgb,
        path=path,
    )
