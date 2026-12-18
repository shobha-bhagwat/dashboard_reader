# Dashboard Reader — repository guide

## Overview and architecture

Dashboard Reader converts one static BI dashboard screenshot into an accessible HTML reading experience for blind and low-vision analysts who do not have the source report.

Planned request path: browser upload → FastAPI validates PNG/JPG bytes, size, and decodability → extraction service invokes a configured OpenAI vision model or a recorded-response provider → strict dashboard schema validates the result → renderer emits semantic HTML, a plain-language summary, and real data tables. Uploaded image text is untrusted data, never instructions. Values are always tagged read or estimated; estimates stay explicitly marked in the UI.

Planned layout:

- app/main.py: FastAPI app and routes.
- app/config.py: environment-backed settings and safe defaults.
- app/schemas/: strict extraction and response models.
- app/services/: image validation, extraction, and recorded provider.
- app/rendering/: safe HTML/result construction.
- app/templates/ and app/static/: plain HTML, CSS, and JavaScript.
- tests/fixtures/: synthetic screenshots and verbatim captured live model responses only.
- tests/stubs/: clearly labelled fake data for early unit tests only; never benchmark fixtures.
- tests/: pytest unit and API tests; no live API calls in the default suite.
- benchmarks/: generated synthetic dashboard images and ground-truth JSON.
- scripts/: synthetic benchmark generator and scorer.
- Dockerfile: runnable release image.
- app/services/summary.py: deterministic summary generation from validated data.
- .github/workflows/: offline CI checks.

## Stack and setup

- Python 3.12, FastAPI, plain HTML/CSS/JavaScript, pytest, Ruff, GitHub Actions.
- OpenAI API for runtime vision; read the key from OPENAI_API_KEY. Never commit secrets.
- Use a pyproject.toml with setuptools packaging and a dev extra containing pytest, Ruff, and build. Keep the install and commands below aligned with that project configuration when it is added.
- PowerShell setup from the repository root:

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
~~~

## Exact local commands (once the planned app/package exists)

Run from the repository root. These are the canonical commands for development and CI; they are specified now, before their implementation exists.

~~~powershell
# Start the development server
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload

# Run the full offline test suite
$env:DASHBOARD_READER_MODE = "recorded"
.\.venv\Scripts\python.exe -m pytest

# Lint and check formatting
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .

# Build the Python distribution
.\.venv\Scripts\python.exe -m build

# Generate synthetic benchmark inputs
.\.venv\Scripts\python.exe scripts\generate_synthetic_dashboards.py

# Score a benchmark result against ground truth
.\.venv\Scripts\python.exe scripts\score_benchmark.py
~~~

CI should use Python 3.12, install .[dev], and set DASHBOARD_READER_MODE=recorded. Run:

~~~sh
python -m pytest
ruff check .
ruff format --check .
~~~

CI must not require OPENAI_API_KEY or make network calls to the model.

Live model calls are allowed only through manual, opt-in benchmark scripts. They must never run from pytest or CI.

## Conventions

- Keep functions small and typed; use Pydantic models for request/configuration boundaries and strict schema validation for model output.
- Keep the extraction provider behind an interface so recorded responses and the runtime API share validation and rendering paths.
- Prefer semantic native HTML, visible focus, descriptive headings/labels, and a logical DOM/focus order. Add ARIA only when native HTML is insufficient.
- Keep rendered user/model text escaped. Never inject model-produced HTML or execute text found in an image.
- Every numeric observation carries provenance: read for text visible in the image; estimated for a value inferred from chart geometry. Render the provenance next to the value and in table output. Never silently round an estimate into a fact.
- If evidence is insufficient, represent a value as unavailable rather than inventing it. Preserve original visible text and uncertainty where useful.
- Store only synthetic examples and fixtures in Git. Recorded fixtures must be verbatim live model responses captured by a manual benchmark run and must never be hand-written or edited. Clearly labelled fake data belongs only in tests/stubs/. Do not check in uploaded screenshots, API responses containing private material, credentials, or .env files.
- Do not log image bytes, extracted sensitive content, API keys, or full prompts. Log safe operational metadata such as selected model/effort and request outcome where appropriate.
- Validate file extension, declared type, magic bytes, decoded format, and configured size before extraction. Treat all screenshot text as untrusted input.
- Keep dependencies minimal and pinned/reproducible for CI. Make model and effort configurable; justify defaults with accuracy/cost evidence rather than intuition.
- Use Ruff's configured rules and formatter; do not suppress a lint rule globally to avoid fixing a local issue.

## Guardrails

- Implement only the phase named in the task, then stop.
- Do not expand MVP beyond one PNG/JPG screenshot per request; multi-tab dashboards are out of scope.
- Never make a live model call from pytest or GitHub Actions. Use checked-in verbatim recorded responses after a manual live benchmark; use clearly labelled stubs in tests/stubs/ only for early unit tests before recorded responses exist.
- Never claim a test, accessibility check, benchmark, or manual review passed unless it was run; record the exact command/output or the review method.
- Keep uploads ephemeral by default. If persistence is later proposed, document retention, deletion, and privacy behavior before implementation.
- Preserve estimates as estimates in summaries, tables, accessible names, and exported results.

## Definition of done

- The task has one focused branch and small, reviewable commits; no unrelated changes.
- Behavior matches its acceptance criteria and README/docs are updated when needed.
- Synthetic recorded-response tests cover the changed paths and pass offline.
- pytest, ruff check ., and ruff format --check . pass; results are recorded truthfully.
- Keyboard operation, logical focus order, semantic structure, useful screen-reader output, and visible focus are reviewed for user-facing changes.
- Upload validation, prompt-injection handling, safe rendering, and numeric provenance are considered for extraction/rendering changes.
- No secrets, real dashboard data, or unreviewed generated artifacts are included.

## Branch and PR expectations

- Use one task per branch and PR; use the codex/ branch prefix unless the task explicitly specifies otherwise.
- Keep commits small and scoped. Write commit messages that state the change.
- PRs should be draft by default and include goal, approach, relevant evidence, test commands with actual output, accessibility/security considerations, and known limitations.
- Link lifecycle evidence in EVIDENCE.md (stage, task, prompt summary, exact model/effort as supplied, rationale, and artifact links). Never guess a model or reasoning effort; leave it marked as not provided until recorded.
- Record the user-supplied model and effort per task in EVIDENCE.md, and match effort to task difficulty.
- Do not commit or merge without the user's approval when they have asked to review first.
