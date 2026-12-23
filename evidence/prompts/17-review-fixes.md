# Prompt 17: Review fixes

- Date sent: 23 Dec 2026
- Model / effort: 6 Luna / MEDIUM

## Prompt: Review fixes
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Review-stage fixes for two findings. Do not commit. Make no live calls. Never read, print or
log OPENAI_API_KEY, response content or image data.

FINDING 2: scripts/record_fixture.py accepts any image path and writes the model response
into the fixtures directory, so a confidential dashboard could end up committed. Change it so
that by default it only accepts image files located under benchmark/images/. For any other
path it must refuse with a clear message and exit non-zero, and it must write nothing.
Allow another path only with an explicit flag --outside-repo-output DIR, where DIR must be
outside the repository, and print a warning that the image will be sent to OpenAI and that
the response must not be committed. Add tests (no live calls) for: a benchmark image is
accepted in dry-run mode, a path outside benchmark/images/ is refused, and the flag
requires a directory outside the repo. Add a line to the script's usage text and to
tests/stubs/README.md or the relevant doc.

FINDING 3: app/main.py only handles RequestValidationError explicitly. Add handlers so that
other framework errors (a Starlette HTTPException such as 404 or 405, and malformed multipart
parsing errors) return the existing accessible error page with the correct status code and
the fixed message, never FastAPI's default JSON or text response. Keep the security headers.
Add tests for 404, 405 and a malformed multipart body.

Run pytest, ruff check and ruff format --check and report the exact results. List every file
changed and what you did not do.
~~~
