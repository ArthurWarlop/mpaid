"""The pixels-only tracks: clean and robust copies of every image (docs/PLAN.md sections 4.4, 4.5).

Real photos in the source datasets are mostly small camera JPEGs, and fakes are mostly large PNGs,
so a detector could learn the file instead of the picture. Both pixels-only tracks therefore start
from one canonical image, made the same way for every image of either class:

1. decode the first frame, apply the EXIF orientation, put transparent pixels on white, reduce
   high-bit-depth images to 8 bits, and convert to sRGB with the embedded ICC profile, if any;
2. compress it once as JPEG at quality :data:`PRE_QUALITY` and decode it again, so that both
   classes have a JPEG past: most real photos already have one, and the leakage test found that a
   low-quality one stays faintly visible after step 3 (``docs/datasets/leakage.md``);
3. center-crop the largest square and downscale it to 256 x 256 (Lanczos). Images whose short side
   is below :data:`MIN_SIDE` are left out of the pixels-only tracks, so every image is downscaled
   by at least 8/9 and no earlier JPEG grid stays aligned. Nothing of the file's metadata is kept.

**Clean** stores the canonical image once as a baseline JPEG at quality 90 (4:2:0). **Robust**
applies a chain of degradations like those of NTIRE 2026 (crop, resize, colour, blur or sharpen,
noise, a screenshot-like rescale with a border) and ends with one to three JPEG compressions at
qualities 50 to 95, the last of which is stored. The chain of each image is drawn from a seed made
from its image id, so it is the same on every machine and in every run; :func:`robust_plan`
returns it as JSON-ready operations, which are kept so that results can be sliced by degradation.

The decisions to normalize this way are recorded in the decision log of ``docs/PLAN.md``
(2026-12-07; step 2 added the same day after the leakage test). Whether a classifier can still tell the classes apart from file-level or
compression-history features is checked by the leakage test, not assumed here.
"""

from __future__ import annotations

import hashlib
import io
from typing import Any, Final, cast

import numpy as np
from numpy.typing import NDArray
from PIL import Image, ImageCms, ImageFilter, ImageOps

from mpaid.data import manifest as mf

TRACKS: Final = ("clean", "robust")
SIZE: Final = 256
"""Side of the canonical square, in pixels."""
MIN_SIDE: Final = 288
"""Smallest short side kept: 256 / 288 = 8/9, the gentlest downscale any image gets."""
CLEAN_QUALITY: Final = 90
PRE_QUALITY: Final = 75
"""Quality of the JPEG every image gets before the crop (step 2 above)."""
SUBSAMPLING: Final = 2
"""Pillow's code for 4:2:0 chroma subsampling, used for every JPEG written here."""

ROBUST_P: Final[dict[str, float]] = {
    "crop": 0.3,
    "resize": 0.4,
    "color": 0.4,
    "blur": 0.25,
    "sharpen": 0.15,
    "noise": 0.3,
    "screenshot": 0.1,
}
"""Probability that each degradation is in an image's chain (blur and sharpen never both)."""
JPEG_QUALITIES: Final = (50, 95)
JPEG_COMPRESSIONS: Final = (1, 3)

_CREATE_PROFILE: Final = cast(Any, ImageCms.createProfile)  # pyright: ignore[reportUnknownMemberType]
_SRGB: Final = ImageCms.ImageCmsProfile(_CREATE_PROFILE("sRGB"))
_ALPHA_MODES: Final = frozenset({"RGBA", "LA", "PA", "RGBa", "La"})


class TrackError(ValueError):
    """The image cannot enter the pixels-only tracks; ``reason`` says why."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def parameters() -> dict[str, Any]:
    """Everything that decides the tracks, recorded next to the results."""
    return {
        "size": SIZE,
        "min_side": MIN_SIDE,
        "resample": "lanczos",
        "crop": "center square",
        "clean_quality": CLEAN_QUALITY,
        "pre_quality": PRE_QUALITY,
        "subsampling": "4:2:0",
        "color": "embedded ICC to sRGB (perceptual), alpha on white, EXIF orientation applied",
        "robust_p": ROBUST_P,
        "jpeg_qualities": list(JPEG_QUALITIES),
        "jpeg_compressions": list(JPEG_COMPRESSIONS),
        "seed": "sha256('mpaid-robust:' + image_id)",
    }


# --- Canonical image ----------------------------------------------------------------------------


def _eight_bit(im: Image.Image) -> Image.Image:
    if im.mode in mf.HIGH_BIT_MODES:
        return mf.gray_image(im)
    if im.mode in {"P", "PA"}:
        im = im.convert("RGBA")
    if im.mode in _ALPHA_MODES:
        rgba = im.convert("RGBA")
        white = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        return Image.alpha_composite(white, rgba).convert("RGB")
    if im.mode not in {"RGB", "L", "CMYK"}:
        return im.convert("RGB")
    return im


def _square(im: Image.Image) -> Image.Image:
    width, height = im.size
    side = min(width, height)
    if side < MIN_SIDE:
        raise TrackError("too-small")
    left, top = (width - side) // 2, (height - side) // 2
    box = (left, top, left + side, top + side)
    return im.resize((SIZE, SIZE), Image.Resampling.LANCZOS, box=box)


def _to_srgb(im: Image.Image, icc: bytes | None) -> tuple[Image.Image, str]:
    if icc:
        try:
            source = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            out = ImageCms.profileToProfile(im, source, _SRGB, outputMode="RGB")
            if out is not None:
                return out, "converted"
        except (ImageCms.PyCMSError, OSError, ValueError, TypeError):
            return im.convert("RGB"), "failed"
    return im.convert("RGB"), "none"


def canonical(data: bytes) -> tuple[Image.Image, dict[str, Any]]:
    """The 256 x 256 sRGB image both tracks start from, and facts about how it was made.

    Raises :class:`TrackError` with reason ``"too-small"`` or ``"undecodable"``.
    """
    try:
        with Image.open(io.BytesIO(data)) as opened:
            opened.load()
            icc = opened.info.get("icc_profile")
            side = min(opened.size)
            if side < MIN_SIDE:
                raise TrackError("too-small")
            oriented = ImageOps.exif_transpose(opened)
            srgb, color = _to_srgb(_eight_bit(oriented), icc if isinstance(icc, bytes) else None)
            with Image.open(io.BytesIO(jpeg(srgb, PRE_QUALITY))) as past:
                out = _square(past.convert("RGB"))
    except TrackError:
        raise
    except mf.DECODE_ERRORS as exc:
        raise TrackError("undecodable") from exc
    return out, {"side": int(side), "icc": color}


def jpeg(im: Image.Image, quality: int) -> bytes:
    """Baseline JPEG with no metadata: no EXIF, no ICC profile, no comment."""
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=quality, subsampling=SUBSAMPLING, optimize=False)
    return buf.getvalue()


def clean(im: Image.Image) -> bytes:
    """The clean-track file of a canonical image."""
    return jpeg(im, CLEAN_QUALITY)


# --- Robust degradations ------------------------------------------------------------------------


def _rng(key: str) -> np.random.Generator:
    digest = hashlib.sha256(f"mpaid-robust:{key}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "big"))


def _u(rng: np.random.Generator, low: float, high: float) -> float:
    return round(float(rng.uniform(low, high)), 3)


def robust_plan(key: str) -> list[dict[str, Any]]:
    """The degradation chain of the image with id ``key``: a list of JSON-ready operations."""
    rng = _rng(key)
    draws = {name: float(rng.random()) for name in ROBUST_P}
    ops: list[dict[str, Any]] = []
    if draws["crop"] < ROBUST_P["crop"]:
        ops.append(
            {"op": "crop", "keep": _u(rng, 0.6, 0.95), "x": _u(rng, 0, 1), "y": _u(rng, 0, 1)}
        )
    if draws["resize"] < ROBUST_P["resize"]:
        ops.append(
            {"op": "resize", "factor": _u(rng, 0.5, 0.9), "restore": bool(rng.random() < 0.5)}
        )
    if draws["color"] < ROBUST_P["color"]:
        ops.append(
            {
                "op": "color",
                "gamma": _u(rng, 0.8, 1.25),
                "contrast": _u(rng, 0.85, 1.15),
                "brightness": _u(rng, 0.85, 1.15),
                "saturation": _u(rng, 0.8, 1.2),
            }
        )
    if draws["blur"] < ROBUST_P["blur"]:
        ops.append({"op": "blur", "sigma": _u(rng, 0.3, 1.5)})
    elif draws["sharpen"] < ROBUST_P["sharpen"]:
        ops.append({"op": "sharpen", "percent": int(rng.integers(30, 151))})
    if draws["noise"] < ROBUST_P["noise"]:
        ops.append({"op": "noise", "sigma": _u(rng, 1.0, 8.0), "seed": int(rng.integers(2**31))})
    if draws["screenshot"] < ROBUST_P["screenshot"]:
        ops.append(
            {
                "op": "screenshot",
                "scale": _u(rng, 0.6, 1.4),
                "border": int(rng.integers(8, 41)),
                "gray": int(rng.integers(0, 256)),
            }
        )
    low, high = JPEG_COMPRESSIONS
    for i in range(int(rng.integers(low, high + 1))):
        rescale = _u(rng, 0.7, 1.0) if i > 0 and rng.random() < 0.5 else 1.0
        quality = int(rng.integers(JPEG_QUALITIES[0], JPEG_QUALITIES[1] + 1))
        ops.append({"op": "jpeg", "quality": quality, "rescale": rescale})
    return ops


def _resized(im: Image.Image, factor: float, method: Image.Resampling) -> Image.Image:
    width, height = im.size
    size = (max(1, round(width * factor)), max(1, round(height * factor)))
    return im.resize(size, method)


def _color(im: Image.Image, op: dict[str, Any]) -> Image.Image:
    x: NDArray[np.float64] = np.asarray(im, dtype=np.float64) / 255.0
    x = np.power(x, float(op["gamma"]))
    x = (x - 0.5) * float(op["contrast"]) + 0.5
    x = x * float(op["brightness"])
    luma = (x @ np.array([0.299, 0.587, 0.114]))[..., None]
    x = luma + (x - luma) * float(op["saturation"])
    return Image.fromarray(np.rint(np.minimum(np.maximum(x, 0.0), 1.0) * 255.0).astype(np.uint8))


def _noise(im: Image.Image, op: dict[str, Any]) -> Image.Image:
    x: NDArray[np.float64] = np.asarray(im, dtype=np.float64)
    rng = np.random.default_rng(int(op["seed"]))
    x = x + rng.normal(0.0, float(op["sigma"]), x.shape)
    return Image.fromarray(np.rint(np.minimum(np.maximum(x, 0.0), 255.0)).astype(np.uint8))


def _apply(im: Image.Image, op: dict[str, Any]) -> Image.Image:
    name = op["op"]
    if name == "crop":
        width, height = im.size
        w, h = round(width * float(op["keep"])), round(height * float(op["keep"]))
        left = round((width - w) * float(op["x"]))
        top = round((height - h) * float(op["y"]))
        return im.crop((left, top, left + w, top + h))
    if name == "resize":
        small = _resized(im, float(op["factor"]), Image.Resampling.BICUBIC)
        return small.resize(im.size, Image.Resampling.BICUBIC) if op["restore"] else small
    if name == "color":
        return _color(im, op)
    if name == "blur":
        return im.filter(ImageFilter.GaussianBlur(float(op["sigma"])))
    if name == "sharpen":
        return im.filter(ImageFilter.UnsharpMask(radius=2, percent=int(op["percent"]), threshold=0))
    if name == "noise":
        return _noise(im, op)
    if name == "screenshot":
        scaled = _resized(im, float(op["scale"]), Image.Resampling.BILINEAR)
        border = int(op["border"])
        canvas = Image.new("RGB", (scaled.width, scaled.height + border), (int(op["gray"]),) * 3)
        canvas.paste(scaled, (0, border))
        return canvas
    raise ValueError(f"unknown degradation {name!r}")


def robust(im: Image.Image, plan: list[dict[str, Any]]) -> bytes:
    """The robust-track file of a canonical image: ``plan`` applied, ending with its last JPEG."""
    out = im.convert("RGB")
    data = b""
    for op in plan:
        if op["op"] != "jpeg":
            out = _apply(out, op)
            continue
        if float(op["rescale"]) < 1.0:
            out = _resized(out, float(op["rescale"]), Image.Resampling.BILINEAR)
        data = jpeg(out, int(op["quality"]))
        with Image.open(io.BytesIO(data)) as decoded:
            out = decoded.convert("RGB")
    if not data:
        raise ValueError("a robust plan must end with a JPEG compression")
    return data


def summary(plan: list[dict[str, Any]]) -> str:
    """Short label of a plan, such as ``"crop+blur+jpeg2"``, for slicing by degradation."""
    names = [op["op"] for op in plan if op["op"] != "jpeg"]
    return "+".join([*names, f"jpeg{sum(op['op'] == 'jpeg' for op in plan)}"])
