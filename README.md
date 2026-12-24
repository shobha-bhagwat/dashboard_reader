# Dashboard Reader

[![CI](https://github.com/shobha-bhagwat/dashboard_reader/actions/workflows/ci.yml/badge.svg)](https://github.com/shobha-bhagwat/dashboard_reader/actions/workflows/ci.yml)
![Latest release](https://img.shields.io/github/v/release/shobha-bhagwat/dashboard_reader)

**A dashboard screenshot goes in. A page a screen reader can read comes out. Every number is labelled read or estimated.**

![Demo showing a dashboard upload and its accessible reading page](docs/images/demo.gif)

**Judges' tour:** [Evidence pack](docs/CODEX_EVIDENCE_PACK.md) · [Prompts](evidence/prompts/) · [Eight lifecycle stages](#built-with-codex) · [Benchmark](docs/BENCHMARK.md) · [Release v0.1.0](https://github.com/shobha-bhagwat/dashboard_reader/releases/tag/v0.1.0) · [Try it](#try-it)

![Result page showing summary, labelled values and data tables](docs/images/result-page.png)

## In plain words

A dashboard screenshot is a silent rectangle to many screen readers. Dashboard Reader turns one PNG or JPG screenshot into a web page with headings, keyboard navigation, a plain-language summary and data tables. Printed numbers are marked **read**; values inferred from chart geometry are marked **estimated**. Unavailable values are not invented.

<details>
<summary>How it works and what is included</summary>

Upload validation checks image type, bytes, decodability, file size and pixel count. A configured vision provider or recorded-response provider extracts a strict dashboard document. The app validates it, then builds the summary and semantic HTML. Text from screenshots is treated as untrusted data and rendered as escaped text.

The project uses Python 3.13, FastAPI 0.115.6, Pydantic 2.10.3, Pillow 11.0.0, OpenAI 3.74.1, pytest 8.3.4 and Ruff 0.9.2. Dependencies and versions are in [pyproject.toml](pyproject.toml).

The default mode is `recorded`, using files in `fixtures/recorded`; it does not require an API key. Live mode is manual and opt-in. Configure `DASHBOARD_READER_MODE=live`, `DASHBOARD_READER_MODEL`, and `OPENAI_API_KEY`. Optional settings include `DASHBOARD_READER_REASONING_EFFORT`, `DASHBOARD_READER_REQUEST_TIMEOUT` (default 180 seconds), `DASHBOARD_READER_MAX_OUTPUT_TOKENS` (default 12000), `DASHBOARD_READER_MAX_UPLOAD_BYTES` (default 5 MiB), and `DASHBOARD_READER_MAX_PIXELS` (default 20,000,000). The default fixture directory can be changed with `DASHBOARD_READER_FIXTURES_DIR`.

### What a screen reader hears

Exact output from the repository summary builder for [the recorded estimated-bars response](fixtures/recorded/estimated_bars.json), run locally without network access:

> No title was visible.
>
> SYNTHETIC DATA · Estimated bar values is a bar chart.
>
> Series 1 (no visible name): lowest about 30 (estimated) at A; highest about 75 (estimated) at D. Lowest and highest are based partly on estimated values.

</details>

## Try it

<details>
<summary>Try it</summary>

From the repository root, install and run in recorded mode:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
$env:DASHBOARD_READER_MODE = "recorded"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/` and upload a PNG or JPG. Python 3.13 is required. For live mode configuration, see [RELEASE_NOTES.md](RELEASE_NOTES.md).

</details>

## Built with Codex

<details>
<summary>Built with Codex: the eight stages</summary>

I drafted the plan and prompts with help from an AI assistant, and Codex wrote all the code. I performed the described manual checks and live benchmark calls locally. I did not use Docker, hosted URLs, scheduled tasks, skills or an @codex review.

| Stage | Work recorded | Prompt model and effort labels |
| --- | --- | --- |
| Understand | User, problem and research gap | GPT-6 Luna at reasoning effort EXTRA HIGH |
| Plan | Architecture, schema and lifecycle criteria | GPT-6 Luna at reasoning effort EXTRA HIGH; Luna 5.6 at reasoning effort LIGHT |
| Build | Schema, renderer, upload flow and live/recorded providers | GPT-6 Luna at reasoning effort MEDIUM; 6 Luna at Medium effort; 6 Luna at effort Medium; 6 Luna at effort MEDIUM; 6 Luna at effort HIGH; 6 Luna at effort LIGHT; 5.6 Luna at effort LIGHT |
| Test | Offline tests, live runs, scorer and replay | 6 Luna at MEDIUM |
| Review | Security, correctness and accessibility review fixes | 6 Luna at MEDIUM |
| Document | Documentation and evidence capture | 5.6 Luna at effort LIGHT (the lowest setting); 5.6 Luna] at effort LIGHT |
| Ship | Release v0.1.0 | 5.6 Luna at effort Light |
| Automate | Offline CI | 5.6 Luna at effort LIGHT |

These labels are copied from the task lines in [the prompt files](evidence/prompts/). Some prompts contain several tasks, so the Build row lists the range found there. The documentation task in this README was supplied as model 6 Luna at effort MEDIUM.

The CI workflow runs Ruff and pytest on Python 3.13 with recorded mode. In the evidence log, test runs grew from 42 to 61, 79, 89, 105 and 109 passing tests; later run outputs and known warnings are documented in [EVIDENCE.md](EVIDENCE.md). This is recorded history, not a claim that I reran the full suite for this README edit.

**Accessibility review:** I manually reviewed a generated stub result page with keyboard navigation and NVDA 2026.3.2 in Chrome 159.0.8154.108. I also reviewed the upload page and one error page; the recorded check found a doubled quote in the stylesheet link. I fixed it in a follow-up, but did not re-check those pages after that fix. Other browsers, mobile, high contrast, zoom, text resizing, JavaScript disabled and a real non-stub dashboard were not checked. No automated accessibility audit or blind/low-vision user test is recorded.

**Review findings:** I recorded fixes for fixture recording boundaries and framework error pages. Prompt injection remains a limitation: image text can still influence model values. I did not run a dependency vulnerability audit.

</details>

<details>
<summary>Benchmark and limitations</summary>

The benchmark uses three generated synthetic dashboards: `estimated_bars`, `kpi_tiles` and `printed_bars`. Estimated values pass when their error is at most 5% of the truth record's axis span. Printed values require exact normalized display text and read provenance. The benchmark targets are goals, not gates.

![Synthetic estimated-bars dashboard used by the benchmark](benchmark/images/estimated_bars.png)

| Run | Scorer | estimated_bars, estimated within 5% | kpi_tiles, exact | printed_bars | Images without valid document |
| --- | --- | ---: | ---: | --- | ---: |
| A, first live run | v1 | 0% | 4/8 | Schema failure | Not stated in run history |
| B, live | v1 matching | 0/4 | 4/8 | Valid document, exact 0/4 due to scorer matching bug | 0 of 3 |
| C, live before KPI fix | v2 | 4/4 | 0/8 due to scorer matching bug | Schema failure | 1 of 3 |
| D, live after first KPI matching fix | v2 | 4/4 | 0/8 due to scorer matching bug | Schema failure | 1 of 3 |
| Replay after corrected KPI matching | corrected scorer | 4/4 | 8/8 | 4/4 | 0 of 3 |

`printed_bars` failed schema validation in three of four live runs: A, C and D. Its run B response was valid and contained the four correct values, but scorer v1 scored exact 0/4 because of a matching bug. Replay uses saved fixtures and is pipeline/scorer evidence, not live accuracy evidence. [docs/BENCHMARK.md](docs/BENCHMARK.md) explains scorer versions, failures and fixture behavior. The exact saved replay result in [benchmark/results.json](benchmark/results.json) is from model `gpt-6.1-terra`, effort `low`, date `2026-12-23`: `estimated_bars` 4/4 within threshold, `kpi_tiles` 8/8 printed exact, `printed_bars` 4/4 printed exact, and 0 of 3 images without a valid document.

> [!NOTE]
> The replay summary reports that 0 of 3 images produced no valid document. It replays saved fixtures and does not measure live model accuracy.

The evidence log records 2/4 valid responses before fixes, 16/16 at default effort after fixes and 4/4 at low effort. It also records one latency run changing from about 297 seconds to about 87 seconds after reducing estimated points. This is a single-image observation, not a general speed claim. The dataset has only three synthetic images and does not establish accuracy on real dashboards or other settings.

Other known limits: one screenshot per request; only PNG and JPEG; some chart values may be omitted; unnamed series use a fallback name; plain-string labels are accepted as read text; and a first live call may fail schema validation, with one bounded repair attempt. Uploads are not retained by the app itself, though the web framework may spool a temporary file while processing. The app reads the API key from the environment and does not log it. Only synthetic dashboards are included in this repository.

### Request flow

```mermaid
flowchart LR
    A["Upload one image"] --> B["Validate image"]
    B --> C["Extract dashboard data"]
    C --> D["Validate strict schema"]
    D --> E["Build summary and tables"]
    E --> F["Render accessible page"]
```

Text version: upload one image, validate it, extract dashboard data, validate the strict schema, build the summary and tables, and render the accessible page.

### Number provenance

```mermaid
flowchart TD
    A["Numeric observation"] --> B["Visible printed value"]
    A --> C["Inferred from chart geometry"]
    B --> D["Label read"]
    C --> E["Label estimated"]
    D --> F["Keep visible text evidence"]
    E --> G["Keep method and approximation wording"]
```

Text version: a visible printed value is labelled read and keeps its visible-text evidence. A value inferred from chart geometry is labelled estimated and keeps its method and approximation wording.

</details>

<details>
<summary>Future scope</summary>

> [!IMPORTANT]
> Everything here is an idea: not built, not tested.

Ideas include using a dashboard's exported data when available; handling multiple tabs, PDFs and slides; keyboard shortcuts and screen-reader add-ons; question answering and CSV export; and self-hosted models, larger benchmarks, user research and broader accessibility testing. None of these are part of the current release.

</details>

<details>
<summary>Repository map and project status</summary>

The v0.1.0 release is published. The repository contains the upload page, recorded and live providers, strict schema, deterministic summary builder, accessible renderer, tests, synthetic benchmark and CI. No Docker image or hosted service is part of the release, and no user research is recorded.

| Path | Contents |
| --- | --- |
| `app/` | FastAPI app, config, providers, schema, services, rendering and static files |
| `tests/` | Offline tests and clearly labelled early stubs |
| `benchmark/` | Synthetic images, truth, scorer, live runner and replay results |
| `fixtures/` | Recorded provider responses for synthetic images |
| `scripts/` | Fixture, evidence-pack and stub-rendering utilities |
| `docs/` | Research, benchmark, evidence pack and images |
| `evidence/` | Prompt files and lifecycle evidence |
| `.github/` | Offline CI workflow |
| `AGENTS.md` | Repository instructions and guardrails |
| `PLANS.md` | Architecture and lifecycle plan |
| `EVIDENCE.md` | Lifecycle evidence and recorded checks |
| `RELEASE_NOTES.md` | v0.1.0 contents and use |
| `pyproject.toml` | Packaging, pinned dependencies and Ruff configuration |

## Licence

No licence has been chosen yet; all rights are reserved by the author.

</details>
