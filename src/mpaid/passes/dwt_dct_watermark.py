"""The public DWT-DCT watermarks of Stable Diffusion, SDXL and FLUX.1 reference code.

Checklist rank 2, issue #8 (``docs/survey/watermark.md``). These generators embed a fixed public
message with invisible-watermark's ``dwtDct`` method (MIT). The decoder below is a vectorized numpy
version of that library's decode path, vendored in ``third_party/invisible-watermark`` and checked
against it bit for bit in the tests. No embedding code is included: MPAID is detection-only.

The decode: convert the image (in BGR order) to YUV, take the Haar approximation of the U channel,
cut it into 4 x 4 blocks, and read one bit per block from the largest non-DC coefficient
(``|value| mod 36 > 18``); block ``k`` votes for bit ``k mod n`` of an ``n``-bit message.

Messages, verified in each project's code (survey):

- SDXL: 48 bits ``0xB3EC907BB19E`` (Stability generative-models; diffusers' SDXL pipelines, by
  default when the package is installed);
- FLUX.1 reference CLI: ``0x2AFE879CF52E``, 46 bits (``bin()`` drops the leading zeros);
- SD 1.x reference script: the bytes ``StableDiffusionV1`` (136 bits);
- SD 2.x reference scripts: the bytes ``SDV2`` (32 bits).

Current reference code and diffusers flip RGB to BGR before embedding. Older diffusers releases
may not have, so both orders are decoded.

Thresholds were set on ``calib``'s real images, original files and clean track: no real image
reached 36/48 (SDXL), 36/46 (FLUX.1), 88/136 (SD 1.x) or 26/32 (SD 2.x). The thresholds sit
above those maxima: 40, 39, 100 and 30 matching bits. A match there scores 0.97, as strong but
forgeable evidence (anyone can embed these messages). Anything less is an abstention: resizing
and cropping erase the watermark, and most tools never embed it, so its absence says nothing.
"""

from __future__ import annotations

import importlib
import time
from typing import Any, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.image import LoadedImage
from mpaid.passes.base import Family, Input, PassMeta, PassResult


def _bits(value: int) -> tuple[bool, ...]:
    return tuple(bit == "1" for bit in bin(value)[2:])


def _byte_bits(text: bytes) -> tuple[bool, ...]:
    return tuple(bool(b) for b in np.unpackbits(np.array(list(text), dtype=np.uint8)))


MESSAGES: Final[dict[str, tuple[bool, ...]]] = {
    "sdxl": _bits(0xB3EC907BB19E),
    "flux1": _bits(0x2AFE879CF52E),
    "sd1": _byte_bits(b"StableDiffusionV1"),
    "sd2": _byte_bits(b"SDV2"),
}
THRESHOLDS: Final[dict[str, int]] = {"sdxl": 40, "flux1": 39, "sd1": 100, "sd2": 30}
"""Matching bits needed, above every real ``calib`` image (see the module docstring)."""
SCORE: Final = 0.97
SCALE: Final = 36.0
BLOCK: Final = 4
MIN_BLOCKS_PER_BIT: Final = 4
"""A message is checked only when each of its bits gets at least this many blocks."""


def _u_channel_approximation(bgr: NDArray[np.uint8]) -> NDArray[np.float64]:
    """The Haar approximation of the YUV U channel, as invisible-watermark computes it."""
    cv2: Any = importlib.import_module("cv2")
    pywt: Any = importlib.import_module("pywt")
    rows, cols = bgr.shape[0] // 4 * 4, bgr.shape[1] // 4 * 4
    yuv = cast(NDArray[np.uint8], cv2.cvtColor(np.ascontiguousarray(bgr), cv2.COLOR_BGR2YUV))
    approximation = cast(tuple[object, object], pywt.dwt2(yuv[:rows, :cols, 1], "haar"))[0]
    return np.asarray(approximation, dtype=np.float64)


def decode(bgr: NDArray[np.uint8], length: int) -> NDArray[np.bool_] | None:
    """The ``length`` bits invisible-watermark's dwtDct decoder reads from ``bgr``.

    None when the image has fewer than ``MIN_BLOCKS_PER_BIT`` blocks per bit.
    """
    frame = _u_channel_approximation(bgr)
    r, c = frame.shape[0] // BLOCK, frame.shape[1] // BLOCK
    if r * c < MIN_BLOCKS_PER_BIT * length:
        return None
    blocks = (
        frame[: r * BLOCK, : c * BLOCK]
        .reshape(r, BLOCK, c, BLOCK)
        .transpose(0, 2, 1, 3)
        .reshape(r * c, BLOCK * BLOCK)
    )
    ac = np.abs(blocks[:, 1:])
    largest = ac[np.arange(len(ac)), ac.argmax(axis=1)]
    votes = (largest % SCALE) > 0.5 * SCALE
    slot = np.arange(len(votes)) % length
    ones = np.bincount(slot, weights=votes, minlength=length)
    total = np.bincount(slot, minlength=length)
    return (ones / total) * 255 > 127


def matches(rgb: NDArray[np.uint8]) -> dict[str, int]:
    """Matching bits of each message, the better of the two channel orders, by ``name/order``."""
    found: dict[str, int] = {}
    for order, bgr in (("bgr", rgb[:, :, ::-1]), ("rgb", rgb)):
        for name, message in MESSAGES.items():
            bits = decode(bgr, len(message))
            if bits is not None:
                found[f"{name}/{order}"] = int((bits == np.array(message)).sum())
    return found


class DwtDctWatermark:
    """P(AI) from a public SD, SDXL or FLUX.1 invisible watermark; abstains when there is none."""

    meta: Final = PassMeta(
        id="dwt_dct_watermark",
        version="1",
        family=Family.WATERMARK,
        license="MIT",
        inputs=frozenset({Input.PIXELS}),
    )

    def run(self, image: LoadedImage) -> PassResult:
        start = time.perf_counter()
        found = matches(image.rgb)
        elapsed = (time.perf_counter() - start) * 1000
        if not found:
            return self.meta.abstain("too small to carry a watermark", runtime_ms=elapsed)
        best = max(found, key=lambda key: found[key] - THRESHOLDS[key.split("/")[0]])
        name = best.split("/")[0]
        evidence: dict[str, object] = {
            "best": best,
            "matched_bits": found[best],
            "bits": len(MESSAGES[name]),
            "threshold": THRESHOLDS[name],
        }
        if found[best] < THRESHOLDS[name]:
            return self.meta.abstain("no public watermark", evidence=evidence, runtime_ms=elapsed)
        return self.meta.result(SCORE, evidence=evidence, runtime_ms=elapsed)
