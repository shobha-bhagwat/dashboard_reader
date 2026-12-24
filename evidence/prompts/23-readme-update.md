# Prompt 23: README update

- Date sent: 24 Dec 2026
- Model / effort: 6 Luna / MEDIUM

~~~text

FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Document task: rewrite README.md. Edit README.md only. Do not commit. Make no live calls. Do not edit EVIDENCE.md, AGENTS.md, PLANS.md or any prompt file.

The draft between the DRAFT START and DRAFT END markers is source material that I wrote with help from an AI assistant. Treat every factual claim in it as unverified. Check each claim against the repository (code, pyproject.toml, AGENTS.md, PLANS.md, EVIDENCE.md, RELEASE_NOTES.md, docs/BENCHMARK.md, benchmark/results.json, evidence/prompts/, .github/workflows/ci.yml, git log and the real file tree), and correct or remove anything that is wrong. Where the draft says [VERIFY], confirm the fact from a file in the repository and fix it if it differs. Where the draft has a [FILL] marker, fill it only from a file in the repository. If no file has the fact, leave a line "TODO(user): ..." and do not guess.

Rules:
- Do not invent numbers, test counts, dates, model names, model or effort labels, PR numbers, timings or results. Copy benchmark numbers exactly from docs/BENCHMARK.md, including the run history and the printed_bars failures. Do not round or improve any number.
- The model and effort labels in the stage table must be copied exactly from the "FOR THIS TASK" lines in evidence/prompts/ (some files hold several prompts; summarise the range honestly, for example "6 Luna at MEDIUM and HIGH; 5.6 Luna at LIGHT").
- The "What a screen reader hears" block must be produced from fixtures/recorded/estimated_bars.json using the repository's own summary builder, run locally with no network. Copy its output text exactly. If you cannot run it, leave a TODO(user) and say why.
- Include docs/images/demo.gif, docs/images/result-page.png and benchmark/images/estimated_bars.png only if the file exists. Otherwise omit that image and list it in the TODO list. Every image needs real alt text that says what is shown.
- Do not mention Docker, hosted URLs, scheduled tasks, skills or @codex review as things that were done. Say honestly that they were not used.
- Keep both Mermaid diagrams valid for GitHub: every node label in double quotes, no special characters outside the quotes. Keep the text version of each diagram.
- Every link must point to a file or URL that exists. Check relative links against the file tree.
- Keep the first screen short and lively: title, badges, tagline, demo, judges' tour, "In plain words". Use GitHub alert callouts (> [!NOTE], > [!IMPORTANT], > [!WARNING]) where the draft does. Use collapsible <details> sections for the long parts. Do not use emoji or decorative symbols, because this is an accessibility project; do not use colour or symbols as the only carrier of meaning.
- Write in the first person ("I") for decisions, manual tests, diff reviews, checks, merges and bugs I found. Keep the sentence that says I drafted the plan and prompts with help from an AI assistant and that Codex wrote all the code. Do not claim that Codex did anything that EVIDENCE.md or the prompt files do not show.
- The CI badge is allowed because .github/workflows/ci.yml exists; remove it if the file does not exist. The release badge is allowed because a v0.1.0 release exists; check RELEASE_NOTES.md and remove it if not.
- The "Future scope" section is ideas only. Keep the wording "not built, not tested" and do not describe any of it as done.

At the end, report: every TODO(user) you left; every claim from my draft that you changed or removed, with the reason; every image you omitted because the file was missing; and the result of checking every relative link.

========================= DRAFT START =========================

# Dashboard Reader

[![CI](https://github.com/shobha-bhagwat/dashboard_reader/actions/workflows/ci.yml/badge.svg)](https://github.com/shobha-bhagwat/dashboard_reader/actions/workflows/ci.yml)
![Latest release](https://img.shields.io/github/v/release/shobha-bhagwat/dashboard_reader)
Built with Codex for the GeeksforGeeks x OpenAI "Build with Codex" challenge, December 2026.

**A screenshot of a dashboard goes in. A page a screen reader can read comes out. Every number is honestly labelled: *read* or *estimated*.**

![Demo: a dashboard screenshot is uploaded and the app shows an accessible reading page, with each value labelled read or estimated, and the first Tab press reveals a skip link](docs/images/demo.gif)

> [!TIP]
> **Judges' 30-second tour:**
> [Evidence pack](docs/CODEX_EVIDENCE_PACK.md) |
> [Every prompt, saved verbatim](evidence/prompts/) |
> [How each of the 8 stages was done with Codex](#built-with-codex-the-8-stages) |
> [Benchmark and honest results](docs/BENCHMARK.md) |
> [Release v0.1.0](https://github.com/shobha-bhagwat/dashboard_reader/releases/tag/v0.1.0) |
> [Run it in 2 minutes](#try-it-in-2-minutes) |
> [Future scope](#future-scope-from-proof-of-concept-to-real-life)

## At a glance

| | |
|---|---|
| **Problem** | Dashboards are pictures. A blind or low-vision person gets a silent rectangle. |
| **What it does** | Reads a dashboard screenshot and writes it as a normal web page: headings, real tables, a plain-language summary. |
| **The honesty rule** | A number is either *read* (printed on the picture, with the exact text kept as proof) or *estimated* (measured from a chart's shape, shown as "about 12"). A number it cannot recover is left out and reported as a warning. |
| **Modes** | Recorded mode (free, no key, replays saved real model responses) and live mode (sends your image to OpenAI). |
| **Built with** | Python, FastAPI, Pydantic, Pillow, the OpenAI Responses API. [VERIFY versions from pyproject.toml] |
| **Quality** | [FILL: test count from the latest passing run; CI runs ruff and pytest on every push] |

## In plain words

Imagine a big poster covered in colourful charts. If you can see it, one look tells you the story. If you are blind, the poster is just a silent rectangle.

Dashboard Reader looks at a picture of that poster and writes the story down, so a screen reader can say it out loud: "Sales were lowest in January and highest in February."

Some numbers are written right on the picture. We copy those exactly and call them **read**. Other numbers we have to work out by measuring a bar, like using a ruler. Those might be a little off, so we call them **estimated**.

We never pretend a guess is a fact.

## Input and output

| What goes in (a synthetic benchmark image) | What comes out (the reading page) |
|---|---|
| ![A synthetic bar chart with no numbers printed on the bars](benchmark/images/estimated_bars.png) | ![The reading page for that chart: a heading, a summary sentence, and a table whose values are labelled estimated](docs/images/result-page.png) |

## What a screen reader hears

[FILL: exact text produced from fixtures/recorded/estimated_bars.json by the repository's summary builder, in a quoted block. Do not write this by hand.]

## Who it is for

People who are blind or have low vision and are sent a dashboard as a screenshot (in an email, a chat, a slide or a PDF), and teams that want a text version of a dashboard picture. Many accessibility approaches for dashboards need access to the dashboard's source or data. This one works on the picture that someone else sent you. This is based on a short prior-art search, see [docs/UNDERSTAND.md](docs/UNDERSTAND.md); it is not an exhaustive survey. [VERIFY]

> [!NOTE]
> This is a proof of concept. It has not been tested with blind or low-vision users. See [Future scope](#future-scope-from-proof-of-concept-to-real-life).

## Try it in 2 minutes

No API key needed. Recorded mode replays saved, real model responses for the benchmark images.

```powershell
git clone https://github.com/shobha-bhagwat/dashboard_reader.git
cd dashboard_reader
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m uvicorn app.main:app
```

Open http://127.0.0.1:8000 and upload one of the images in `benchmark/images/`.

[VERIFY: the commands against AGENTS.md and pyproject.toml. Add macOS and Linux equivalents only if CI or the docs show they work; CI runs on ubuntu-latest.]

### Live mode

Live mode sends your image to OpenAI. Set `DASHBOARD_READER_MODE=live`, `DASHBOARD_READER_MODEL` and `OPENAI_API_KEY` in your environment (and optionally `DASHBOARD_READER_REASONING_EFFORT`). Never put the key in a file. [VERIFY: the full list of settings and where they are documented.]

> [!WARNING]
> Do not upload confidential or personal dashboards in live mode. The image is sent to OpenAI.

## How it works

```mermaid
flowchart TD
    U["User uploads a dashboard screenshot (PNG or JPEG)"] --> V["Validate the image: size, type, file signature, pixel count"]
    V -->|"invalid"| E["Calm error page with a fixed message"]
    V -->|"ok"| M{"Mode?"}
    M -->|"live"| L["OpenAI provider: Responses API, JSON output"]
    M -->|"recorded"| R["Recorded provider: replays saved real responses"]
    L --> S["Strict schema check: read and estimated rules"]
    R --> S
    S -->|"invalid"| RP["One repair attempt: send the problems back to the model"]
    RP --> S2["Check again"]
    S2 -->|"still invalid"| E
    S -->|"valid"| B["Summary builder: sentences written by code, no model-written numbers"]
    S2 -->|"valid"| B
    B --> H["Accessible HTML renderer: landmarks, headings, real tables"]
    H --> O["Reading page: every number labelled read or estimated"]
```

**Text version of the diagram:** the upload is validated first (size, type, file signature, pixel count). A valid image goes to a provider: the live OpenAI provider, or a recorded provider that replays saved responses. The result must pass a strict schema check. If it fails, the model gets one repair attempt. If it still fails, the user sees a calm error page. A valid result goes to a summary builder that writes sentences from the data without any model-written numbers, and then to a renderer that produces an accessible HTML page. [VERIFY against app/]

### The honesty rule

```mermaid
flowchart TD
    N["A number in the dashboard image"] --> Q{"Is the number printed on the image?"}
    Q -->|"yes"| R["Label it read and keep the printed text as evidence"]
    Q -->|"no"| M{"Can it be measured from the chart's shape and axis?"}
    M -->|"yes"| X["Label it estimated, record the method, show it as about N"]
    M -->|"no"| W["Leave it out and add a warning"]
```

**Text version of the diagram:** if a number is printed on the image it is labelled read and the printed text is kept. If it is not printed but can be measured from the chart's shape and axis, it is labelled estimated, the method is recorded and it is shown as "about N". If it cannot be recovered, it is left out and a warning is added.

| Value | Label | Rule |
|---|---|---|
| 1,478 | read | Printed on the image. The exact text is kept as evidence. |
| about 7 | estimated | Measured from a bar's height. A method is recorded and the display says "about". |
| (nothing) | warning | Could not be recovered, so it is left out instead of invented. |

<details>
<summary>The five design ideas</summary>

1. **A strict schema.** Unknown fields are rejected. A number must say whether it was read or estimated.
2. **The honesty rule.** A read number needs the visible text it came from. An estimated number needs a method and must be shown as approximate.
3. **No model-written numbers in the summary.** Sentences are built by code from the validated data.
4. **Recorded fixtures are verbatim live responses.** Hand-written fakes live only in `tests/stubs/` and are never counted in the benchmark.
5. **Untrusted text is escaped, and the page carries a strict Content-Security-Policy.**

[VERIFY each against the code and tests]

</details>

## Built with Codex: the 8 stages

```mermaid
flowchart LR
    A["1 Understand"] --> B["2 Plan"] --> C["3 Build"] --> D["4 Test"] --> E["5 Review"] --> F["6 Document"] --> G["7 Ship"] --> H["8 Automate"]
```

This project went through all eight stages. Codex wrote the code, tests, documentation and CI. I made the decisions, reviewed every change, ran every check, did the manual accessibility tests and merged every pull request. I drafted the plan and the prompts with help from an AI assistant; Codex wrote all the code. Every prompt is saved verbatim in [evidence/prompts/](evidence/prompts/) and the full record is in the [evidence pack](docs/CODEX_EVIDENCE_PACK.md).

| Stage | What I did | How I used Codex | Model and effort | Pull requests | Proof |
|---|---|---|---|---|---|
| 1 Understand | Chose the problem, who it is for, and what "done" means | [FILL from EVIDENCE.md] | [FILL] | #1, #2 [VERIFY] | [docs/UNDERSTAND.md](docs/UNDERSTAND.md) |
| 2 Plan | Approved the task breakdown and the rule of one branch and one pull request per task | [FILL] | [FILL] | #1, #2 [VERIFY] | [PLANS.md](PLANS.md), [AGENTS.md](AGENTS.md) |
| 3 Build | Wrote one prompt per task, reviewed each diff, found bugs Codex missed | [FILL] | [FILL] | #3, #4, #5, #6 [VERIFY] | [EVIDENCE.md](EVIDENCE.md) |
| 4 Test | Ran the live calls locally, did the keyboard and NVDA tests myself, checked the scorer against the data | [FILL] | [FILL] | #7 [VERIFY] | [docs/BENCHMARK.md](docs/BENCHMARK.md) |
| 5 Review | Triaged the findings and chose what to fix | [FILL] | [FILL] | #8 [VERIFY] | [EVIDENCE.md](EVIDENCE.md) |
| 6 Document | Supplied the facts and the structure, checked every claim and every link | [FILL] | [FILL] | [FILL] | this README, [docs/BENCHMARK.md](docs/BENCHMARK.md) |
| 7 Ship | Cut Docker to keep the scope honest, published the release | [FILL] | [FILL] | #10 [VERIFY] | [RELEASE_NOTES.md](RELEASE_NOTES.md) |
| 8 Automate | Checked that the workflow uses no secrets and runs offline | [FILL] | [FILL] | #9 [VERIFY] | [.github/workflows/ci.yml](.github/workflows/ci.yml) |

<details>
<summary>1 Understand: what I did and how I used Codex</summary>

[FILL from EVIDENCE.md and docs/UNDERSTAND.md: the problem, the prior-art search, the choice of project, which Codex model and effort was used, and what the output was.]

</details>

<details>
<summary>2 Plan: what I did and how I used Codex</summary>

[FILL from PLANS.md and EVIDENCE.md: the task breakdown (four build tasks, one branch and one pull request each), the acceptance checks, AGENTS.md rules, and the model and effort used.]

</details>

<details>
<summary>3 Build: what I did and how I used Codex</summary>

[FILL: four build tasks (schema and image validation; summary and renderer; routes and upload page with security headers; live OpenAI provider) plus follow-ups. Include, only if EVIDENCE.md shows them: my review of the upload task found that uploads are spooled to a temporary file (the page wording was made honest), that a fragile request-buffering hack was replaced by a required Content-Length header and an early size limit, a default error response that bypassed the calm error page, and a stylesheet link with a doubled quote. Live testing showed the model writing bare strings where objects were required, and omitting every estimated chart value; each was fixed with Codex and measured.]

</details>

<details>
<summary>4 Test: what I did and how I used Codex</summary>

[FILL: the automated tests, the three-image synthetic benchmark, the four live runs, the three scorer bugs I found by comparing the recorded response with the truth file, and my keyboard and NVDA tests (Chrome and NVDA versions from EVIDENCE.md).]

</details>

<details>
<summary>5 Review: what I did and how I used Codex</summary>

[FILL: Codex review of the whole repository, report only, at the effort recorded in evidence/prompts/. Three findings: prompt injection (documented as a limitation, not fixed), the fixture recorder (fixed), framework error pages (fixed). The review did not run an accessibility audit or a dependency audit.]

</details>

<details>
<summary>6 Document: what I did and how I used Codex</summary>

[FILL: the benchmark document with its run history, the evidence pack builder with its secret scan, this README (written by Codex from my draft after it checked every claim against the repository), and the demo GIF and screenshots, which I recorded myself with ScreenToGif and the Windows snipping tool using only benchmark images.]

</details>

<details>
<summary>7 Ship: what I did and how I used Codex</summary>

[FILL: release v0.1.0 and RELEASE_NOTES.md. A Docker image was cut and was never built.]

</details>

<details>
<summary>8 Automate: what I did and how I used Codex</summary>

[FILL: the GitHub Actions workflow that runs ruff and pytest offline on every push and pull request, uses no secrets, and was green on its first run.]

</details>

### How I chose the model and the effort

[FILL from evidence/prompts/: a short table of task type, model and effort, for example heavier build and planning tasks on 6 Luna at MEDIUM, HIGH or EXTRA HIGH, and small mechanical tasks such as documentation capture, CI and the release notes on 5.6 Luna at LIGHT. Note that the review ran at MEDIUM.]

### Codex capabilities used, and not used

| Used | Where |
|---|---|
| AGENTS.md rules | [FILL] |
| PLANS.md task plan | [FILL] |
| One branch and one pull request per task | pull requests #1 to #10 [VERIFY] |
| Codex review of the whole repository | [FILL] |
| Different models and effort levels by task | [FILL] |
| GitHub Actions | [.github/workflows/ci.yml](.github/workflows/ci.yml) |

Not used: scheduled tasks, skills and pull-request review comments with @codex. [VERIFY against EVIDENCE.md]

### What went wrong, and what I learned

- Codex's first test of the upload route skipped some accessibility checks; I caught it and it was fixed. [VERIFY]
- The live model wrote bare strings where objects were required and left out every estimated chart value. The fix was a schema-generated worked example in the prompt, optional fields and one repair attempt. [VERIFY]
- A request that took about 297 seconds became about 87 seconds after the prompt asked for fewer, shorter estimated points. [VERIFY from EVIDENCE.md]
- My benchmark scorer had three matching bugs that made correct model output score 0 out of 4 and 0 out of 8. I found each one by comparing a recorded response with the truth file. [VERIFY]
- The image with an injected instruction in its footer made the model fail validation in three of four live runs. [VERIFY from docs/BENCHMARK.md]

## Results, with honest limits

[FILL: copy from docs/BENCHMARK.md and benchmark/results.json. The metric table for the three synthetic dashboards, the four live runs (A to D) and the scorer versions, the replay results, the line "N of M images produced no valid document", and the statement that printed_bars failed schema validation in three of four live runs. Do not round or improve any number.]

- Manual live runs on one sample dashboard: [FILL from EVIDENCE.md: 2 of 4 valid before the prompt and schema fixes; 16 of 16 after at default effort; 4 of 4 at low effort]. This is one image, not an accuracy claim.
- A request takes from about 10 seconds to a few minutes depending on the dashboard and the reasoning effort. [VERIFY from EVIDENCE.md]

## Safety and privacy

- The API key is read from an environment variable only. It is never logged or committed.
- The app does not keep the image after the request. The web framework may use a temporary file while it processes an upload.
- Uploads are limited by size, pixel count and type, and the request must declare its length. [VERIFY limits in app/config.py]
- Text found inside an image is treated as data, never as instructions. Output is escaped and served with a strict Content-Security-Policy and other security headers.
- Only synthetic dashboards are in this repository.
- The recorder script only accepts the benchmark images, so a real dashboard cannot be saved into the repository by accident.

## Accessibility testing

I did keyboard-only and NVDA passes by hand on the upload page, an error page and a result page, using Chrome and NVDA. [FILL from EVIDENCE.md: exact versions, what was re-checked after the stylesheet fix, and what was not checked.] No automated accessibility audit was run, and no blind or low-vision user has tested it yet.

## Known limitations

- The first live call fails validation about half the time on the sample dashboard; the repair attempt rescues it. [VERIFY]
- Prompt injection is mitigated (strict schema, escaped output, summary written by code) but not eliminated. Injected text in an image could still sway the model's values, and the app cannot check that.
- Some chart values are omitted when the model cannot measure them. The pie chart value column header says "axis title not visible" because a pie has no axis. Series without a visible name are shown as "Series 1 (no visible name)". [VERIFY]
- A plain-string label from the model is accepted and treated as read text. [VERIFY]
- Only PNG and JPEG, one dashboard per upload.
- A known deprecation warning from Starlette and AnyIO appears in the tests. Dependency versions have not been audited. [VERIFY]

## Future scope: from proof of concept to real life

> [!IMPORTANT]
> Everything in this section is an idea. None of it is built or tested.

A real person will not screenshot every tab of a big dashboard by hand. The proof of concept shows that the honest read-and-estimate approach works on one image. Making it useful in daily work needs five steps.

| Step | The problem | The idea |
|---|---|---|
| **1. Prefer real data over pixels** | A picture is the weakest input. Most BI tools can export or expose the data behind a chart. | Use the dashboard's own export, API or embedded data when it exists. Keep Dashboard Reader as the fallback for dashboards that only exist as pictures: an email, a chat message, a slide or a PDF. |
| **2. Handle big, multi-tab dashboards** | One screenshot covers one screen. | A browser extension that captures each tab or page and builds one document with an outline and a table of contents. Page-by-page upload for PDFs and slide decks. |
| **3. Fit the daily workflow** | Nobody wants to save a file and open a web page every time. | A global keyboard shortcut that captures the active window and reads the result. An add-on for a screen reader such as NVDA. A share action on phones ("share to Dashboard Reader"). Start on Windows, where most screen-reader users are. Installation through a single signed installer or one command. |
| **4. Let people ask questions** | A summary is not always what you need. | Ask "which region is highest?" and get an answer that carries the same read or estimated label. Export the data tables as CSV. |
| **5. Earn trust** | Sending a confidential dashboard to a cloud model is not acceptable for many companies. A proof of concept has no real-user evidence. | A self-hosted or on-device model option. A larger benchmark of realistic dashboards. Research with blind and low-vision users. A full accessibility audit and testing with more screen readers (JAWS, VoiceOver). Show key numbers first and the charts as they arrive, to cut waiting time. |

## Status

[FILL from the repository at the time of writing: what is finished (upload page, live and recorded providers, strict schema, summary builder, accessible renderer, tests, benchmark, review, CI, release v0.1.0) and what is not done (Docker image, hosted URL, user research). The v0.1.0 release is the build I submitted; later commits improve the README and the evidence pack.]

## Repository map

[FILL: a short tree of the real top-level folders and files with one line each: app/, tests/, benchmark/, fixtures/, scripts/, docs/, evidence/, .github/, AGENTS.md, PLANS.md, EVIDENCE.md, RELEASE_NOTES.md.]

## Licence

[TODO(user): add a licence file and name it here, or state that no licence has been chosen.]

========================= DRAFT END =========================

~~~
