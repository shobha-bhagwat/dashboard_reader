# Prompt 08: Build B2

- Date sent: 21 Dec 2026
- Model / effort: 6 Luna / MEDIUM

~~~text

FOR THIS TASK: I am using model 6 Luna at effort Medium, because the requirements are detailed and the work is well specified. Record this exactly in EVIDENCE.md under stage 3 (Build) as a new
B2 entry. Do not change any existing recorded values. For "Codex features
used", write only what you actually used.

Read AGENTS.md and PLANS.md first. Implement ONLY this phase, then stop:
Phase B2: deterministic summary builder and accessible renderer. No routes,
upload page, providers or network code.

1. Schema hardening (app/schemas/dashboard.py): constrain Identifier to a
   safe pattern (lowercase letters, digits, hyphen, underscore; starts
   alphanumeric; max 100) with tests. The renderer must still escape
   everything.

2. app/services/summary.py: build_summary(document) returns a list of
   sentences, deterministic, from validated data only. Each sentence records
   the source element ids it came from. Rules: no model-written prose; every
   number shown uses the observation's own display string and is followed by
   its provenance word "(read)" or "(estimated)"; a sentence derived from any
   estimated value is labelled estimated; skip a sentence if a needed value
   is missing (value None) rather than guessing. Cover: KPIs; filters; per
   chart: title, chart type, axis labels and units, and the highest and
   lowest point per series when all point values are present. Add a warnings
   line when warnings exist.

3. app/rendering/dashboard_page.py: render_dashboard(document,
   css_href="/static/app.css") returns a complete HTML string, standard
   library only (html.escape; no Jinja). Requirements: html lang="en"; title
   from the dashboard title; skip link to main; header, one main, section
   landmarks with labelled headings; exactly one h1 and no skipped heading
   levels; summary as a list whose items link to the source elements;
   filters; KPI table; per chart a section with a real table (caption, th
   with scope, row headers) listing each point with its value and a visible
   text provenance label (read/estimated) in its own column, never colour
   alone; a warnings section when present. Escape every model-derived string,
   including values placed in attributes. Never emit model-produced HTML.
   Element ids derive only from validated identifiers.

4. app/static/app.css: minimal and readable; visible :focus-visible
   indicators; skip link visible on focus; sufficient contrast; responsive
   tables; no information conveyed by colour alone.

5. Tests. Clearly labelled fake documents in tests/stubs/ (file names start
   with stub_, plus tests/stubs/README.md stating they are hand-written
   fakes, not model responses, never to be used as recorded fixtures or
   counted in benchmarks). tests/test_summary.py, tests/test_rendering.py and
   tests/test_accessibility_structure.py using the standard-library HTML
   parser: heading order, single h1, one main, lang, title, tables have
   caption and scoped headers, all element ids unique, every in-page link
   target exists. Also tests that a document containing script tags,
   attribute-breaking quotes and prompt-injection text such as "ignore
   previous instructions" renders as escaped inert text; that every
   estimated number shows "estimated" in both the summary and the table; and
   that missing values are never invented.

6. scripts/render_stub.py: renders a stub to out/stub_dashboard.html and
   copies app.css to out/app.css, using css_href="app.css", so the file
   opens correctly from disk for manual checks. Add out/ to .gitignore.

Constraints: standard library plus existing dependencies only. Lines under
100 characters. Use the existing .venv; no network needed. Run the AGENTS.md
commands (pytest, ruff check, ruff format --check) and show real output; do
not claim anything passed that you did not run. Work on the current branch.
Do not commit; summarise, list any ambiguities you resolved, then wait.

~~~
