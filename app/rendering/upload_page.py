"""Accessible upload page rendering."""

from html import escape

from app.config import Settings
from app.services.image_validation import ALLOWED_EXTENSIONS


def render_upload_page(settings: Settings, css_href: str = "/static/app.css") -> str:
    size_mb = settings.max_upload_bytes / (1024 * 1024)
    size = f"{size_mb:g} MB" if size_mb.is_integer() else f"{settings.max_upload_bytes:,} bytes"
    accept = ",".join((*ALLOWED_EXTENSIONS, "image/png", "image/jpeg"))
    mode_notice = (
        "<p>This image is sent to OpenAI for analysis.</p>"
        if settings.mode == "live"
        else "<p>Answers come from saved sample responses.</p>"
    )
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Dashboard Reader</title><link rel="stylesheet" href="'
        f'{escape(css_href, quote=True)}"></head><body>'
        '<a class="skip-link" href="#main">Skip to main content</a>'
        '<header><h1>Dashboard Reader</h1></header><main id="main">'
        "<p>Upload one dashboard screenshot to receive an accessible reading page. "
        "Every number is labelled “read” or “estimated”.</p>"
        "<p>Do not upload confidential or personal data.</p>"
        f"{mode_notice}"
        "<p>The app does not keep the image after the request. The web framework may use a "
        "temporary file while processing the upload.</p>"
        '<form method="post" action="/analyze" enctype="multipart/form-data">'
        '<label for="file">Dashboard screenshot</label>'
        f'<input id="file" name="file" type="file" accept="{escape(accept, quote=True)}" required '
        'aria-describedby="upload-hint">'
        f'<p id="upload-hint">Maximum file size: {escape(size)}. '
        f"Maximum image size: {settings.max_pixels:,} pixels.</p>"
        '<button type="submit">Analyze dashboard</button></form>'
        '<p id="upload-status" role="status" aria-live="polite"></p>'
        '</main><script src="/static/upload.js" defer></script></body></html>'
    )
