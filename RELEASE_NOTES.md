# Dashboard Reader v0.1.0

## Release contents

Dashboard Reader turns one PNG or JPG screenshot of a business-intelligence dashboard into an accessible page for keyboard and screen-reader users. The release includes:

- PNG/JPG upload validation with file-size, format, decodability, and pixel-limit checks.
- Validated dashboard extraction models and provenance-aware values: `read` for visible text and `estimated` for values inferred from chart geometry.
- Semantic HTML with landmarks, headings, keyboard navigation, real data tables, and a plain-language summary.
- Recorded-response and live extraction modes.
- Synthetic benchmark generation, scoring, replay, and offline tests.
- Python 3.13 packaging, FastAPI, plain HTML/CSS/JavaScript, pytest, Ruff, and pinned project dependencies.

## Run from source

From the repository root, create and install the project:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

### Recorded mode

Set `DASHBOARD_READER_MODE` to `recorded`, then start the app:

```powershell
$env:DASHBOARD_READER_MODE = "recorded"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Recorded fixtures are read from `DASHBOARD_READER_FIXTURES_DIR`; the default is `fixtures/recorded`.

### Live mode

Set `DASHBOARD_READER_MODE` to `live`, configure `DASHBOARD_READER_MODEL`, and provide `OPENAI_API_KEY` through the environment. Optional environment variables are `DASHBOARD_READER_REASONING_EFFORT`, `DASHBOARD_READER_REQUEST_TIMEOUT`, and `DASHBOARD_READER_MAX_OUTPUT_TOKENS`.

```powershell
$env:DASHBOARD_READER_MODE = "live"
$env:DASHBOARD_READER_MODEL = "<model name>"
$env:OPENAI_API_KEY = "<environment-provided key>"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

The live path is manual and opt-in. The environment variable names above are configuration names only; no credential is included here.

## Benchmark results

`docs/BENCHMARK.md` reports the following exactly:

### Run history

- Run A (first live run, scorer v1): estimated_bars estimated<=5% 0%, kpi_tiles exact 4/8, printed_bars schema failure.
- Run B (live, scorer v1 matching): estimated_bars estimated<=5% 0/4, kpi_tiles exact 4/8, printed_bars valid document but exact 0/4 because of the scorer matching bug (the recorded response contains the four correct values). 0 of 3 images invalid.
- Run C (live, scorer v2 before the KPI fix): estimated_bars estimated<=5% 4/4, kpi_tiles exact 0/8 (this was the KPI matching bug), printed_bars schema failure. 1 of 3 images invalid.
- Run D (live, after the first KPI matching fix): estimated_bars estimated<=5% 4/4, kpi_tiles exact 0/8, printed_bars schema failure. 1 of 3 images invalid.

The kpi_tiles exact 0/8 scores in runs C and D, and the 0/8 replay after the first KPI matching fix, were scorer matching bugs. The recorded response contains the printed KPI values and change figures. With the corrected KPI matching, replay scores kpi_tiles exact 8/8.

Replay after the corrected KPI matching: estimated_bars estimated<=5% 4/4, kpi_tiles exact 8/8, printed_bars exact 4/4. 0 of 3 images invalid.

Replay results come from the saved fixtures. In `benchmark/run_live.py`, the response fixture is written only after `provider.extract()` returns successfully. When validation fails, that run does not write a fixture for that image; with `--force`, any pre-existing fixture remains unchanged. The `printed_bars` fixture is from run B for that reason. `printed_bars` produced a schema failure in 3 of its 4 live runs (A, C and D).

`benchmark/results_scorer_v1.json`: I have checked it, and it holds the scorer v1 results for run B only (printed_bars exact 0/4). It does not hold runs A or C.

### Results status and failures

Not run yet. No live benchmark was run by the implementation agent.

The benchmark documentation records these `printed_bars` failures: schema failure in runs A, C, and D; run B produced a valid document but scored exact 0/4 because of the scorer matching bug. The saved replay after corrected KPI matching reports printed_bars exact 4/4.

## Known limitations

- The benchmark dataset has only three synthetic images.
- A benchmark run evaluates one model and one effort setting; results do not support general accuracy claims about real dashboards, other layouts, or other model settings.
- Replay confirms scorer and pipeline behavior only; it is not live accuracy evidence.
- Multi-tab dashboards are out of scope for this version.
- Values inferred from chart geometry remain estimates and are not presented as facts; unavailable evidence is not invented.
- Live model calls are manual and opt-in; the default and CI test path is recorded/offline and must not require a live API call.
- Uploaded image text is untrusted input, and uploaded images are not retained by the application itself; the web framework may use a temporary file while processing an upload.

## Version check

`pyproject.toml` declares version `0.1.0`, which matches release version `v0.1.0`.

## TODO(user)

None left by this release-notes task.
