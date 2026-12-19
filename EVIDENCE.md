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
