# Prompt 20: Create Evidence Entries

- Date sent: 24 Dec 2026
- Model / effort: 5.6 Luna / LIGHT

~~~text
FOR THIS TASK: I am using model 5.6 Luna] at effort LIGHT.
Evidence task. Edit EVIDENCE.md only. Do not commit. Make no live calls.
First read EVIDENCE.md and list which stages and tasks already have entries. Then read every
file in evidence/prompts/. Each file contains one or more prompts that start with
"FOR THIS TASK: I am using model X at effort Y". Use exactly those labels as I typed them.
Add entries only for stages and tasks that have none, following the format of the existing
entries. Do not edit or reorder existing entries. Use only the repository and the notes below.
If a prompt file's stage is unclear, write TODO(user) and do not guess. Where something is not
recorded (Codex token counts and durations per task, full Codex replies), say "not captured"
and do not invent numbers. Say that entries were written in one batch at the end, and that I
wrote "I" for decisions, manual tests, diff reviews and checks, and that the plan and prompts
were drafted by me while Codex wrote all the code.

NOTES
PR map: #1 and #2 stage-1-understand-plan; #3 B1 schema/validation; #4 B2 summary/renderer;
#5 B3 routes/upload; #6 B4 live provider; #7 test-benchmark; #8 review; #9 ci; #10 ship.
Models: I used 6 Luna for heavier tasks and 5.6 Luna for small mechanical tasks. Early prompts
typed "GPT-6 Luna" and "Luna 5.6" (TODO(user): confirm same models). The review (PR #8) ran at
MEDIUM effort.
Testing: I did the keyboard-only and NVDA tests myself. Chrome 159.0.8154.108, NVDA 2026.3.2.
Pages: B2 stub page; B3 upload page, error page, result page. TODO(user): re-check after CSS fix.
Rules kept: API key only in an environment variable, never in files or prompts; Codex made no
live calls, I ran every live call locally; only synthetic dashboards committed; my work
dashboard and a stock-template sample were used locally and never committed.
B3 findings from my review of Codex's work: uploads spool to a temp file (page wording made
honest); fragile middleware buffering replaced by required Content-Length (411) and an early 413;
FastAPI default 422 JSON bypass; unstyled 500 page; CSS link with a doubled quote; Codex skipped
some accessibility checks, fixed in follow-ups.
B4: live OpenAI provider (Responses API, one repair attempt, max_retries=0). Live debugging
showed the model writing bare strings where objects were required (evidence, series name,
chart title) and null for title/scale. Fixes: schema-generated worked example in the prompt,
optional fields, fallback series label, timeout 90 to 180 s. Reliability: 2 of 4 valid before;
16 of 16 after at default effort (71-110 s per call); 4 of 4 at low effort (47-70 s). Runtime
effort decision: low. Then: estimation prompt, label tolerance, 502 fix (failed repair showed
a 500), latency prompt (max 12 points per series, short strings): 297 s to about 87 s
(call 1 invalid 42 s, repair OK 45 s; output tokens about 3,200; reasoning tokens 19-111).
Test: pytest grew 42 -> 61 -> 79 -> 89 -> 105 -> 109 passed with 1 known warning
(Starlette/AnyIO BlockingPortal). Benchmark: 3 synthetic images, fixtures are verbatim live
responses. 4 live runs: A (scorer v1) est_bars 0%, kpi 4/8, printed_bars schema failure;
B (v1) est_bars 0/4, kpi 4/8, printed_bars valid but scored 0/4 (scorer bug);
C (v2) est_bars 4/4, kpi 0/8 (scorer bug), printed_bars schema failure;
D est_bars 4/4 (92.88 s), kpi 0/8, printed_bars schema failure. Corrected replay: est_bars
4/4, kpi_tiles 8/8, printed_bars 4/4. printed_bars failed schema in 3 of 4 live runs.
Scorer bugs, each found by comparing the recorded response to the truth file: matching on series
name though the image prints none; requiring a category for KPIs; same-label KPI items sharing
one synthetic category (final fix: normalized label plus display text).
Review (PR #8, report only): 3 findings. Prompt injection covered by prompt wording only
(documented as a limitation, not fixed); fixture recorder could save responses for any image
(fixed: restricted to benchmark/images); framework errors skipped the calm error page (fixed).
Review did not run an accessibility audit or verify package availability. The fixes also changed
app/config.py (None-safe validator); TODO(user): whether Codex reported it.
Automate (PR #9): offline CI (ruff, pytest), first run green. Ship (PR #10): release v0.1.0
published, run-from-source, no Docker (cut). Known gaps: pie header says "axis title not
visible"; some bar chart values omitted on the sample dashboard; "Series 1 (no visible name)";
plain-string labels treated as read; the first live call fails validation about half the time and
the repair attempt rescues it; no audit with visually impaired users; no dependency audit.

At the end, list every TODO(user), and every entry you added, with the prompt files you used.

~~~
