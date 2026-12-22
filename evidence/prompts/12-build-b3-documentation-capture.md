# Prompt 12: Build B3 documentation capture

- Date sent: 22 Dec 2026
- Model / effort: 5.6 Luna / LIGHT

~~~text

FOR THIS TASK: I am using model 5.6 Luna at effort LIGHT (the lowest setting). This is a documentation-only task.

Edit EVIDENCE.md only. Change no other file. Do not edit, reword or delete any existing

entry. Add a new B3 entry, and record exactly what I give you below. Do not guess, round

or embellish. If something is not given here, write "not recorded". For the list of

changed files, use `git status --short` and `git diff --stat`, not memory.
\


B3 entry:
\


1. Goal: HTTP routes and the accessible upload page, end to end with a stub provider

   (GET /, POST /analyze, GET /healthz, upload page, error page, security headers).

   No live model call yet.
\


2. Model and effort: 6 Luna at MEDIUM for the main B3 build

   and follow-ups 1 and 2; 6 Luna at LIGHT for follow-up 3 and for this evidence

   task. Why: medium for a well-specified build task that includes security-relevant

   behaviour; the lowest setting for the small bug fix and the documentation edit.
\


3. Codex features used: local task in this repo,  follow-up messages in the same thread, running pytest and Ruff in the sandbox.

   Not used: Plan mode, parallel tasks, codex exec.
\


4. Artifacts: the files from git status/diff, grouped as app code, tests, stubs, config.
\


5. Checks run by me in my own terminal:

   - Before the CSS fix: pytest 61 passed, 1 warning; ruff check: All checks passed;

     ruff format --check: 24 files already formatted.

   - After follow-up 3: pytest 63 passed, 1 warning; ruff check: All checks passed;

     ruff format --check: 24 files already formatted.

   History of the test count in Codex's own reports: 47 (first pass), 53 (follow-up 1),

   61 (follow-up 2).
\


6. Manual check (done by me, in Chrome, against tests/stubs/stub_server.py; all output

   was FAKE stub data; the live model path does not exist yet):

   - The upload page loaded and showed a skip link, the h1 "Dashboard Reader", the

     explanation, the wording "The app does not keep the image after the request. The web

     framework may use a temporary file while processing the upload.", a labelled file

     input, the hint "Maximum file size: 5 MB. Maximum image size: 20,000,000 pixels.",

     and an "Analyze dashboard" button.

   - Valid image upload: passed; the fake stub dashboard page was returned. (Reported by

     me)

   - A text file renamed fake.png: the page showed "The image could not be read. Choose a

     valid PNG or JPEG image." with a "Return to upload page" link.

   - A 6,000,000-byte file big.png: the page showed "The uploaded file is too large."

   - A zero-byte empty.png: the page showed "Choose a non-empty PNG or JPEG image and

     try again."

   - curl.exe -i -X POST http://127.0.0.1:8000/analyze -H "Transfer-Encoding: chunked"
     -d "x": HTTP/1.1 411 Length Required, the message "The request must include a
     Content-Length header. Please try again." in a role="alert" paragraph, and the
     headers cache-control: no-store, content-security-policy: default-src 'none';
     script-src 'self'; style-src 'self'; img-src 'self'; form-action 'self'; base-uri
     'none'; frame-ancestors 'none', x-content-type-options: nosniff, referrer-policy:
     no-referrer, x-frame-options: DENY.
   - curl.exe -i http://127.0.0.1:8000/: HTTP/1.1 200 OK with the same four security

     headers and cache-control: no-store. The HTML had a label tied to the file input,

     aria-describedby pointing at the hint, a form with method post, action /analyze and

     enctype multipart/form-data, an empty element with role="status" and

     aria-live="polite", and a script tag with src="/static/upload.js" and no inline

     script.

   - Keyboard-only pass and NVDA pass on the upload page and one error page: passed, as

     reported by me. Browser: Chrome, Version 159.0.8154.108.. NVDA version: 2026.3.2. What I heard: Clear reading of screen content & error, as applicable.

   - Finding during this check: the stylesheet link was rendered as

     href=""/static/app.css" (doubled quote), so the CSS did not load; the pages looked

     unstyled and the skip link was always visible. The existing tests did not catch it.

     Fixed in follow-up 3. Re-check after the fix: pages look rightly styled.

   - Not checked: other browsers, mobile, high-contrast mode, zoom and text resizing,

     the page with JavaScript turned off, a valid chunked upload, and any real

     (non-stub) dashboard.
\


7. Review findings (from my own review of the diff, with an outside AI assistant used

   for planning and review guidance):

   - Codex disclosed that multipart parsing may spool uploads to a temporary file before

     the route runs, so the spec's "never write uploads to disk" rule could not be met by

     route code alone. Resolution: a size cap applied before parsing, plus honest page

     wording.

   - The first pre-parse limit buffered chunked bodies and replayed them through a

     private Starlette attribute, which I judged fragile. Replaced by requiring a

     Content-Length header (411) plus a 413 cap.

   - FastAPI's default 422 JSON response could bypass the error page and echo input.

     A validation handler now returns the calm error page.

   - An unexpected exception around image validation would have produced an unstyled 500

     without the security headers. Now caught.

   - The first B3 pass had thin tests and skipped accessibility checks for the upload

     and error pages. Follow-ups 1 and 2 added them.

   - The stylesheet bug from section 6, found by manual testing.
\


8. Decisions: the provider is injected as a dependency, so no test code lives in the

   app; both modes return 503 until the live provider is built; the page works without

   JavaScript; the app writes nothing itself.
\


9. Known issue: DeprecationWarning from Starlette 0.41.3 with AnyIO 4.16.0

   ("The anyio.abc.BlockingPortal alias is deprecated, use

   anyio.from_thread.BlockingPortal instead."). It was not suppressed. A FastAPI and

   Starlette upgrade is planned for the Review stage.
\


10. Prompt files: 10-build-b3-routes-upload.md, 11-build-b3-followup.md. 
 
11. Commits and PR: to be added. PR link: to be added. 
 
When finished, show me the git diff of EVIDENCE.md and list any line you were unsure 
about.

~~~
