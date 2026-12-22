from io import BytesIO

import pytest
from PIL import Image

from app.services.image_validation import ImageValidationError, validate_image


def image_bytes(format_name: str, size: tuple[int, int] = (8, 6)) -> bytes:
    stream = BytesIO()
    Image.new("RGB", size, color="navy").save(stream, format=format_name)
    return stream.getvalue()


def test_valid_png_is_accepted() -> None:
    image = validate_image(image_bytes("PNG"), "dashboard.png", "image/png")
    assert image.format == "PNG"
    assert image.size == (8, 6)


def test_valid_jpeg_is_accepted() -> None:
    image = validate_image(image_bytes("JPEG"), "dashboard.jpg", "image/jpeg")
    assert image.format == "JPEG"


def test_oversized_upload_is_rejected() -> None:
    with pytest.raises(ImageValidationError, match="upload limit"):
        validate_image(image_bytes("PNG"), "dashboard.png", "image/png", max_bytes=10)


def test_corrupt_image_is_rejected() -> None:
    with pytest.raises(ImageValidationError, match="corrupt"):
        validate_image(b"\x89PNG\r\n\x1a\nnot-an-image", "dashboard.png", "image/png")


def test_wrong_mime_type_is_rejected() -> None:
    with pytest.raises(ImageValidationError, match="MIME"):
        validate_image(image_bytes("PNG"), "dashboard.png", "image/jpeg")


def test_mismatched_extension_is_rejected() -> None:
    with pytest.raises(ImageValidationError, match="signature"):
        validate_image(image_bytes("PNG"), "dashboard.jpg", "image/jpeg")


def test_pixel_limit_is_checked_from_header() -> None:
    with pytest.raises(ImageValidationError, match="pixel limit"):
        validate_image(
            image_bytes("PNG", (100, 100)), "dashboard.png", "image/png", max_pixels=9999
        )


def test_decompression_bomb_error_has_pixels_kind(monkeypatch) -> None:
    def reject(_stream):
        raise Image.DecompressionBombError("details are private")

    monkeypatch.setattr(Image, "open", reject)
    with pytest.raises(ImageValidationError) as caught:
        validate_image(b"\x89PNG\r\n\x1a\nbytes", "dashboard.png", "image/png")
    assert caught.value.kind == "pixels"
