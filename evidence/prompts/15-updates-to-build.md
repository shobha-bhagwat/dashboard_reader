# Prompt 15: Multiple updates to Build due to test failures

- Date sent: 23 Dec 2026
- Model / effort: 6 Luna / MEDIUM

## Prompt 1: Fix for printed_bars
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Test-stage fix in benchmark/score.py. Do not commit. Make no live calls. Never read, print
or log OPENAI_API_KEY, response content or image data.

BUG: for benchmark image printed_bars, benchmark/truth/printed_bars.json lists four printed
values (category North 42, South 68, East 55, West 83) with label "Sales". The recorded
response in fixtures/recorded/printed_bars.json has exactly those four values, each with
status read and matching evidence, but in a series with no name (Series.name is optional and
the image prints no series name). The scorer reports exact=0/4. First find the cause and
tell me what it is. I expect the scorer is matching the truth label against the series
name.

FIX: match truth values to document values by chart and category (the x label text,
compared case-insensitively with whitespace trimmed). Use the truth label only to
disambiguate when one category appears in more than one series. Do not change the numeric
tolerance, the 5% estimate tolerance, the status rules or the mislabeled-read rule. Do not
edit anything under fixtures/, benchmark/images/ or benchmark/truth/.
Add tests using tests/stubs/ documents for: an unnamed series matches by category; a named
series still matches; a wrong value fails; an unknown category fails; a read value
labelled estimated counts as mislabeled. Also make results.json record, for each image,
a list of per-value checks (truth key, document value, status, pass or fail, no free text).

Then run benchmark/run_replay.py (replay only) and report the output. Run pytest, ruff check
and ruff format --check and report exact results. Update docs/BENCHMARK.md to say that
scorer v1 had this matching bug, that the v1 results are in benchmark/results_scorer_v1.json,
and that v2 re-scores the same recorded responses. Do not remove or alter the v1 numbers.
List every file changed and what you did not do.
~~~

## Prompt 2: Fix for kpi_tiles
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Test-stage fix and documentation. Do not commit. Make no live calls. Never read, print or log
OPENAI_API_KEY, response content or image data.

BUG: after the scorer v2 change, kpi_tiles went from exact 4/8 (v1) to 0/8 on the same
recorded fixture. KPI values have no chart category, so they should still be matched by
KPI name, as before. Find the cause, tell me what it is, and fix it without changing the
tolerance, the 5% estimate tolerance or the status rules. Do not edit fixtures/,
benchmark/images/ or benchmark/truth/. Add a test with a tests/stubs/ document showing that
KPI values match by name and chart values match by chart and category. Then run
benchmark/run_replay.py (replay only) and report the output.

DOCS: in docs/BENCHMARK.md add a "Run history" section with these facts, exactly, and do
not change any number:
- Run A (first live run, scorer v1): estimated_bars estimated<=5% 0%, kpi_tiles exact 4/8,
  printed_bars schema failure.
- Run B (live, scorer v1 matching): estimated_bars estimated<=5% 0/4, kpi_tiles exact 4/8,
  printed_bars valid document but exact 0/4 because of the scorer matching bug (the recorded
  response contains the four correct values). 0 of 3 images invalid.
- Run C (live, scorer v2 before the KPI fix): estimated_bars estimated<=5% 4/4, kpi_tiles
  exact 0/8 (this was the KPI matching bug), printed_bars schema failure. 1 of 3 images
  invalid.
- Replay results come from the saved fixtures. Read benchmark/run_live.py and state exactly
  what happens to a fixture when a live run fails validation; the printed_bars fixture
  is from run B for that reason, if that is what the code does.
- printed_bars produced a schema failure in 2 of its 3 live runs. Say this as a finding.
- benchmark/results_scorer_v1.json: I have checked it, and it holds the scorer v1 results for
  run B only (printed_bars exact 0/4). It does not hold runs A or C. Say exactly that in the
  doc. Do not edit that file.

Run pytest, ruff check and ruff format --check and report the exact results. List every file
changed and what you did not do.
~~~

## Prompt 3: Follow-up fix for kpi_tiles
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Test-stage fix and documentation. Do not commit. Make no live calls. Never read, print or log
OPENAI_API_KEY, response content or image data.

BUG: kpi_tiles still scores exact 0/8 on replay. I inspected the data. The truth file
benchmark/truth/kpi_tiles.json has 8 printed items, each with label, category (value or
change), a string value (for example "$12,450" and "+8%") and a display string. The recorded
response in fixtures/recorded/kpi_tiles.json has matching KPI entries: label text
"Revenue" with display "$12,450", and a second entry with label "Revenue" and display "+8%"
(id revenue_change), and so on, all with status read and matching evidence. So the model
output looks right. Two scorer problems are likely: truth values are strings while the
response values are numbers, and two KPIs share one label. First find the cause and tell me
what it is. Then fix it: match KPI items by normalized label plus normalized display text
(the printed text), not by the numeric value or the category. Do not change the tolerance
for chart values, the 5% estimate tolerance, the status rules or the mislabeled-read rule.
Do not edit fixtures/, benchmark/images/ or benchmark/truth/. Add stub-based tests: two KPIs
with the same label and different display text each match their own truth item; a KPI with
the wrong display text fails; a KPI with the right text but status estimated counts as
mislabeled. Then run benchmark/run_replay.py (replay only) and report the output.

DOCS: in docs/BENCHMARK.md, add to "Run history":
- Run D (live, after the first KPI matching fix): estimated_bars estimated<=5% 4/4,
  kpi_tiles exact 0/8, printed_bars schema failure. 1 of 3 images invalid.
- printed_bars produced a schema failure in 3 of its 4 live runs (A, C and D). Update the
  finding that currently says 2 of 3.
- Explain that kpi_tiles 0/8 in runs C and D, and the 0/8 after the first fix, were scorer
  matching bugs: the recorded response contains the printed KPI values and change figures.
  Give the corrected scorer result from this replay. Keep every earlier number as it was.
- Replace any statement that KPI change figures are not extracted with what the recorded
  response actually shows for this image.

Run pytest, ruff check and ruff format --check and report the exact results. List every file
changed and what you did not do.
~~~

