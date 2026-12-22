"""Fixed-message error page rendering."""

from html import escape

MESSAGES = {
    "empty": "Choose a non-empty PNG or JPEG image and try again.",
    "type": "This file type is not supported. Choose a PNG or JPEG image.",
    "size": "The uploaded file is too large.",
    "pixels": "The image dimensions are too large.",
    "corrupt": "The image could not be read. Choose a valid PNG or JPEG image.",
    "unavailable": "Dashboard analysis is temporarily unavailable. Please try again later.",
    "invalid_output": "The dashboard could not be interpreted. Please try another image.",
    "internal": "Something went wrong. Please try again.",
    "length_required": "The request must include a Content-Length header. Please try again.",
    "request_invalid": "The upload request was invalid. Choose a PNG or JPEG image and try again.",
}


def render_error_page(kind: str, css_href: str = "/static/app.css") -> str:
    message = MESSAGES.get(kind, MESSAGES["internal"])
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Dashboard Reader error</title><link rel="stylesheet" href="'
        f'{escape(css_href, quote=True)}"></head><body>'
        '<a class="skip-link" href="#main">Skip to main content</a>'
        '<header><h1>Dashboard Reader</h1></header><main id="main">'
        f'<p role="alert">{escape(message)}</p><p><a href="/">Return to upload page</a></p>'
        "</main></body></html>"
    )
