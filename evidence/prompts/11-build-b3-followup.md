# Prompt 11: Build B3  - Followup

- Date sent: 22 Dec 2026
- Model / effort: 6 Luna / MEDIUM

## Message 1 (first fix)

~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
B3 follow-up. Implement only the items below, then stop. Do not commit. Do not edit
EVIDENCE.md, AGENTS.md or PLANS.md.

1. Upload size limit before parsing. You reported that multipart parsing spools uploads
   to disk before the route runs, so the route's chunk loop does not bound anything.
   Add a limit that applies before the request body is parsed. Reject POST /analyze with
   the normal 413 error page when:
   (a) a Content-Length header is present and larger than the byte limit plus 64 KiB of
       multipart overhead, without reading the body, and
   (b) the body streams past that same cap with no Content-Length (chunked), stopping the
       read as soon as the cap is passed.
   Keep the existing in-route byte check as a second line of defence. Choose the
   simplest approach that works with the pinned FastAPI/Starlette. If you can keep
   uploads in memory only, do that. If not, say exactly what still touches disk and how
   it is bounded. Security headers must still be present on the 413 response.

2. Make the page wording true. The upload page and tests/stubs/README.md must not say or
   imply that images are never written to disk. Say instead that the app does not keep
   the image after the request, and, if the framework may use a temporary file while
   processing, say that plainly. Add a test that the page does not contain the word
   "never" next to "stored" or "disk".

3. Tests. Run pytest tests/test_api.py -v and compare it with this list. Add a test for
   every item that is missing, and show me the final list of test names:
   GET /; valid PNG upload; empty file; wrong extension; wrong magic bytes; oversized
   file; over the pixel limit; corrupt image; an upload named "<script>x.png" never
   appears in any response; ProviderUnavailable gives 503; invalid provider dict gives
   502 with no validation detail; unexpected provider exception gives a generic 500;
   security headers on /, a successful /analyze, an error response and a /static file;
   no inline script, inline style or on* attributes on the upload, result and error
   pages; /healthz; and new tests for item 1 (large Content-Length, and a streamed body
   with no Content-Length).

4. Extend the shared accessibility structure checks to the upload page and the error
   page: exactly one h1, unique ids, and every aria-labelledby or aria-describedby
   reference resolves.

5. In image_validation.py, type `kind` as a Literal of its allowed values. Tell me what
   kind is used when Pillow raises DecompressionBombError. It should be "pixels". Fix
   it if not, with a test.

6. Show me the full text of the Starlette/anyio BlockingPortal deprecation warning and
   say which package versions cause it. Do not suppress it. Just explain it.

Run pytest -v, ruff check . and ruff format --check . with .\.venv\Scripts\python.exe
and .\.venv\Scripts\ruff.exe, and paste the real output. List the files changed and any
deviations from this list.
~~~


## Message 2 (second fix)

~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
B3 follow-up 2. Implement only the items below, then stop. Do not commit. Do not edit
EVIDENCE.md, AGENTS.md or PLANS.md.

1. In app/main.py the security_headers middleware buffers chunked bodies and replays
   them by assigning to the private request._receive. I believe this is fragile with
   Starlette's BaseHTTPMiddleware, which may hand the app an empty body once the stream
   was consumed. Replace the whole no-Content-Length branch: a POST to /analyze without
   a Content-Length header gets a 411 error page (new error kind "length_required" with
   a fixed message). Keep the existing Content-Length-too-large 413 branch. Remove the
   buffering and replay code and any use of private Starlette attributes. Tests:
   no Content-Length gives 411 with the error page and security headers;
   Content-Length above the cap gives 413 without reading the body (keep the existing
   test); a normal valid upload still succeeds through the middleware. Rewrite
   test_streamed_body_without_content_length_is_bounded to match, and fix any README or
   page text that describes chunked handling.

2. FastAPI's default 422 response is JSON and can echo request input. Add a
   RequestValidationError handler so a missing "file" field or a non-multipart request
   returns the normal error page with status 400, a fixed message, no details, and the
   security headers. Add tests for both cases.

3. In analyze(), the file-reading loop is unguarded and validate_image is only guarded
   for ImageValidationError. Any other exception there would give an unstyled 500
   without the security headers. Add a catch-all that returns error("internal", 500)
   without weakening the ImageValidationError handling. Add a test that makes
   validate_image raise an unexpected exception (monkeypatch) and checks for the
   generic 500 error page, the security headers, and that the exception text does not
   appear in the response.

4. Convert the multi-case validation test (empty file, wrong extension, wrong magic
   bytes, oversized, pixel limit, corrupt image, "<script>x.png" filename) to
   pytest.mark.parametrize with readable ids, so each case shows as its own line in
   pytest -v.

Run pytest -v, ruff check . and ruff format --check . with .\.venv\Scripts\python.exe
and .\.venv\Scripts\ruff.exe, and paste the real output. List the files changed and any
deviations from this list.
~~~

## Message 3 (third fix)

~~~text
FOR THIS TASK: I am using model 6 Luna at effort LIGHT.
B3 follow-up 3, a small bug fix. Implement only the items below, then stop. Do not
commit. Do not edit EVIDENCE.md, AGENTS.md or PLANS.md.

Bug: the running app serves the stylesheet link on the upload page and the error page as
  <link rel="stylesheet" href=""/static/app.css">
with a doubled quote, so the browser gets an empty href and the CSS never loads. I saw
it in curl.exe -i output for / and for the 411 error page.

1. Find the cause (check upload_page.py, error_page.py, dashboard_page.py and anything
   shared) and fix it so the output is exactly
   <link rel="stylesheet" href="/static/app.css">
   Keep html.escape on the value.
2. Add tests that parse the HTML of the upload page, the error page and a successful
   /analyze result, and assert there is exactly one stylesheet link whose href attribute
   equals "/static/app.css". Add a test that GET /static/app.css returns 200 with a
   text/css content type.
3. Explain in two sentences why the existing tests did not catch this.

Run pytest -v, ruff check . and ruff format --check . with .\.venv\Scripts\python.exe
and .\.venv\Scripts\ruff.exe, and paste the real output. List files changed and any
deviations.
~~~
