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

### Task: [add task name]

- **Goal:** [record goal]
- **Prompt summary:** [summarize the user's build request]
- **Model:** Not provided; record exactly before completing this task.
- **Reasoning effort:** Not provided; record exactly before completing this task.
- **Why:** [record rationale]
- **Codex features used:** [record feature or not used and why]
- **Artifacts:** [link files/commit/PR]
- **Commits / PRs / check output:** [add actual links and output; do not claim unrun checks]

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
