# Test stubs

Files named `stub_*` in this directory are hand-written fakes for unit tests.
They are not model responses, must never be used as recorded fixtures, and must
never be counted in benchmarks.

`stub_benchmark_truth.json` and `stub_benchmark_document.json` are hand-made
scorer test inputs. They are test-only fakes, not model responses or benchmark
fixtures.

`stub_estimated_charts.py` is hand-made pie and bar estimate data for summary
and renderer tests. It is not a recorded response or benchmark fixture.

`stub_label_variants.py` contains hand-made chart documents with numeric,
string, and null point labels plus a null optional axis label for schema tests.

`stub_scorer_series.py` builds hand-made named and unnamed chart series for
scorer category matching tests. It is not a model response or benchmark fixture.
# Stub demo server

This local demo uses hand-written fake dashboard data. **All output is FAKE.**
The app does not keep the image after the request. The web framework may use a temporary
file while processing the upload.
Run from the repository root in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m tests.stubs.stub_server
```

Open `http://127.0.0.1:8000/` and upload a PNG or JPEG screenshot. No model is
called.

The live fixture recorder accepts images only from `benchmark/images/` by default.
For another image, `--outside-repo-output DIR` is required, and `DIR` must resolve
outside the repository. The image is sent to OpenAI and the saved response must not
be committed.