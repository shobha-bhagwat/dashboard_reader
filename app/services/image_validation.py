"""Validate uploaded PNG/JPEG image bytes before downstream processing."""

from __future__ import annotations

import io
from pathlib import PurePath

from PIL import Image, ImageOps, UnidentifiedImageError

PNG_MIME = "image/png"
JPEG_MIME = "image/jpeg"
_FORMATS = {".png": ("PNG", PNG_MIME), ".jpg": ("JPEG", JPEG_MIME), ".jpeg": ("JPEG", JPEG_MIME)}


class ImageValidationError(ValueError):
    """An uploaded image failed a named validation check."""


def validate_image(
    data: bytes,
    filename: str,
    content_type: str | None,
    *,
    max_bytes: int = 5 * 1024 * 1024,
    max_pixels: int = 20_000_000,
) -> Image.Image:
    """Validate upload metadata and image header, then return a detached oriented image."""
    if not data:
        raise ImageValidationError("Image is empty.")
    if len(data) > max_bytes:
        raise ImageValidationError(f"Image exceeds the {max_bytes}-byte upload limit.")
    suffix = PurePath(filename).suffix.lower()
    expected = _FORMATS.get(suffix)
    if expected is None:
        raise ImageValidationError("File extension must be .png, .jpg, or .jpeg.")
    expected_format, expected_mime = expected
    if content_type and content_type.lower().split(";", 1)[0].strip() != expected_mime:
        raise ImageValidationError("Declared MIME type does not match the file extension.")
    magic = b"\x89PNG\r\n\x1a\n" if expected_format == "PNG" else b"\xff\xd8\xff"
    magic_ok = data.startswith(magic)
    if not magic_ok:
        raise ImageValidationError("Image signature does not match the file extension.")

    try:
        with Image.open(io.BytesIO(data)) as source:
            if source.format != expected_format:
                raise ImageValidationError(
                    "Decoded image format does not match the file extension."
                )
            width, height = source.size
            if width <= 0 or height <= 0 or width * height > max_pixels:
                raise ImageValidationError(f"Image exceeds the {max_pixels}-pixel limit.")
            source.load()
            oriented = ImageOps.exif_transpose(source)
            normalized = oriented.copy()
            normalized.format = source.format
            return normalized
    except ImageValidationError:
        raise
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as exc:
        raise ImageValidationError("Image is corrupt or cannot be decoded.") from exc
