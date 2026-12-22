# Prompt 10: Build B3 routes upload

- Date sent: 22 Dec 2026
- Model / effort: 6 Luna / MEDIUM

~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Build task B3: HTTP routes and the accessible upload page. Implement only this task,
then stop. Read AGENTS.md and PLANS.md first and follow them. Do not edit either.
\

Context: B1 (schema, image validation) and B2 (summary, renderer) are merged. I have
already installed httpx into .venv. You have no network, so do not try to pip install.
No live model call happens in this task.
\

Goal: a user uploads a screenshot in the browser and receives the accessible dashboard
page, end to end, using a stub provider in tests and a demo script.
\

1. Provider interface (app/providers/):
   - base.py: a Protocol ExtractionProvider with extract(image) -> dict[str, Any]
     (raw, unvalidated JSON-like data), plus exceptions ProviderError and
     ProviderUnavailable.
   - A factory get_provider(settings) used through a FastAPI dependency so tests can
     override it. In this task both modes ("recorded" and "live") return a provider that
     raises ProviderUnavailable("No extraction provider is configured yet."). Do not
     invent recorded fixtures. Real provider arrives in a later task.
   - app code must never import from tests/.
\

2. Routes (app/main.py with create_app() and a module-level app):
   - GET / returns the upload page.
   - POST /analyze takes a multipart field named "file". Read the body in chunks and
     stop once it exceeds the configured byte limit (do not trust Content-Length alone,
     and do not read an unbounded body into memory). Call validate_image, then the
     provider, then DashboardDocument.model_validate on the provider's dict, then return
     render_dashboard(document, css_href="/static/app.css") as HTML. Blocking work must
     not run on the event loop.
   - GET /healthz returns {"status": "ok"}.
   - Mount /static for app/static. Resolve its path from Path(__file__) and add
     package-data for app/static in pyproject.toml so it also works when installed.
   - Map failures to status codes: empty/corrupt image 400, unsupported type 415,
     too many bytes or pixels 413, ProviderUnavailable 503, invalid provider output 502,
     any other exception 500. Inspect ImageValidationError first. If it cannot tell
     these cases apart, add a minimal `kind` attribute without changing existing
     messages, and test it.
\

3. Upload page (app/rendering/upload_page.py, same style as dashboard_page.py,
   html.escape only):
   - lang attribute, title, skip link, a single h1 "Dashboard Reader", main landmark.
   - Short plain-language explanation, including that every number is labelled "read"
     or "estimated", and a warning not to upload confidential or personal data.
   - A form: method post, action /analyze, enctype multipart/form-data, a visible label
     tied to the file input, accept list derived from the formats image_validation
     allows, and a hint linked with aria-describedby that states the size and pixel
     limits from settings.
   - An empty element with role="status" and aria-live="polite".
   - Optional app/static/upload.js (no inline script) that on submit puts "Analyzing
     your dashboard. This can take up to a minute." in the status element and disables
     the button. The page must work fully with JavaScript off.
\

4. Error page (app/rendering/error_page.py): same layout, one h1, the message in a
   role="alert" element, and a link back to the upload page. Messages come from a fixed
   dictionary. Never echo the filename, exception text, validation details or a
   traceback.
\

5. Security (middleware on every response):
   - Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self';
     img-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'
   - X-Content-Type-Options: nosniff; Referrer-Policy: no-referrer;
     X-Frame-Options: DENY
   - Cache-Control: no-store on / and /analyze responses.
   - No inline scripts, inline styles or on* attributes anywhere.
   - Never write uploads to disk. Never log image bytes, filenames or provider output.
     Log only the status code and error kind.
\

6. Dependencies: add httpx to the dev extras in pyproject.toml, pinned to the version
   installed in .venv (read it with .\.venv\Scripts\python.exe -m pip show httpx).
\

7. Demo harness: tests/stubs/stub_server.py runs the app with the provider overridden
   by the hand-written stub document, prints a loud console warning that all output is
   FAKE, and is documented in tests/stubs/README.md with the exact command to run from
   the repo root on Windows PowerShell (.\.venv\Scripts\python.exe ...). The command
   must work from the repo root.
\

8. Tests (generate all images in code with Pillow, using the stub provider via
   dependency override):
   - GET /: 200, one h1, label tied to input, form attributes, status region.
   - POST valid PNG: 200, HTML, contains the stub's title and the word "estimated".
   - Empty file, wrong extension, wrong magic bytes, oversized, over the pixel limit,
     corrupt image: expected status and an error page with role="alert".
   - An upload whose filename is "<script>x.png" never appears in any response.
   - ProviderUnavailable gives 503; invalid provider dict gives 502 with no validation
     detail in the body; an unexpected provider exception gives a generic 500.
   - Security headers on /, a successful /analyze, an error response and a /static file.
   - No inline script, inline style or on* attributes in the upload, result and error
     pages.
   - Extend the accessibility structure tests to the upload and error pages (one h1,
     unique ids, aria references resolve).
   - /healthz.
\

Do not add runtime dependencies. Do not call any live model. Do not commit images of
real dashboards. Do not edit EVIDENCE.md, AGENTS.md or PLANS.md.
\

Run pytest -v, ruff check . and ruff format --check . using .\.venv\Scripts\python.exe
and .\.venv\Scripts\ruff.exe. Do not commit. When finished, list every file changed,
paste the real command output, and list any place you deviated from this spec and any
decision you made on your own.
~~~
