from html.parser import HTMLParser
from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from app.config import Settings
from app.main import create_app
from app.providers import ProviderError, ProviderUnavailable, get_provider
from tests.stubs.stub_dashboard import STUB_DOCUMENT


class StubProvider:
    def __init__(self, result=None, error=None):
        self.result = STUB_DOCUMENT if result is None else result
        self.error = error

    def extract(self, image):
        if self.error:
            raise self.error
        return self.result


class StylesheetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stylesheets = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "link" and values.get("rel") == "stylesheet":
            self.stylesheets.append(values.get("href"))


def assert_single_stylesheet(html):
    parser = StylesheetParser()
    parser.feed(html)
    assert parser.stylesheets == ["/static/app.css"]


def png(size=(4, 4)):
    output = BytesIO()
    Image.new("RGB", size, "white").save(output, format="PNG")
    return output.getvalue()


def client(provider=None, config=None):
    application = create_app(config or Settings())
    application.dependency_overrides[get_provider] = lambda: provider or StubProvider()
    return TestClient(application)


def upload(c, data, filename="dashboard.png", content_type="image/png"):
    return c.post("/analyze", files={"file": (filename, data, content_type)})


def test_upload_page_and_health():
    c = client()
    response = c.get("/")
    assert response.status_code == 200
    assert response.text.count("<h1") == 1
    assert 'for="file"' in response.text and 'id="file"' in response.text
    assert 'method="post" action="/analyze" enctype="multipart/form-data"' in response.text
    assert 'role="status" aria-live="polite"' in response.text
    assert c.get("/healthz").json() == {"status": "ok"}
    assert_single_stylesheet(response.text)


def test_upload_page_privacy_wording():
    text = client().get("/").text.lower()
    assert "does not keep the image after the request" in text
    assert "temporary file" in text
    assert not ("never stored" in text or "never written to disk" in text)


@pytest.mark.parametrize(
    ("mode", "wording"),
    [
        ("live", "this image is sent to openai for analysis"),
        ("recorded", "answers come from saved sample responses"),
    ],
)
def test_upload_page_discloses_provider_mode(mode, wording):
    response = client(config=Settings(mode=mode)).get("/")
    assert wording in response.text.lower()
    assert "temporary file" in response.text.lower()


def test_valid_png_and_response_security_headers():
    c = client()
    response = upload(c, png())
    assert response.status_code == 200
    assert "Sales dashboard" in response.text and "estimated" in response.text
    assert response.headers["cache-control"] == "no-store"
    for name in (
        "content-security-policy",
        "x-content-type-options",
        "referrer-policy",
        "x-frame-options",
    ):
        assert name in response.headers
    assert "<script" not in response.text and "style=" not in response.text


@pytest.mark.parametrize(
    ("data", "filename", "mime", "status"),
    [
        pytest.param(b"", "empty.png", "image/png", 400, id="empty-file"),
        pytest.param(png(), "x.gif", "image/gif", 415, id="wrong-extension"),
        pytest.param(b"not png", "x.png", "image/png", 400, id="wrong-magic-bytes"),
        pytest.param(b"x" * 101, "x.png", "image/png", 413, id="oversized-file"),
        pytest.param(png((3, 3)), "x.png", "image/png", 413, id="over-pixel-limit"),
        pytest.param(
            b"\x89PNG\r\n\x1a\n" + b"x" * 20,
            "x.png",
            "image/png",
            400,
            id="corrupt-image",
        ),
        pytest.param(
            png((1, 1)), "<script>x.png", "image/png", 200, id="script-filename-not-echoed"
        ),
    ],
)
def test_validation_errors_are_safe(data, filename, mime, status):
    c = client(config=Settings(max_upload_bytes=100, max_pixels=4))
    response = upload(c, data, filename, mime)
    assert response.status_code == status
    if filename == "<script>x.png":
        assert "<script>x.png" not in response.text
    else:
        assert 'role="alert"' in response.text


def test_provider_errors_are_safe():
    assert (
        upload(client(StubProvider(error=ProviderUnavailable("secret"))), png()).status_code == 503
    )
    invalid = upload(client(StubProvider(result={"bad": "data"})), png())
    assert invalid.status_code == 502 and "validation" not in invalid.text.lower()
    unexpected = upload(client(StubProvider(error=RuntimeError("secret"))), png())
    assert unexpected.status_code == 500 and "secret" not in unexpected.text


def test_schema_provider_error_returns_calm_502_page():
    response = upload(
        client(StubProvider(error=ProviderError("schema validation failed twice", "issues"))),
        png(),
    )
    assert response.status_code == 502
    assert "could not be interpreted" in response.text
    assert "schema validation failed twice" not in response.text


def test_static_has_security_headers():
    response = client().get("/static/app.css")
    assert response.status_code == 200
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["content-type"].startswith("text/css")


def test_error_page_has_one_correct_stylesheet_link():
    response = upload(client(), b"", "empty.png")
    assert response.status_code == 400
    assert_single_stylesheet(response.text)


def test_successful_result_has_one_correct_stylesheet_link():
    response = upload(client(), png())
    assert response.status_code == 200
    assert_single_stylesheet(response.text)


def test_large_content_length_is_rejected_before_body_read():
    c = client(config=Settings(max_upload_bytes=100))
    cap = 100 + 64 * 1024
    response = c.post(
        "/analyze",
        content=b"",
        headers={"Content-Length": str(cap + 1), "Content-Type": "multipart/form-data"},
    )
    assert response.status_code == 413
    assert 'role="alert"' in response.text
    assert response.headers["x-frame-options"] == "DENY"


def test_streamed_body_without_content_length_gets_411():
    c = client(config=Settings(max_upload_bytes=100))
    cap = 100 + 64 * 1024

    def chunks():
        yield b"x" * cap
        yield b"x"

    response = c.post("/analyze", content=chunks(), headers={"Content-Type": "multipart/form-data"})
    assert response.status_code == 411
    assert 'role="alert"' in response.text
    assert "Content-Length" in response.text
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["content-security-policy"].startswith("default-src 'none'")


def test_missing_file_and_non_multipart_requests_get_safe_400():
    c = client()
    missing = c.post("/analyze", files={})
    non_multipart = c.post("/analyze", content="secret", headers={"Content-Type": "text/plain"})
    for response in (missing, non_multipart):
        assert response.status_code == 400
        assert 'role="alert"' in response.text
        assert "secret" not in response.text
        assert response.headers["x-frame-options"] == "DENY"
        assert response.headers["cache-control"] == "no-store"


@pytest.mark.parametrize(
    ("path", "method", "status"), [("/missing", "get", 404), ("/", "post", 405)]
)
def test_framework_http_errors_use_accessible_error_page(path, method, status):
    response = getattr(client(), method)(path)
    assert response.status_code == status
    assert 'role="alert"' in response.text
    assert "application/json" not in response.headers.get("content-type", "")
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["content-security-policy"].startswith("default-src 'none'")


def test_malformed_multipart_uses_accessible_error_page():
    response = client().post(
        "/analyze",
        content=b"--broken\r\nnot a valid multipart body",
        headers={"Content-Type": "multipart/form-data; boundary=broken"},
    )
    assert response.status_code == 400
    assert 'role="alert"' in response.text
    assert "application/json" not in response.headers.get("content-type", "")
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["cache-control"] == "no-store"


def test_unexpected_image_validation_exception_is_generic_500(monkeypatch):
    import app.main as main_module

    def fail(*_args, **_kwargs):
        raise RuntimeError("private validation detail")

    monkeypatch.setattr(main_module, "validate_image", fail)
    response = upload(client(), png())
    assert response.status_code == 500
    assert 'role="alert"' in response.text
    assert "Something went wrong" in response.text
    assert "private validation detail" not in response.text
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["content-security-policy"].startswith("default-src 'none'")


class InlineMarkupParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.inline_script = False
        self.inline_style = False
        self.event_attributes = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        self.inline_script |= tag == "script" and not values.get("src")
        self.inline_style |= tag == "style" or "style" in values
        self.event_attributes |= any(name.lower().startswith("on") for name in values)


def test_upload_result_and_error_pages_have_no_inline_code():
    c = client()
    pages = [c.get("/").text, upload(c, png()).text, upload(c, b"", "empty.png").text]
    for page in pages:
        parser = InlineMarkupParser()
        parser.feed(page)
        assert not parser.inline_script
        assert not parser.inline_style
        assert not parser.event_attributes
