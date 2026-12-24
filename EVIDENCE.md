# Lifecycle evidence

This log records work by stage and task. Model names and reasoning effort are recorded exactly when supplied by the user; never infer missing values. Add links to commits, PRs, actual command output, and review artifacts as they exist. Do not claim checks ran unless their output is recorded.

Prompt artifacts: [evidence/prompts/README.md](evidence/prompts/README.md). Prompts will be pasted verbatim by the user; none are authored here.

## 1. Understand

### Task: Define the user, problem, research gap, and accessibility context

- **Goal:** Research Olli, Azimuth, AutoVizuA11y, Power BI alt text/accessibility, and relevant WCAG guidance; document target user, gap, and non-goals.
- **Prompt summary:** User requested Understand-stage research for Dashboard Reader and required citations only for URLs actually opened; mark claims unverified if browsing is unavailable.
- **Model:** GPT-6 Luna
- **Reasoning effort:** EXTRA HIGH
- **Why:** User stated that Understand and Plan decisions are the most expensive to get wrong.
- **Codex features used:** not recorded
- **Artifacts:** [docs/UNDERSTAND.md](docs/UNDERSTAND.md); [AGENTS.md](AGENTS.md); [PLANS.md](PLANS.md)
- **Sources opened:** See the source list in [docs/UNDERSTAND.md](docs/UNDERSTAND.md).
- **PR:** [#1](https://github.com/shobha-bhagwat/dashboard_reader/pull/1)
- **Commits / PRs / check output:** Pending approval; no commit or test run for this documentation task.

## 2. Plan

### Task: Define architecture, schema, lifecycle criteria, and repository guidance

- **Goal:** Write AGENTS.md with overview/architecture and working conventions; write PLANS.md with architecture, provenance-aware JSON contract, all eight lifecycle stages, acceptance criteria, and risks.
- **Prompt summary:** User requested Plan-stage artifacts for the six-day solo Dashboard Reader MVP, including Python/FastAPI, plain HTML/CSS/JS, pytest, Ruff, GitHub Actions, runtime OpenAI vision, offline recorded mode, synthetic-only fixtures, security, cost, and one-image scope constraints.
- **Model:** GPT-6 Luna
- **Reasoning effort:** EXTRA HIGH
- **Why:** User stated that Understand and Plan decisions are the most expensive to get wrong.
- **Codex features used:** not recorded
- **Reflection:** Revision tasks used EXTRA HIGH effort; for small edits a lower setting would have sufficed. From here, effort is matched to task difficulty.
- **Artifacts:** [AGENTS.md](AGENTS.md); [PLANS.md](PLANS.md); [docs/UNDERSTAND.md](docs/UNDERSTAND.md)
- **PR:** [#1](https://github.com/shobha-bhagwat/dashboard_reader/pull/1)
- **Commits / PRs / check output:** Pending approval; no commit or test run for this documentation task.

### Task: Revise plan with schema, benchmark, summary, accessibility, and release decisions

- **Goal:** Refine PLANS.md to make numeric evidence/confidence rules explicit, add bounded schema repair and Structured Outputs evaluation, define synthetic benchmark layout/thresholds, require deterministic number-bearing summaries, add structural accessibility tests, and set Docker as the baseline release.
- **Prompt summary:** User requested six targeted planning changes: optional bounding boxes and numeric-only confidence; schema-invalid retry/repair and Structured Outputs evaluation; synthetic benchmark generator/ground truth/scorer with manual live runs and recorded-only CI; Docker baseline with optional rate-limited BYOK hosting; deterministic summaries with no model numbers in prose; a risk entry for unverifiable read labels with OCR cross-check as stretch.
- **Model:** GPT-6 Luna
- **Reasoning effort:** EXTRA HIGH
- **Why:** User specified this model and effort for Plan decisions, which they said are the most expensive to get wrong.
- **Codex features used:** Codex-assisted document revision; Plan mode, /review, parallel tasks/branches, and codex exec were not used for this documentation-only task.
- **Artifacts:** [PLANS.md](PLANS.md); [EVIDENCE.md](EVIDENCE.md)
- **Commits / PRs / check output:** No commit; no tests or benchmark runs were requested or performed for this planning-only revision.

### Task: Final plan revision for recorded evidence, schedule, Codex workflow, and upload accessibility

- **Goal:** Revise the benchmark evidence model and targets; map Codex feature use to all eight stages; add the 19–24 December schedule, ordered cuts, upload-page acceptance criteria, and live benchmark cap.
- **Prompt summary:** User specified that CI fixtures must be verbatim live model responses and replay is pipeline/scorer validation only; changed benchmark gates to targets with honest reporting; requested the Codex usage map, day-by-day schedule with buffer, ordered cut list, accessible upload acceptance criteria, and a 20–30 dashboard/two-setting live-run cap.
- **Model:** GPT-6 Luna
- **Reasoning effort:** EXTRA HIGH
- **Why:** User specified this model and effort for Plan decisions, which they said are the most expensive to get wrong.
- **Codex features used:** Codex-assisted document revision; Plan mode, /review, parallel tasks/branches, and codex exec were not used for this documentation-only task.
- **Artifacts:** [PLANS.md](PLANS.md); [EVIDENCE.md](EVIDENCE.md)
- **Commits / PRs / check output:** No commit; no code, tests, live benchmark, or CI run was performed for this planning-only revision.

### Task: Final documentation alignment and prompt-evidence setup

- **Goal:** Align the plan and repository guidance with early test stubs, verbatim live fixtures, prompt evidence, and stage-template evidence requirements.
- **Prompt summary:** User requested documentation-only edits A–E, including the 19–20 December schedule/build clarification, Codex feature lines, evidence/prompts/README.md, exact reflection text, AGENTS.md guardrails/layout/commands, and this model/effort record.
- **Model:** Luna 5.6
- **Reasoning effort:** LIGHT
- **Why:** User stated these are small, well-specified documentation edits.
- **Codex features used:** not recorded
- **Artifacts:** [PLANS.md](PLANS.md); [AGENTS.md](AGENTS.md); [EVIDENCE.md](EVIDENCE.md); [evidence/prompts/README.md](evidence/prompts/README.md)
- **Commits / PRs / check output:** No commit; no code or tests were run for this documentation-only revision.

### Task: Align planned Python version with local environment

- **Goal:** Update AGENTS.md and PLANS.md from Python 3.12 to Python 3.13, use the available python executable for virtualenv setup, and record the planned Python 3.13 Docker base image.
- **Prompt summary:** User requested a small, mechanical documentation edit and specified the exact model and effort to record.
- **Model:** Luna 5.6
- **Reasoning effort:** LIGHT
- **Why:** User stated this is a small, mechanical documentation edit.
- **Codex features used:** not recorded
- **Reason:** Local environment is Python 3.13.5 and has no py launcher.
- **Artifacts:** [AGENTS.md](AGENTS.md); [PLANS.md](PLANS.md); [EVIDENCE.md](EVIDENCE.md)
- **Commits / PRs / check output:** No commit; no code or tests were run for this documentation-only revision.

## 3. Build

### Task: Phase B1 project scaffold, strict schema, and image validation

- **Goal:** Create the Python project scaffold, environment-backed safe settings, strict provenance-aware dashboard schema, and PNG/JPG validation with synthetic unit tests.
- **Prompt summary:** User requested only Phase B1: project scaffold, strict dashboard schema, image validation, and synthetic validation tests. See [the original B1 prompt](evidence/prompts/05-build-b1.md).
- **Model:** GPT-6 Luna
- **Reasoning effort:** MEDIUM
- **Why:** User stated this is well-specified scaffolding and validation code with clear acceptance criteria.
- **Correction note:** The picker label is “6 Luna”; earlier entries said “GPT-6 Luna.” The original values above are retained as supplied for this B1 entry.
- **Codex features used:** Codex-assisted code editing; no parallel tasks/branches, Plan mode, /review, or codex exec used.
- **Artifacts:** [pyproject.toml](pyproject.toml); [app/config.py](app/config.py); [app/schemas/dashboard.py](app/schemas/dashboard.py); [app/services/image_validation.py](app/services/image_validation.py); [tests/test_schema.py](tests/test_schema.py); [tests/test_image_validation.py](tests/test_image_validation.py)
- **Commits / PRs / check output:** The Codex sandbox has no network. The user reports that package installation and build ran on their machine; pytest and Ruff were run by Codex in the user-created `.venv`. The attached output below is pasted verbatim. No other checks are claimed. PR: https://github.com/shobha-bhagwat/dashboard_reader/pull/3.

### B1 follow-up: schema and lint fixes

- **Goal:** Add bounded dashboard warnings, support additional estimate prefixes, reject duplicate KPI/chart IDs, and fix lint/format issues with regression tests.
- **Prompt summary:** User requested the schema/test updates and lint fixes. See [the B1 schema and lint follow-up prompt](evidence/prompts/06-b1-schema-lint-follow-up.md).
- **Model:** 6 Luna
- **Reasoning effort:** Medium
- **Why:** User stated these are small, well-specified schema and lint fixes.
- **Codex features used:** Codex-assisted code editing; no parallel tasks/branches, Plan mode, /review, or codex exec used.
- **Artifacts:** [app/schemas/dashboard.py](app/schemas/dashboard.py); [tests/test_schema.py](tests/test_schema.py)
- **PR:** https://github.com/shobha-bhagwat/dashboard_reader/pull/3.
- **Check output:** See the attached output pasted verbatim under the original B1 entry above.

### Task: Record B1 pull request link

- **Goal:** Add the approved pull request link to both B1 evidence entries.
- **Prompt summary:** User requested a small mechanical documentation edit and supplied the pull request URL; no code or new checks were requested.
- **Model:** 5.6 Luna
- **Reasoning effort:** Light
- **Why:** User stated this is a small mechanical documentation edit.
- **Codex features used:** Codex-assisted documentation editing.
- **Artifacts:** [EVIDENCE.md](EVIDENCE.md)
- **Commits / PRs / check output:** No checks run; no claims beyond the existing recorded output.

### B2: Deterministic summary builder and accessible renderer

- **Goal:** Harden element IDs and implement validated-data summaries, escaped accessible HTML,
  readable CSS, synthetic test stubs, structure/security tests, and a disk-rendering script.
- **Prompt summary:** User requested only Phase B2, with no routes, upload page, providers, or network
  code; see [the B2 prompt](evidence/prompts/08-build-b2-summary-renderer.md).
- **Model:** 6 Luna
- **Reasoning effort:** Medium
- **Why:** User stated that the requirements are detailed and the work is well specified.
- **Codex features used:** Codex-assisted code editing.
- **Artifacts:** [app/schemas/dashboard.py](app/schemas/dashboard.py);
  [app/services/summary.py](app/services/summary.py);
  [app/rendering/dashboard_page.py](app/rendering/dashboard_page.py);
  [app/static/app.css](app/static/app.css); [tests/stubs/](tests/stubs/);
  [tests/test_summary.py](tests/test_summary.py); [tests/test_rendering.py](tests/test_rendering.py);
  [tests/test_accessibility_structure.py](tests/test_accessibility_structure.py);
  [scripts/render_stub.py](scripts/render_stub.py)
- **Decisions:** Filters have no schema identifiers, so summary links to filters use a fixed
  "filters" anchor. KPI and chart links use prefixed IDs derived from validated identifiers.
  Proposed by Codex, accepted by the user.
- **Check output (attached, verbatim):**

  ~~~text
  C:\Users\shobh\> $env:DASHBOARD_READER_MODE = "recorded"
  C:\Users\shobh\> .\.venv\Scripts\python.exe -m pytest -v
  ================================================= test session starts =================================================
  platform win32 -- Python 3.13.5, pytest-8.3.4, pluggy-1.7.0 -- C:\Users\shobh\Documents\dashboard_reader\.venv\Scripts\python.exe
  cachedir: .pytest_cache
  rootdir: C:\Users\shobh\Documents\dashboard_reader
  configfile: pyproject.toml
  plugins: anyio-4.16.0
  collected 42 items

  tests/test_accessibility_structure.py::test_accessible_document_structure PASSED                                 [  2%]
  tests/test_accessibility_structure.py::test_empty_dashboard_has_no_empty_lists_or_tables PASSED                  [  4%]
  tests/test_accessibility_structure.py::test_shared_kpi_and_chart_identifier_keeps_ids_unique PASSED              [  7%]
  tests/test_image_validation.py::test_valid_png_is_accepted PASSED                                                [  9%]
  tests/test_image_validation.py::test_valid_jpeg_is_accepted PASSED                                               [ 11%]
  tests/test_image_validation.py::test_oversized_upload_is_rejected PASSED                                         [ 14%]
  tests/test_image_validation.py::test_corrupt_image_is_rejected PASSED                                            [ 16%]
  tests/test_image_validation.py::test_wrong_mime_type_is_rejected PASSED                                          [ 19%]
  tests/test_image_validation.py::test_mismatched_extension_is_rejected PASSED                                     [ 21%]
  tests/test_image_validation.py::test_pixel_limit_is_checked_from_header PASSED                                   [ 23%]
  tests/test_rendering.py::test_estimates_appear_with_visible_provenance_in_summary_and_table PASSED               [ 26%]
  tests/test_rendering.py::test_untrusted_text_is_escaped_and_inert PASSED                                         [ 28%]
  tests/test_rendering.py::test_missing_values_are_not_invented PASSED                                             [ 30%]
  tests/test_rendering.py::test_warnings_summary_is_generic_and_renderer_marks_notes_unverified PASSED             [ 33%]
  tests/test_schema.py::test_valid_read_number_and_dashboard_are_accepted PASSED                                   [ 35%]
  tests/test_schema.py::test_untagged_number_is_rejected PASSED                                                    [ 38%]
  tests/test_schema.py::test_extra_keys_are_rejected PASSED                                                        [ 40%]
  tests/test_schema.py::test_estimated_value_without_method_is_rejected PASSED                                     [ 42%]
  tests/test_schema.py::test_read_value_without_visible_text_is_rejected PASSED                                    [ 45%]
  tests/test_schema.py::test_out_of_range_bbox_is_rejected PASSED                                                  [ 47%]
  tests/test_schema.py::test_estimated_value_requires_approximate_display PASSED                                   [ 50%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[about] PASSED                        [ 52%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[approximately] PASSED                [ 54%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[~] PASSED                            [ 57%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[≈] PASSED                            [ 59%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[roughly] PASSED                      [ 61%]
  tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[around] PASSED                       [ 64%]
  tests/test_schema.py::test_warnings_are_bounded PASSED                                                           [ 66%]
  tests/test_schema.py::test_warnings_accept_bounded_text PASSED                                                   [ 69%]
  tests/test_schema.py::test_duplicate_kpi_ids_are_rejected PASSED                                                 [ 71%]
  tests/test_schema.py::test_duplicate_chart_ids_are_rejected PASSED                                               [ 73%]
  tests/test_schema.py::test_unsafe_identifiers_are_rejected[A] PASSED                                             [ 76%]
  tests/test_schema.py::test_unsafe_identifiers_are_rejected[has space] PASSED                                     [ 78%]
  tests/test_schema.py::test_unsafe_identifiers_are_rejected[x/y] PASSED                                          [ 80%]
  tests/test_schema.py::test_unsafe_identifiers_are_rejected[] PASSED                                             [ 83%]
  tests/test_schema.py::test_unsafe_identifiers_are_rejected[_start] PASSED                                       [ 85%]
  tests/test_schema.py::test_identifier_accepts_safe_characters_and_maximum_length PASSED                          [ 88%]
  tests/test_schema.py::test_identifier_rejects_more_than_one_hundred_characters PASSED                            [ 90%]
  tests/test_summary.py::test_summary_covers_dashboard_and_preserves_estimate_provenance PASSED                    [ 92%]
  tests/test_summary.py::test_missing_chart_value_skips_extreme_sentence PASSED                                    [ 95%]
  tests/test_summary.py::test_read_kpi_with_missing_numeric_value_keeps_display PASSED                             [ 97%]
  tests/test_summary.py::test_extremes_use_explicit_wording_and_estimate_notice PASSED                             [100%]

  ================================================= 42 passed in 0.60s ==================================================
  C:\Users\shobh\> .\.venv\Scripts\ruff.exe check .
  All checks passed!
  C:\Users\shobh\> .\.venv\Scripts\ruff.exe format --check .
  16 files already formatted
  C:\Users\shobh\>
  ~~~

- **Manual review note:** Keyboard & NVDA tests run successfully
- **Commits / PRs:** [#4](https://github.com/shobha-bhagwat/dashboard_reader/pull/4)

### B2 follow-up 2

- **Goal:** Correct renderer heading associations, ID namespaces and links, missing read-value
  display, conditional sections, chart typing, and structural tests.
- **Prompt summary:** User requested seven precise renderer fixes and tests for labelled heading
  targets, heading order, empty lists/tables, and shared KPI/chart identifiers.
- **Model:** 6 Luna
- **Reasoning effort:** Medium
- **Why:** User stated these are precisely specified fixes with tests.
- **Codex features used:** Codex-assisted code editing.
- **Artifacts:** [app/rendering/dashboard_page.py](app/rendering/dashboard_page.py);
  [tests/test_accessibility_structure.py](tests/test_accessibility_structure.py);
  [tests/test_rendering.py](tests/test_rendering.py)
- **Check output:** From `C:\Users\shobh\Documents\dashboard_reader`:

  ~~~text
  PS> $env:DASHBOARD_READER_MODE = "recorded"; .\.venv\Scripts\python.exe -m pytest
  ============================= test session starts =============================
  platform win32 -- Python 3.13.5, pytest-8.3.4, pluggy-1.7.0
  rootdir: C:\Users\shobh\Documents\dashboard_reader
  configfile: pyproject.toml
  plugins: anyio-4.16.0
  collected 39 items

  tests\test_accessibility_structure.py ...                                [  7%]
  tests\test_image_validation.py .......                                   [ 25%]
  tests\test_rendering.py ...                                              [ 33%]
  tests\test_schema.py ........................                            [ 94%]
  tests\test_summary.py ..                                                 [100%]

  ============================== 39 passed in 0.55s ==============================
  PS> .\.venv\Scripts\ruff.exe check .
  All checks passed!
  PS> .\.venv\Scripts\ruff.exe format --check .
  16 files already formatted
  ~~~
- **Commits / PRs:** [#4](https://github.com/shobha-bhagwat/dashboard_reader/pull/4)

### B2 evidence update

- **Goal:** Record the supplied B2 prompt link, verbatim check output, and manual review note.
- **Prompt summary:** User requested a small mechanical documentation edit only.
- **Model:** 5.6 Luna
- **Reasoning effort:** LIGHT
- **Why:** User stated this is a small mechanical documentation edit.
- **Codex features used:** Codex-assisted documentation editing.
- **Artifacts:** [EVIDENCE.md](EVIDENCE.md); [B2 prompt](evidence/prompts/08-build-b2-summary-renderer.md)
- **Commits / PRs / check output:** No additional checks run; the attached output is recorded
  under the existing B2 entry. [#4](https://github.com/shobha-bhagwat/dashboard_reader/pull/4)

### B2 follow-up

- **Goal:** Refine deterministic summary wording and provenance handling, warning presentation,
  and remove a duplicated renderer branch.
- **Prompt summary:** User requested small, precisely specified summary and renderer changes with
  regression tests for missing read values, extrema wording, estimated extrema, generic warnings,
  unverified warning notes, and explicit TextObservation handling.
- **Model:** 5.6 Luna
- **Reasoning effort:** LIGHT
- **Why:** User stated these are small, precisely specified code changes with tests.
- **Codex features used:** Codex-assisted code editing.
- **Artifacts:** [app/services/summary.py](app/services/summary.py);
  [app/rendering/dashboard_page.py](app/rendering/dashboard_page.py);
  [tests/test_summary.py](tests/test_summary.py); [tests/test_rendering.py](tests/test_rendering.py)
- **Check output:** From `C:\Users\shobh\Documents\dashboard_reader`:

  ~~~text
  PS> $env:DASHBOARD_READER_MODE = "recorded"; .\.venv\Scripts\python.exe -m pytest
  ============================= test session starts =============================
  platform win32 -- Python 3.13.5, pytest-8.3.4, pluggy-1.7.0
  rootdir: C:\Users\shobh\Documents\dashboard_reader
  configfile: pyproject.toml
  plugins: anyio-4.16.0
  collected 42 items

  tests\test_accessibility_structure.py ...                                [  7%]
  tests\test_image_validation.py .......                                   [ 23%]
  tests\test_rendering.py ....                                             [ 33%]
  tests\test_schema.py ........................                            [ 90%]
  tests\test_summary.py ....                                               [100%]

  ============================== 42 passed in 0.56s ==============================
  PS> .\.venv\Scripts\ruff.exe check .
  All checks passed!
  PS> .\.venv\Scripts\ruff.exe format --check .
  16 files already formatted
  ~~~
- **Commits / PRs:** [#4](https://github.com/shobha-bhagwat/dashboard_reader/pull/4)

#### Attached check output (verbatim)

~~~text
PS C:\Users\shobh\> $env:DASHBOARD_READER_MODE = "recorded"
PS C:\Users\shobh\> .\.venv\Scripts\python.exe -m pytest -v
================================================= test session starts =================================================
platform win32 -- Python 3.13.5, pytest-8.3.4, pluggy-1.7.0 -- C:\Users\shobh\\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\shobh\
configfile: pyproject.toml
plugins: anyio-4.16.0
collected 24 items

tests/test_image_validation.py::test_valid_png_is_accepted PASSED                                                [  4%]
tests/test_image_validation.py::test_valid_jpeg_is_accepted PASSED                                               [  8%]
tests/test_image_validation.py::test_oversized_upload_is_rejected PASSED                                         [ 12%]
tests/test_image_validation.py::test_corrupt_image_is_rejected PASSED                                            [ 16%]
tests/test_image_validation.py::test_wrong_mime_type_is_rejected PASSED                                          [ 20%]
tests/test_image_validation.py::test_mismatched_extension_is_rejected PASSED                                     [ 25%]
tests/test_image_validation.py::test_pixel_limit_is_checked_from_header PASSED                                   [ 29%]
tests/test_schema.py::test_valid_read_number_and_dashboard_are_accepted PASSED                                   [ 33%]
tests/test_schema.py::test_untagged_number_is_rejected PASSED                                                    [ 37%]
tests/test_schema.py::test_extra_keys_are_rejected PASSED                                                        [ 41%]
tests/test_schema.py::test_estimated_value_without_method_is_rejected PASSED                                     [ 45%]
tests/test_schema.py::test_read_value_without_visible_text_is_rejected PASSED                                    [ 50%]
tests/test_schema.py::test_out_of_range_bbox_is_rejected PASSED                                                  [ 54%]
tests/test_schema.py::test_estimated_value_requires_approximate_display PASSED                                   [ 58%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[about] PASSED                        [ 62%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[approximately] PASSED                [ 66%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[~] PASSED                            [ 70%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[\u2248] PASSED                       [ 75%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[roughly] PASSED                      [ 79%]
tests/test_schema.py::test_estimated_display_accepts_approximation_prefixes[around] PASSED                       [ 83%]
tests/test_schema.py::test_warnings_are_bounded PASSED                                                           [ 87%]
tests/test_schema.py::test_warnings_accept_bounded_text PASSED                                                   [ 91%]
tests/test_schema.py::test_duplicate_kpi_ids_are_rejected PASSED                                                 [ 95%]
tests/test_schema.py::test_duplicate_chart_ids_are_rejected PASSED                                               [100%]

================================================= 24 passed in 0.37s ==================================================
PS C:\Users\shobh\> .\.venv\Scripts\ruff.exe check .
All checks passed!
PS C:\Users\shobh\> .\.venv\Scripts\ruff.exe format --check .
8 files already formatted
PS C:\Users\shobh\> .\.venv\Scripts\python.exe -m build
* Creating isolated environment: venv+pip...
* Installing packages in isolated environment:
  - setuptools==75.6.0
* Getting build dependencies for sdist...
running egg_info
writing dashboard_reader.egg-info\PKG-INFO
writing dependency_links to dashboard_reader.egg-info\dependency_links.txt
writing requirements to dashboard_reader.egg-info\requires.txt
writing top-level names to dashboard_reader.egg-info\top_level.txt
reading manifest file 'dashboard_reader.egg-info\SOURCES.txt'
writing manifest file 'dashboard_reader.egg-info\SOURCES.txt'
* Building sdist...
running sdist
running egg_info
writing dashboard_reader.egg-info\PKG-INFO
writing dependency_links to dashboard_reader.egg-info\dependency_links.txt
writing requirements to dashboard_reader.egg-info\requires.txt
writing top-level names to dashboard_reader.egg-info\top_level.txt
reading manifest file 'dashboard_reader.egg-info\SOURCES.txt'
writing manifest file 'dashboard_reader.egg-info\SOURCES.txt'
running check
creating dashboard_reader-0.1.0
creating dashboard_reader-0.1.0\app
creating dashboard_reader-0.1.0\app\schemas
creating dashboard_reader-0.1.0\app\services
creating dashboard_reader-0.1.0\dashboard_reader.egg-info
creating dashboard_reader-0.1.0\tests
copying files to dashboard_reader-0.1.0...
copying README.md -> dashboard_reader-0.1.0
copying pyproject.toml -> dashboard_reader-0.1.0
copying app\__init__.py -> dashboard_reader-0.1.0\app
copying app\config.py -> dashboard_reader-0.1.0\app
copying app\schemas\__init__.py -> dashboard_reader-0.1.0\app\schemas
copying app\schemas\dashboard.py -> dashboard_reader-0.1.0\app\schemas
copying app\services\__init__.py -> dashboard_reader-0.1.0\app\services
copying app\services\image_validation.py -> dashboard_reader-0.1.0\app\services
copying dashboard_reader.egg-info\PKG-INFO -> dashboard_reader-0.1.0\dashboard_reader.egg-info
copying dashboard_reader.egg-info\SOURCES.txt -> dashboard_reader-0.1.0\dashboard_reader.egg-info
copying dashboard_reader.egg-info\dependency_links.txt -> dashboard_reader-0.1.0\dashboard_reader.egg-info
copying dashboard_reader.egg-info\requires.txt -> dashboard_reader-0.1.0\dashboard_reader.egg-info
copying dashboard_reader.egg-info\top_level.txt -> dashboard_reader-0.1.0\dashboard_reader.egg-info
copying tests\test_image_validation.py -> dashboard_reader-0.1.0\tests
copying tests\test_schema.py -> dashboard_reader-0.1.0\tests
copying dashboard_reader.egg-info\SOURCES.txt -> dashboard_reader-0.1.0\dashboard_reader.egg-info
Writing dashboard_reader-0.1.0\setup.cfg
Creating tar archive
removing 'dashboard_reader-0.1.0' (and everything under it)
* Building wheel from sdist
* Creating isolated environment: venv+pip...
* Installing packages in isolated environment:
  - setuptools==75.6.0
* Getting build dependencies for wheel...
running egg_info
writing dashboard_reader.egg-info\PKG-INFO
writing dependency_links to dashboard_reader.egg-info\dependency_links.txt
writing requirements to dashboard_reader.egg-info\requires.txt
writing top-level names to dashboard_reader.egg-info\top_level.txt
reading manifest file 'dashboard_reader.egg-info\SOURCES.txt'
writing manifest file 'dashboard_reader.egg-info\SOURCES.txt'
* Building wheel...
running bdist_wheel
running build
running build_py
creating build\lib\app
copying app\config.py -> build\lib\app
copying app\__init__.py -> build\lib\app
creating build\lib\app\schemas
copying app\schemas\dashboard.py -> build\lib\app\schemas
copying app\schemas\__init__.py -> build\lib\app\schemas
creating build\lib\app\services
copying app\services\image_validation.py -> build\lib\app\services
copying app\services\__init__.py -> build\lib\app\services
running egg_info
writing dashboard_reader.egg-info\PKG-INFO
writing dependency_links to dashboard_reader.egg-info\dependency_links.txt
writing requirements to dashboard_reader.egg-info\requires.txt
writing top-level names to dashboard_reader.egg-info\top_level.txt
reading manifest file 'dashboard_reader.egg-info\SOURCES.txt'
writing manifest file 'dashboard_reader.egg-info\SOURCES.txt'
installing to build\bdist.win-amd64\wheel
running install
running install_lib
creating build\bdist.win-amd64\wheel
creating build\bdist.win-amd64\wheel\app
copying build\lib\app\config.py -> build\bdist.win-amd64\wheel\.\app
creating build\bdist.win-amd64\wheel\app\schemas
copying build\lib\app\schemas\dashboard.py -> build\bdist.win-amd64\wheel\.\app\schemas
copying build\lib\app\schemas\__init__.py -> build\bdist.win-amd64\wheel\.\app\schemas
creating build\bdist.win-amd64\wheel\app\services
copying build\lib\app\services\image_validation.py -> build\bdist.win-amd64\wheel\.\app\services
copying build\lib\app\services\__init__.py -> build\bdist.win-amd64\wheel\.\app\services
copying build\lib\app\__init__.py -> build\bdist.win-amd64\wheel\.\app
running install_egg_info
Copying dashboard_reader.egg-info to build\bdist.win-amd64\wheel\.\dashboard_reader-0.1.0-py3.13.egg-info
running install_scripts
creating build\bdist.win-amd64\wheel\dashboard_reader-0.1.0.dist-info\WHEEL
creating 'C:\Users\shobh\\dist\.tmp-73vvelsc\dashboard_reader-0.1.0-py3-none-any.whl' and adding 'build\bdist.win-amd64\wheel' to it
adding 'app/__init__.py'
adding 'app/config.py'
adding 'app/schemas/__init__.py'
adding 'app/schemas/dashboard.py'
adding 'app/services/__init__.py'
adding 'app/services/image_validation.py'
adding 'dashboard_reader-0.1.0.dist-info/METADATA'
adding 'dashboard_reader-0.1.0.dist-info/WHEEL'
adding 'dashboard_reader-0.1.0.dist-info/top_level.txt'
adding 'dashboard_reader-0.1.0.dist-info/RECORD'
removing build\bdist.win-amd64\wheel
Successfully built dashboard_reader-0.1.0.tar.gz and dashboard_reader-0.1.0-py3-none-any.whl
~~~

### Build B4: live OpenAI provider

- **Goal:** Implement and stabilize the live Responses API provider, schema repair, estimation provenance, and latency behavior.
- **Prompt summary:** User requested the live provider, one repair attempt, prompt/schema fixes, estimation rules, label tolerance, timeout changes, and latency reduction.
- **Model:** 6 Luna
- **Reasoning effort:** HIGH, MEDIUM, and LIGHT exactly as supplied across the B4 prompts.
- **Why:** I used the supplied effort labels for the live-provider work and its follow-ups.
- **Codex features used:** Codex-assisted code editing and offline tests; Codex made no live calls. I ran every live call locally.
- **Artifacts:** [app/providers/](app/providers/); [tests/](tests/); PR [#6](https://github.com/shobha-bhagwat/dashboard_reader/pull/6).
- **Results:** Reliability improved from 2/4 valid before fixes to 16/16 at default effort and 4/4 at low effort. The runtime effort decision was low. A latency run reduced about 297 seconds to about 87 seconds; output tokens were about 3,200 and reasoning tokens 19–111 for that run. Codex token counts and durations per task: not captured. Full Codex replies: not captured.
- **Decisions and limitations:** I chose low runtime effort. One repair attempt and `max_retries=0` remain. Prompt injection is a documented limitation, not fixed.

## 4. Test

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's test request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link fixtures, reports, commits, PR]
- **Commits / PRs / check output:** [add exact commands and actual output]

### Test-stage benchmark generation, live runs, and scorer fixes

- **Goal:** Generate synthetic benchmark inputs, capture verbatim live responses locally, replay them offline, fix scorer matching bugs, and record benchmark results.
- **Prompt summary:** User requested the benchmark/scorer work and follow-up fixes for printed bars, KPI tiles, and recorded-response replay. Codex made no live calls; I ran every live call locally.
- **Model:** 6 Luna for the benchmark and scorer tasks; 5.6 Luna for small mechanical tasks where supplied; early labels include “GPT-6 Luna” and “Luna 5.6” (TODO(user): confirm same models).
- **Reasoning effort:** MEDIUM for the benchmark/scorer tasks; LIGHT for small mechanical tasks; not captured for any task where it was not supplied.
- **Why:** I used the supplied effort labels and matched the small follow-ups to their stated scope.
- **Codex features used:** Codex-assisted code editing and offline test/replay runs; no live model calls.
- **Artifacts:** [benchmark/](benchmark/); [scripts/](scripts/); [fixtures/recorded/](fixtures/recorded/); [docs/BENCHMARK.md](docs/BENCHMARK.md); PR [#7](https://github.com/shobha-bhagwat/dashboard_reader/pull/7).
- **Checks and results:** pytest grew 79 -> 89 -> 105 -> 109 passed with 1 known Starlette/AnyIO BlockingPortal warning. Four live runs and a corrected replay produced est_bars 4/4, kpi_tiles 8/8, and printed_bars 4/4. Codex token counts and durations per task: not captured. Full Codex replies: not captured.
- **Decisions and review:** I found and corrected scorer bugs for unnamed chart series, KPI categories, and same-label KPI items. Fixtures are verbatim live responses; only synthetic dashboards were committed. My work dashboard and a stock-template sample were used locally and never committed.

## 5. Review

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's review request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link findings, fixes, commits, PR]
- **Commits / PRs / check output:** [add review evidence and actual output]

### Repository security and accessibility review

- **Goal:** Review uploads, prompt injection, rendering, secrets/logging, accessibility, error paths, and dependencies; then address the actionable findings.
- **Prompt summary:** User requested a report-only whole-repository review followed by fixes for fixture capture scope and calm framework error pages.
- **Model:** 6 Luna
- **Reasoning effort:** MEDIUM
- **Why:** The review prompt supplied this model and effort.
- **Codex features used:** Codex-assisted repository review and code editing; no live calls.
- **Artifacts:** Review findings and fixes in the repository; PR [#8](https://github.com/shobha-bhagwat/dashboard_reader/pull/8).
- **Findings and checks:** Three findings were reported. Prompt injection remains covered by prompt wording only and is documented as a limitation, not fixed. Fixture recording was restricted to benchmark/images; framework errors now use the calm error page. The review did not run an accessibility audit or verify package availability. I did not claim either check passed. The fixes also changed [app/config.py](app/config.py) with a None-safe validator; TODO(user): confirm whether Codex reported this change.
- **Codex token counts and durations per task:** not captured. **Full Codex replies:** not captured.

### Manual accessibility review: generated stub dashboard

- **Goal:** Review keyboard navigation and NVDA output for the generated stub page.
- **Prompt summary:** User supplied a manual accessibility review of
  `out/stub_dashboard.html`, generated from the hand-written test stub.
- **Model:** Not provided; this review was performed manually by the user.
- **Reasoning effort:** Not provided; this review was performed manually by the user.
- **Why:** Record user-performed accessibility evidence without attributing it to Codex.
- **Codex features used:** None; the review was performed by the user in Chrome and NVDA.
- **Artifacts:** `out/stub_dashboard.html`, generated by `scripts/render_stub.py` from
  `tests/stubs/`; Chrome 159.0.8154.108; NVDA 2026.3.2.
- **Review evidence:** Keyboard-only review passed: skip link was first and visible on focus,
  Enter moved focus to main content, focus outlines were clear, order was top to bottom,
  summary links jumped to their targets, and Shift+Tab worked without traps. NVDA review
  passed: 1 reached the main heading, H followed heading order, D moved among named landmarks,
  T reached tables, table headers were announced, and estimated values were announced as
  estimated. No problems were found.
- **Scope limits:** Other screen readers, browsers, mobile, high contrast, zoom, text resizing,
  and real non-stub dashboards were not checked.
- **Commits / PRs / check output:** No commit; this was a manual review of the generated stub.

## 6. Document

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's documentation request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link documentation, commits, PR]
- **Commits / PRs / check output:** [add actual output if checks were run]

### Documentation and evidence capture

- **Goal:** Capture lifecycle evidence and align documentation with the recorded benchmark, build, review, and release work.
- **Prompt summary:** User requested documentation-only evidence capture using repository files and supplied notes.
- **Model:** 5.6 Luna
- **Reasoning effort:** LIGHT
- **Why:** This was a small mechanical documentation task.
- **Codex features used:** Codex-assisted documentation editing; no live calls.
- **Artifacts:** [EVIDENCE.md](EVIDENCE.md); [docs/BENCHMARK.md](docs/BENCHMARK.md); PR [#7](https://github.com/shobha-bhagwat/dashboard_reader/pull/7).
- **Checks:** No code checks or live calls. Codex token counts and durations per task: not captured. Full Codex replies: not captured.

### README rewrite

- **Goal:** Rewrite README.md from the supplied draft using repository-verified claims, benchmark results, prompt labels, generated summary output, image assets, Mermaid diagrams, and a checked relative-link set.
- **Prompt summary:** User requested a README-only rewrite, with no live calls or commit; every draft claim was to be checked against repository files, unresolved facts left as TODO(user), and the final report to list TODOs, changed or removed claims, omitted images, and relative-link results.
- **Model:** 5.6 Luna
- **Reasoning effort:** LIGHT
- **Why:** User supplied this model and effort for the documentation evidence task.
- **Codex features used:** Codex-assisted README editing and local repository inspection; no live calls.
- **Artifacts:** [README.md](README.md); [evidence/prompts/README.md](evidence/prompts/README.md); [docs/BENCHMARK.md](docs/BENCHMARK.md); [benchmark/results.json](benchmark/results.json); [fixtures/recorded/estimated_bars.json](fixtures/recorded/estimated_bars.json).
- **Result:** I recorded the demo GIF and screenshots myself with ScreenToGif and the Windows snipping tool, using only benchmark images. Codex wrote the README text from my draft after checking each claim against the repository. I reviewed the result on GitHub and resolved the TODO(user) items myself. All three referenced image files existed, and all 13 relative links checked resolved. No images were omitted.
- **Checks:** No code checks or live calls. Codex token counts and durations per task: not captured. Full Codex replies: not captured.
- **TODO(user) list:** The earlier benchmark note asked to confirm whether “GPT-6 Luna” and “6 Luna” referred to the same model; the review note asked to confirm whether Codex reported the `app/config.py` None-safe validator change; the README rewrite left no unresolved TODO(user) item after my GitHub review.

## 7. Ship

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's ship/release request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link release, commit, PR]
- **Commits / PRs / check output:** [add release evidence and exact output]

### Release v0.1.0

- **Goal:** Publish the source release and record how to run it, benchmark results, and known limitations.
- **Prompt summary:** User requested release notes for v0.1.0 using repository files only, with no Docker image.
- **Model:** 5.6 Luna
- **Reasoning effort:** Light
- **Why:** User supplied this model and effort for the small release-documentation task.
- **Codex features used:** Codex-assisted documentation editing; no live calls.
- **Artifacts:** [RELEASE_NOTES.md](RELEASE_NOTES.md); PR [#10](https://github.com/shobha-bhagwat/dashboard_reader/pull/10).
- **Result:** Release v0.1.0 was published and is run from source. Docker was cut. Known gaps include incomplete sample bar values, unnamed series labels, plain-string labels treated as read, intermittent first-call validation failures rescued by repair, no visually impaired user audit, and no dependency audit.
- **Checks:** Version matched v0.1.0. Codex token counts and durations per task: not captured. Full Codex replies: not captured.

## 8. Automate

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's automation request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link workflow, commits, PR]
- **Commits / PRs / check output:** [add exact CI run and output]

### Offline CI workflow

- **Goal:** Add offline GitHub Actions checks for Ruff and pytest on Python 3.13 with read-only contents permission.
- **Prompt summary:** User requested `.github/workflows/ci.yml`, no secrets or live mode, and current major versions of checkout/setup-python.
- **Model:** 5.6 Luna
- **Reasoning effort:** LIGHT
- **Why:** User described this as a small automation task.
- **Codex features used:** Codex-assisted workflow editing; no live calls.
- **Artifacts:** [.github/workflows/ci.yml](.github/workflows/ci.yml); PR [#9](https://github.com/shobha-bhagwat/dashboard_reader/pull/9).
- **Checks:** First offline run was green: Ruff and pytest. I could not verify action versions or run GitHub Actions offline; I checked the first GitHub run. Codex token counts and durations per task: not captured. Full Codex replies: not captured.

### Task: B3 — HTTP routes and accessible upload page

1. **Goal:** HTTP routes and the accessible upload page, end to end with a stub provider
   (GET /, POST /analyze, GET /healthz, upload page, error page, security headers).
   No live model call yet.
2. **Model and effort:** 6 Luna at MEDIUM for the main B3 build and follow-ups 1 and 2;
   6 Luna at LIGHT for follow-up 3 and for this evidence task. Why: medium for a
   well-specified build task that includes security-relevant behaviour; the lowest setting
   for the small bug fix and the documentation edit.
3. **Codex features used:** local task in this repo, follow-up messages in the same thread,
   running pytest and Ruff in the sandbox. Not used: Plan mode, parallel tasks, codex exec.
4. **Artifacts:** From `git status --short` and `git diff --stat`, grouped as follows.
   App code: `app/main.py`, `app/providers/__init__.py`, `app/providers/base.py`,
   `app/providers/factory.py`, `app/rendering/error_page.py`,
   `app/rendering/upload_page.py`, `app/services/image_validation.py`,
   `app/static/upload.js`. Tests: `tests/test_accessibility_structure.py`,
   `tests/test_api.py`, `tests/test_image_validation.py`. Stubs: `tests/stubs/README.md`,
   `tests/stubs/stub_server.py`. Config: `pyproject.toml`.
5. **Checks run by me in my own terminal:** Before the CSS fix: pytest 61 passed, 1 warning;
   ruff check: All checks passed; ruff format --check: 24 files already formatted. After
   follow-up 3: pytest 63 passed, 1 warning; ruff check: All checks passed; ruff
   format --check: 24 files already formatted. History of the test count in Codex's own
   reports: 47 (first pass), 53 (follow-up 1), 61 (follow-up 2).
6. **Manual check (done by me, in Chrome, against `tests/stubs/stub_server.py`; all output
   was FAKE stub data; the live model path does not exist yet):** The upload page loaded and
   showed a skip link, the h1 "Dashboard Reader", the explanation, the wording "The app
   does not keep the image after the request. The web framework may use a temporary file
   while processing the upload.", a labelled file input, the hint "Maximum file size: 5
   MB. Maximum image size: 20,000,000 pixels.", and an "Analyze dashboard" button.
   Valid image upload: passed; the fake stub dashboard page was returned. (Reported by me)
   A text file renamed fake.png: the page showed "The image could not be read. Choose a
   valid PNG or JPEG image." with a "Return to upload page" link. A 6,000,000-byte file
   big.png: the page showed "The uploaded file is too large." A zero-byte empty.png: the
   page showed "Choose a non-empty PNG or JPEG image and try again." curl.exe -i -X POST
   http://127.0.0.1:8000/analyze -H "Transfer-Encoding: chunked" -d "x": HTTP/1.1 411
   Length Required, the message "The request must include a Content-Length header. Please
   try again." in a role="alert" paragraph, and the headers cache-control: no-store,
   content-security-policy: default-src 'none'; script-src 'self'; style-src 'self';
   img-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none',
   x-content-type-options: nosniff, referrer-policy: no-referrer, x-frame-options: DENY.
   curl.exe -i http://127.0.0.1:8000/: HTTP/1.1 200 OK with the same four security headers
   and cache-control: no-store. The HTML had a label tied to the file input,
   aria-describedby pointing at the hint, a form with method post, action /analyze and
   enctype multipart/form-data, an empty element with role="status" and aria-live="polite",
   and a script tag with src="/static/upload.js" and no inline script. Keyboard-only pass
   and NVDA pass on the upload page and one error page: passed, as reported by me. Browser:
   Chrome, Version 159.0.8154.108.. NVDA version: 2026.3.2. What I heard: Clear reading of
   screen content & error, as applicable. Finding during this check: the stylesheet link
   was rendered as href=""/static/app.css" (doubled quote), so the CSS did not load; the
   pages looked unstyled and the skip link was always visible. The existing tests did not
   catch it. Fixed in follow-up 3. Re-check after the fix: pages look rightly styled. Not
   checked: other browsers, mobile, high-contrast mode, zoom and text resizing, the page
   with JavaScript turned off, a valid chunked upload, and any real (non-stub) dashboard.
7. **Review findings (from my own review of the diff, with an outside AI assistant used for
   planning and review guidance):** Codex disclosed that multipart parsing may spool
   uploads to a temporary file before the route runs, so the spec's "never write uploads to
   disk" rule could not be met by route code alone. Resolution: a size cap applied before
   parsing, plus honest page wording. The first pre-parse limit buffered chunked bodies and
   replayed them through a private Starlette attribute, which I judged fragile. Replaced by
   requiring a Content-Length header (411) plus a 413 cap. FastAPI's default 422 JSON
   response could bypass the error page and echo input. A validation handler now returns
   the calm error page. An unexpected exception around image validation would have
   produced an unstyled 500 without the security headers. Now caught. The first B3 pass
   had thin tests and skipped accessibility checks for the upload and error pages.
   Follow-ups 1 and 2 added them. The stylesheet bug from section 6, found by manual
   testing.
8. **Decisions:** the provider is injected as a dependency, so no test code lives in the
   app; both modes return 503 until the live provider is built; the page works without
   JavaScript; the app writes nothing itself.
9. **Known issue:** DeprecationWarning from Starlette 0.41.3 with AnyIO 4.16.0
   ("The anyio.abc.BlockingPortal alias is deprecated, use
   anyio.from_thread.BlockingPortal instead."). It was not suppressed. A FastAPI and
   Starlette upgrade is planned for the Review stage.
10. **Prompt files:** `10-build-b3-routes-upload.md`, `11-build-b3-followup.md`.
11. **Commits and PR:** to be added. PR link: [https://github.com/shobha-bhagwat/dashboard_reader/pull/5].

## Evidence update note

Entries above were written in one batch. I wrote “I” for decisions, manual tests, diff reviews, and checks. The plan and prompts were drafted by me while Codex wrote all the code. For this evidence task, the supplied label was: `FOR THIS TASK: I am using model 5.6 Luna] at effort LIGHT.`

### Entries added and prompt files used

- Build B4: live OpenAI provider — `13-build-b4-live-provider.md`, `14-build-latency.md`.
- Test-stage benchmark generation, live runs, and scorer fixes — `15-updates-to-build.md`.
- Repository security and accessibility review — `16-review.md`, `17-review-fixes.md`.
- Documentation and evidence capture — `12-build-b3-documentation-capture.md`.
- Offline CI workflow — `18-automate-ci.md`.
- Release v0.1.0 — `19-ship-release.md`.

### TODO(user)

- Confirmed from the picker: 6 Luna and 5.6 Luna are the two models I used. Early prompts typed them as 'GPT-6 Luna' and 'Luna 5.6'.
- Not re-checked after the CSS fix; the earlier keyboard and NVDA passes were before it.
- Confirm whether Codex reported the `app/config.py` None-safe validator change.
- Not mentioned in Codex's summary; I found it in the git diff and judged it a small related fix.
- Not verified by the review itself. The green CI run (PR #9) installed the pinned dependencies from the package index on a clean runner, and pip check reported. No dependency vulnerability audit was run.
