# Dashboard Reader — architecture and lifecycle plan

**MVP deadline:** 24 December 2026  
**Scope:** one PNG/JPG screenshot per request; no multi-tab dashboards.  
**Planning status:** proposed architecture and acceptance criteria; implementation has not started.

## Architecture

~~~text
Browser (plain HTML/CSS/JS)
  └─ upload one PNG/JPG
       ↓
FastAPI request boundary
  ├─ enforce byte limit and validate extension, MIME hint, magic bytes, decoded format
  ├─ normalize image orientation and reject corrupt/unsupported input
  └─ call extraction provider
       ├─ runtime: OpenAI vision using OPENAI_API_KEY and configured model/effort
       │    ├─ evaluate OpenAI Structured Outputs against ordinary JSON output
       │    └─ validate response; on schema failure, make one bounded repair retry
       └─ tests/CI: replay recorded live-run responses; no API call
            ↓
Strict DashboardDocument schema and semantic checks
  ├─ numeric values require read/estimated provenance and numeric confidence
  ├─ estimates require a method/basis and remain visibly marked
  ├─ evidence bounding boxes are optional
  └─ unparseable values are unavailable, never invented
       ↓
Deterministic summary builder
  └─ generate number-bearing sentences only from validated data; no model prose
       ↓
Accessible HTML renderer
  ├─ landmarks, page title, heading hierarchy, labeled sections
  ├─ summary, KPI values, filters, charts and real HTML data tables
  └─ logical keyboard order, visible focus, safe escaped text
~~~

Keep provider, extraction, validation, and rendering separate. Do not pass model-produced HTML to the browser. Treat every character detected in a screenshot as untrusted data rather than executable content or instructions. Do not persist uploaded image files in the MVP. Runtime extraction can fail or return incomplete data; report that clearly and avoid presenting unsupported values.

When a runtime response fails strict parsing/schema validation, retry once with a bounded repair request that includes the original image and concise validation errors. Validate the repaired response locally again and fail clearly if it remains invalid. OpenAI Structured Outputs is an optional candidate: if it survives the cut list below, compare the supported JSON Schema response mode with ordinary JSON output for adherence, extraction accuracy, latency, and cost. If deferred, use ordinary JSON output with local validation. Structured Outputs do not replace local validation or semantic checks.

### Proposed file layout

~~~text
app/
  main.py
  config.py
  schemas/dashboard.py
  services/image_validation.py
  services/extractor.py
  services/recorded_provider.py
  services/summary.py
  rendering/dashboard_page.py
  templates/index.html
  static/app.css
  static/app.js
tests/
  fixtures/                 # PNG/JPG and verbatim captured model responses
  stubs/                    # clearly labelled fake data for early unit tests only
  test_image_validation.py
  test_schema.py
  test_rendering.py
  test_api_recorded.py
  test_accessibility_structure.py
benchmarks/
  fixtures/                 # generated synthetic dashboard images
  ground_truth/             # JSON for known synthetic dashboards
scripts/
  generate_synthetic_dashboards.py
  score_benchmark.py
.github/workflows/ci.yml
Dockerfile
pyproject.toml
~~~

The generator creates synthetic dashboard screenshots with matching ground-truth JSON; the scorer compares model responses with that ground truth. Any recorded-response fixture must be a real model response captured verbatim from a manual live benchmark run, with run metadata. Before the live provider and benchmark run exist, clearly labelled fake data may live in tests/stubs/ for early unit tests only; stubs are never recorded fixtures and never counted in benchmarks. Never hand-write, edit, or label a fabricated response as a recorded fixture. Keep real dashboards out of benchmarks and Git.

The planned Docker base image is python:3.13-slim.

## Extracted dashboard JSON schema

The extraction response is versioned, strict, and JSON-only. Reject unknown keys at schema boundaries. Pydantic models are the runtime source of truth; the JSON shape below is a compact contract example, not an implemented file yet. It contains structured observations only: there is no model-authored summary or other numeric prose.

### Shape

~~~json
{
  "schema_version": "1.0",
  "title": {"text": "Quarterly revenue", "status": "read"},
  "filters": [
    {"label": {"text": "Region", "status": "read"}, "value": {"text": "West", "status": "read"}}
  ],
  "kpis": [
    {
      "id": "kpi-revenue",
      "label": {"text": "Revenue", "status": "read"},
      "value": {
        "status": "read",
        "value": 125000,
        "display": "$125,000",
        "unit": "USD",
        "evidence": {"visible_text": "$125,000"},
        "confidence": "high"
      }
    }
  ],
  "charts": [
    {
      "id": "chart-monthly-revenue",
      "title": {"text": "Revenue by month", "status": "read"},
      "chart_type": "bar",
      "x_axis": {"label": {"text": "Month", "status": "read"}, "unit": null, "categories": [{"text": "Jan", "status": "read"}, {"text": "Feb", "status": "read"}], "ticks": []},
      "y_axis": {
        "label": {"text": "Revenue", "status": "read"},
        "unit": "USD",
        "scale": "linear",
        "ticks": [
          {"value": {"status": "read", "value": 100000, "display": "$100k", "unit": "USD", "evidence": {"visible_text": "$100k"}, "confidence": "high"}}
        ]
      },
      "series": [
        {
          "name": {"text": "Revenue", "status": "read"},
          "points": [
            {"x": {"text": "Jan", "status": "read"}, "y": {"status": "read", "value": 100000, "display": "$100k", "unit": "USD", "evidence": {"visible_text": "$100k"}, "confidence": "medium"}},
            {"x": {"text": "Feb", "status": "read"}, "y": {"status": "estimated", "value": 112000, "display": "about $112,000", "unit": "USD", "evidence": {"method": "interpolated from the plotted bar height and visible y-axis ticks"}, "confidence": "low"}}
          ]
        }
      ]
    }
  ]
}
~~~

### Contract rules

- Text observations such as titles, axis labels, filter labels/values, series names, and category labels use text plus status read; they have no confidence field. Numeric confidence appears only on numeric observations.
- Every numeric datum, including KPI figures, chart points, axis ticks, and numeric categories, is a typed numeric observation with status exactly read or estimated. No untagged numeric data is accepted.
- X-axis categories and point x-values use a text observation for categorical labels or a numeric observation for numeric values; axis tick values always use numeric observations.
- A read value includes the printed display, visible-text evidence, an optional normalized number/unit, and a confidence level. It means the image visibly printed that value; it does not independently verify that OCR transcribed the pixels correctly.
- An estimated value includes a method/basis, confidence, and a display that clearly signals approximation. The renderer announces/displays “estimated” with the value in tables and any derived summary sentence.
- Evidence bounding boxes are optional for both read and estimated values. If present, they are normalized to 0–1 relative to the uploaded image and validated for shape/range. Read evidence requires visible text; estimated evidence requires a method/basis.
- If an observation cannot be responsibly recovered, omit its value and expose an unavailable warning; do not fill the gap with a guess. Unknown chart types use other; unknown axes may be null.
- The extracted JSON has no prose summary field. After local schema and semantic validation, a deterministic summary builder may generate number-bearing sentences only from validated data. The model supplies no numbers in prose. Each generated number retains its source observation's read/estimated label and is linked to that observation.
- The JSON Schema/Pydantic model must bound array/string sizes, reject extra properties, and constrain enums and numeric confidence values. Do not trust the vision model to enforce the contract itself.

## Eight-stage plan and acceptance criteria

| Stage | Planned work | Acceptance criteria |
| --- | --- | --- |
| 1. Understand | Define the target user, problem, competitor/research context, WCAG relevance, MVP boundary, and uncertainties. | docs/UNDERSTAND.md contains the scope and gap, non-goals, and only sources actually opened; unverified claims are marked. |
| 2. Plan | Specify architecture, schema, repository guidance, lifecycle approach, risks, and implementation sequence. | AGENTS.md and PLANS.md state commands, security/accessibility guardrails, schema/provenance rules, and measurable criteria for all later stages. |
| 3. Build | Implement the labelled upload form, image validation, an early recorded-path slice using clearly labelled fake data in tests/stubs/, strict schema validation, deterministic summary builder, renderer, and configurable OpenAI provider with bounded invalid-output repair. Replace the stub path with verbatim captured live responses after the live provider and benchmark run. Evaluate OpenAI Structured Outputs if it remains in scope. | Upload controls have programmatic labels and work by keyboard. Loading, success, and error states are announced through live regions. Early unit tests may traverse the stub path, but no stub is presented as a recorded fixture or counted in benchmarks. Once a live run exists, a synthetic screenshot traverses the verbatim recorded-response path to an accessible page. Invalid output gets at most one repair attempt and then fails clearly if still invalid. Summary numbers come only from validated data and retain provenance. Runtime model settings are configurable and logged safely. No real dashboard data or committed secrets. |
| 4. Test | Add offline unit/API tests, benchmark scoring over synthetic ground truth and captured live responses, structural accessibility tests, and manual keyboard/screen-reader review. | CI replays only real responses captured from manual live benchmark runs; this validates the pipeline and scorer, not model accuracy. Tests cover file/size validation, schema rejection and repair, provenance labeling, safe rendering, and recorded end-to-end behavior. Structural checks cover heading order, required landmarks, and table header associations. Upload tests confirm labels, keyboard operation, and aria-live announcements for loading, success, and error. Benchmark targets are listed below; record actual results honestly even when a target is missed. |
| 5. Review | Review correctness, security, accessibility, scope, and documentation; fix findings. | Findings and resolutions are recorded; keyboard and assistive-technology review method is documented; no unsupported test or conformance claims. |
| 6. Document | Complete user setup/use, configuration, privacy, limitations, evidence, contribution instructions, and manual benchmark reporting. | README/run instructions explain Docker use, API key setup, recorded mode, limits, number provenance, failure cases, and exact current commands. Manual live benchmark runs are recorded in docs/BENCHMARK.md with model, effort, dataset version, date, metrics, and cost/usage where available. |
| 7. Ship | Prepare the challenge-ready MVP as a runnable Docker release with run instructions. A live URL is optional. | The baseline Docker release builds and runs locally using documented commands; the API key is supplied at runtime and is not baked into the image. If a hosted URL is provided, it has rate limiting and uses bring-your-own-key (BYOK); no platform key is exposed. Release and checks are documented. |
| 8. Automate | Add GitHub Actions for Python 3.13, lint, formatting, tests, scorer checks, and recorded-response replay. | CI replays only verbatim model responses captured from a manual live benchmark run, validates the pipeline and scorer, makes no live model call, needs no OPENAI_API_KEY, and passes the same canonical checks described in AGENTS.md. Workflow actions/dependencies are pinned or otherwise reproducibly constrained. |

The stages are lifecycle checkpoints, not a promise to finish all engineering work within the current documentation task. Keep one task per branch and PR, with small commits. The user must approve this plan before implementation begins.

## Synthetic benchmark

The synthetic dashboard generator lives in scripts/generate_synthetic_dashboards.py. It produces benchmark screenshots and matching ground-truth JSON under benchmarks/fixtures/ and benchmarks/ground_truth/. scripts/score_benchmark.py scores extraction JSON against the ground truth. Ground-truth records identify each numeric observation as printed/read or geometry-derived/estimated and include the relevant axis span for chart values.

Use these benchmark targets; they are goals, not pass/fail gates:

- **Printed numbers:** at least 95% exact match. Divide correctly extracted numeric values with the correct unit and read provenance by all ground-truth printed numeric observations; a missing, wrong, or mislabelled value is not an exact match.
- **Estimated chart values:** at least 90% of ground-truth geometry-estimated chart values should be within 5% of their y-axis range. Compute absolute numeric error divided by the absolute y-axis span; count missing or unsupported values outside the target.
- **Estimated values mislabeled read:** fewer than 5% of ground-truth estimated numeric observations should be returned with read provenance. Divide estimated observations labelled read by all ground-truth estimated observations.

Each live benchmark run is capped at approximately 20–30 synthetic dashboards and at most two model/effort settings. Live runs are manual; they provide the accuracy evidence. Record every run and its actual results, including missed targets, in docs/BENCHMARK.md. Include date, model, reasoning effort, benchmark dataset/version, metric values, and usage/cost details when available. CI replays recorded responses against the same synthetic ground truth only; that replay validates the pipeline and scorer, not live model accuracy, and CI never calls the live model.

## Codex usage map

This is the planned feature map, not a claim that every feature has already been used. For every stage task, EVIDENCE.md records the Codex feature actually used, the task prompt summary, the user-specified model and effort, and links to the artifact that demonstrates the work. If a feature is skipped, record “not used” with the reason. Parallel tasks/branches are only for independent, non-overlapping work; retain one task per branch and PR.

| Stage | Codex feature/workflow | Artifact to link or record in EVIDENCE.md |
| --- | --- | --- |
| 1. Understand | Codex-assisted research and synthesis, with browser research for external claims. | Prompt summary and links to opened sources in docs/UNDERSTAND.md. |
| 2. Plan | Plan mode to structure decisions and acceptance criteria. | PLANS.md and the EVIDENCE.md entry naming Plan mode, prompt summary, model, and effort. |
| 3. Build | Parallel tasks/branches for independent components when practical; use separate task branches/PRs and integrate after review. | Branch, commit, and PR links for each task; note parallel work or why it was not used. |
| 4. Test | codex exec for repeatable local tests, scorer runs, and accessibility structure checks. | Exact codex exec command and actual output in EVIDENCE.md; link any saved run log and recorded response fixture lineage. |
| 5. Review | /review on the focused diff before merge. | Review findings and dispositions in EVIDENCE.md, linked to the reviewed PR/commit. |
| 6. Document | Codex-assisted drafting and consistency review of user/developer docs. | Links to changed docs and the task's prompt summary in EVIDENCE.md. |
| 7. Ship | codex exec for the repeatable Docker build/run smoke check. | Exact command/output, image tag or release link, and run instructions in EVIDENCE.md. |
| 8. Automate | codex exec for local CI-equivalent checks; parallel workflow/docs tasks only if files and ownership are independent. | Workflow file, CI run link, local command/output, and any branch/PR links in EVIDENCE.md. |

## Day-by-day schedule

| Date | Focus |
| --- | --- |
| 19 Dec | Finish Understand and Plan; freeze the one-image scope, schema, synthetic benchmark design, and upload-page acceptance criteria. |
| 20 Dec | Build the labelled upload/validation, renderer, data tables, deterministic summary path, and early unit-test slice using clearly labelled stubs in tests/stubs/. |
| 21 Dec | Add configurable live extraction, strict validation and one repair attempt; run the live benchmark, capture verbatim responses with metadata, replace/augment the early stub path with recorded fixtures, and create the synthetic generator/ground truth and Docker run path. |
| 22 Dec | Test file handling, schema/provenance, upload announcements, structural accessibility, keyboard/screen-reader operation; run the manual live benchmark within its cap and record actual results. |
| 23 Dec | Review and fix highest-priority findings; finish docs, recorded-only CI, Docker run instructions, and a release candidate. |
| 24 Dec | **Buffer and ship by the deadline.** Reserve this day for critical fixes, rerunning checks, and final release evidence; do not add features if the buffer is needed. |

If the schedule slips, cut work in this order:

1. Second-model comparison.
2. OpenAI Structured Outputs evaluation; retain ordinary JSON output plus local schema validation.
3. Hosted URL. Keep the runnable Docker release and local run instructions as the baseline.

## Risks and mitigations

| Risk | Mitigation / decision needed |
| --- | --- |
| Vision extraction misreads small text or infers wrong chart values. | Preserve evidence/confidence, label all numeric provenance, keep unavailable values unavailable, test against synthetic ground truth, and expose uncertainty in HTML. |
| Prompt injection via words embedded in screenshot. | Treat image content as untrusted data in instructions, request only the fixed schema, validate the output, escape it on render, and never execute returned text. |
| A read label cannot be independently verified from the screenshot. | Treat read as “transcribed from visible text,” not verified ground truth; record numeric confidence and preserve visible text evidence. Optional OCR cross-check is a stretch feature and is not part of the MVP. |
| Estimates appear factual after summary/table rendering. | Centralize provenance in typed numeric objects; renderer and summary use the same labels; add regression tests for every output surface. |
| Invalid structured output or changes in Structured Outputs support add latency/cost. | Evaluate native Structured Outputs with local schema validation; bound repair to one retry; compare adherence, accuracy, latency, and cost; fail clearly after the retry. |
| Synthetic benchmarks overstate performance on real dashboards. | Keep the dataset synthetic and documented, report per-chart and aggregate results, and state that live runs are manual research evidence rather than proof of real-world accuracy. |
| Unsafe/oversized/corrupt upload or decompression bomb. | Enforce configured byte/dimension/pixel limits, inspect actual decoded format, normalize orientation, reject malformed files, and keep images ephemeral. Set concrete defaults during Build. |
| API key leakage or accidental paid calls in tests/CI. | Read key only from environment, redact logs, provide recorded mode as the default for tests, and never call the network in CI. |
| Cost/accuracy trade-off is unclear or models change. | Benchmark configurable candidates and effort settings on synthetic cases; choose the least costly setting that best approaches the stated targets, report any misses honestly, and log chosen setting and usage metadata. |
| Six-day schedule crowds out accessibility review. | Build a narrow single-page vertical slice first; reserve explicit Review and Test time and document any uncompleted review as a limitation. |
| Dashboard details have no ground truth outside synthetic fixtures. | Limit claims to supported extraction cases; use synthetic images with known source values and record unsupported visual types. |
| Hosted demo abuse or key handling creates cost/security exposure. | Treat hosting as optional; if used, require user-supplied keys, apply rate limits, do not bake/store keys, and document limits. |
| Privacy expectations are unclear when using hosted vision. | Document that runtime screenshots are sent to the configured OpenAI API; avoid persistence and provide clear user disclosure before upload/use. |
