"""Tests for mpaid.image: one decoding path for every pass."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import ImageLoadError, load_image


def encode(image: Image.Image, fmt: str, **params: Any) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, format=fmt, **params)
    return buffer.getvalue()


def gradient(width: int = 32, height: int = 24) -> Image.Image:
    rgb = np.zeros((height, width, 3), dtype=np.uint8)
    rgb[..., 0] = np.linspace(0, 255, width, dtype=np.uint8)[None, :]
    rgb[..., 1] = np.linspace(0, 255, height, dtype=np.uint8)[:, None]
    rgb[..., 2] = 128
    return Image.fromarray(rgb)


def test_png_keeps_bytes_hash_and_exact_pixels() -> None:
    original = gradient()
    data = encode(original, "PNG")
    image = load_image(data)
    assert image.data == data
    assert image.sha256 == hashlib.sha256(data).hexdigest()
    assert (image.format, image.mode, image.n_frames) == ("PNG", "RGB", 1)
    assert (image.width, image.height) == (32, 24)
    assert image.rgb.shape == (24, 32, 3)
    assert image.rgb.dtype == np.uint8
    np.testing.assert_array_equal(image.rgb, np.asarray(original))
    assert image.path is None


def test_jpeg_from_a_path_records_the_path(tmp_path: Path) -> None:
    path = tmp_path / "photo.jpg"
    path.write_bytes(encode(gradient(), "JPEG", quality=90))
    for source in (path, str(path)):
        image = load_image(source)
        assert image.path == path
        assert image.format == "JPEG"
        assert image.sha256 == hashlib.sha256(path.read_bytes()).hexdigest()


def test_pixels_are_read_only() -> None:
    image = load_image(encode(gradient(), "PNG"))
    with pytest.raises(ValueError, match="read-only"):
        image.rgb[0, 0, 0] = 1


def test_pil_returns_an_independent_copy() -> None:
    image = load_image(encode(gradient(), "PNG"))
    copy = image.pil()
    copy.putpixel((0, 0), (1, 2, 3))
    assert tuple(image.rgb[0, 0]) == (0, 0, 128)
    assert copy.size == (image.width, image.height)


@pytest.mark.parametrize(
    ("mode", "fmt"),
    [("L", "PNG"), ("1", "PNG"), ("LA", "PNG"), ("RGBA", "PNG"), ("CMYK", "JPEG"), ("RGB", "WEBP")],
)
def test_common_modes_become_rgb(mode: str, fmt: str) -> None:
    image = load_image(encode(gradient().convert(mode), fmt))
    assert image.mode == mode
    assert image.rgb.shape == (24, 32, 3)


def test_grayscale_is_replicated_to_three_channels() -> None:
    image = load_image(encode(gradient().convert("L"), "PNG"))
    np.testing.assert_array_equal(image.rgb[..., 0], image.rgb[..., 1])
    np.testing.assert_array_equal(image.rgb[..., 1], image.rgb[..., 2])


def test_palette_with_partial_transparency_loads_without_warnings() -> None:
    # Pillow warns when such images go straight to RGB; pytest turns warnings into errors.
    data = encode(gradient().convert("P"), "PNG", transparency=bytes([0, 128]))
    image = load_image(data)
    assert image.mode == "P"
    assert image.rgb.shape == (24, 32, 3)


def test_animated_gif_decodes_the_first_frame() -> None:
    frames = [Image.new("RGB", (8, 8), color) for color in [(255, 0, 0), (0, 0, 255)]]
    buffer = io.BytesIO()
    frames[0].save(buffer, format="GIF", save_all=True, append_images=frames[1:])
    image = load_image(buffer.getvalue())
    assert image.n_frames == 2
    assert tuple(image.rgb[0, 0]) == (255, 0, 0)


def test_sixteen_bit_images_are_refused_not_clipped() -> None:
    deep = Image.fromarray(np.full((8, 8), 40000, dtype=np.uint16))
    with pytest.raises(ImageLoadError, match="unsupported pixel mode"):
        load_image(encode(deep, "PNG"))


def test_garbage_bytes_are_refused() -> None:
    with pytest.raises(ImageLoadError, match="cannot decode in-memory image"):
        load_image(b"definitely not an image")


def test_truncated_files_are_refused() -> None:
    data = encode(gradient(256, 256), "JPEG")
    with pytest.raises(ImageLoadError, match="cannot decode"):
        load_image(data[: len(data) // 2])


def test_decompression_bombs_are_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(Image, "MAX_IMAGE_PIXELS", 100)
    with pytest.raises(ImageLoadError, match="decompression bomb"):
        load_image(encode(gradient(), "PNG"))  # 768 pixels, over twice the limit


def test_a_missing_file_raises_file_not_found(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "missing.png")
