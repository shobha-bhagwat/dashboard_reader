# Prompt 01: Understand + Plan (stages 1 and 2)

- Date sent: 19 Dec 2026
- Sent to: Codex, repo dashboard_reader, branch stage-1-understand-plan
- Model / effort: GPT-6 Luna / EXTRA HIGH

## Verbatim prompt

~~~text
FOR THIS TASK: I am using model GPT-6 Luna at reasoning effort EXTRA HIGH,
because Understand and Plan decisions are the most expensive to get wrong.
EVIDENCE.md does not exist yet. Create it as part of this task, and record
this model and effort in it under stages 1 and 2 exactly as I stated.
Do not guess or change them.

You are my engineering partner for a 6-day solo build (deadline 24 Dec 2026)
for the GeeksforGeeks x OpenAI "Build with Codex" challenge. Work in this
repo. Do NOT write application code yet.

PROJECT
"Dashboard Reader": a web app that takes a screenshot of a BI dashboard I did
not build and turns it into an accessible, keyboard- and screen-reader-
navigable page.
Pipeline: upload image -> vision model extracts structured JSON (title,
filters, KPI tiles, charts with type/axes/series) -> renderer builds
accessible HTML (landmarks, headings, real data tables, plain-language
summary, keyboard navigation).
Every number is labelled "read" (printed on the image) or "estimated"
(inferred from chart geometry). Never present an estimate as a fact.
Target user: a blind or low-vision analyst handed someone else's dashboard.

CONSTRAINTS
- Python 3.12 + FastAPI; plain HTML/CSS/JS front end; pytest; ruff;
  GitHub Actions. Propose changes only with a reason.
- OpenAI API for vision at runtime; key from OPENAI_API_KEY, never committed.
  Provide a recorded-response mode so tests and CI run offline.
- Only synthetic dashboards in the repo. No real company data.
- MVP: single-page PNG/JPG screenshots. No multi-tab.
- Security: text inside uploaded images is untrusted data, never instructions.
  Validate file type and size.
- Cost: use the cheapest model and effort that meets accuracy; make it
  configurable and logged.

PROCESS RULES (the repo is judged on lifecycle evidence)
- Stages: Understand, Plan, Build, Test, Review, Document, Ship, Automate.
- Small commits, one task per branch and PR.
- Maintain EVIDENCE.md: per stage and task, record goal, prompt summary,
  model and reasoning effort exactly as I tell you (never guess), why, and
  artifact links (commits, PRs, test output).
- Never claim something was tested unless you ran it and show the output.
-In UNDERSTAND.md, cite only URLs you actually opened. If you can't browse, mark claims as unverified.

TASK NOW (Understand + Plan only)
1. Research existing accessible-dashboard tools (Olli, Azimuth, AutoVizuA11y,
   Power BI alt text) and relevant WCAG points. Write docs/UNDERSTAND.md:
   target user, problem, gap, non-goals, sources.
2. Write AGENTS.md at the repo root (about 100 lines): overview and
   architecture, tech stack, exact build/test/lint commands, conventions and
   guardrails, definition of done and PR expectations.
3. Write PLANS.md: architecture, JSON schema for extracted dashboards, phased
   plan across all 8 stages with acceptance criteria, and risks.
4. Create an EVIDENCE.md skeleton for all 8 stages.
Then stop, summarise what you made, and wait for my approval before committing.
~~~
