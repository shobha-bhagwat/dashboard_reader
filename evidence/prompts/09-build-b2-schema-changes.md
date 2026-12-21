# Prompt 09: Build B2 schema fixes

- Date sent: 21 Dec 2026
- Model / effort: 6 Luna / MEDIUM

## Message 1 (first fix)

~~~text
FOR THIS TASK: I am using model 6 Luna at effort Medium, because these are precisely specified fixes with tests. Record this exactly as a "B2 follow-up 2" entry in EVIDENCE.md; do not change any existing
recorded values.

Changes to app/rendering/dashboard_page.py and tests:
1. Give every section heading the id its aria-labelledby points to
   (summary-heading, filters-heading, kpis-heading, charts-heading,
   warnings-heading).
2. The dashboard title must render as the single h1; other headings follow
   without skipped levels.
3. Prefix ids: kpi-<id>, chart-<id>; keep the fixed anchors (main, filters)
   from colliding. Make summary links point at the prefixed ids.
4. For a read value with value None, show its display text and its
   provenance (read) instead of "Unavailable".
5. Render the summary list, filters, KPI table, charts and warnings only
   when they have content.
6. Summary link text should be the target's label (KPI label or chart title),
   not the raw id.
7. Type _chart with the Chart model.
Add tests: every aria-labelledby target exists and is non-empty; exactly one
h1; no empty tables or lists; no duplicate ids even when a KPI and a chart
share an identifier. Run pytest, ruff check . and ruff format --check . in
the existing .venv and show real output. Do not commit; summarise and wait.
~~~

## Message 2 (follow-up)

~~~text
FOR THIS TASK: I am using model 5.6 Luna at effort LIGHT, because these are small, precisely specified code changes with tests. Record this exactly as a "B2 follow-up" entry in EVIDENCE.md. Do not change
any existing recorded values.

Changes to app/services/summary.py and its tests, plus the renderer's warnings heading for item 3, and item 5 below:
1. KPI sentences must still appear when a read value has value None but a
   display string: use the display and "(read)". Highest/lowest sentences
   still require all point values to be present.
2. Replace the "ranges from ... to ..." wording with: "<series>: lowest
   <value> at <x>; highest <value> at <x>." If any point in the series is
   estimated, append " Lowest and highest are based partly on estimated
   values."
3. Do not echo warning text in the summary. Replace it with: "The extraction
   reported <N> warning(s); see the Warnings section." The renderer keeps
   showing the full warning text, escaped, under a heading that marks it as
   unverified model notes.
4. Replace the hasattr(...) check with isinstance(..., TextObservation).
Add or update tests for each change. Run pytest, ruff check . and ruff format
--check . in the existing .venv and show real output. Do not commit;
summarise and wait.
5. In app/rendering/dashboard_page.py, remove the duplicated identical branch in _observation (the two return statements are the same).

Also add this under a "Decisions" bullet in the B2 entry: "Filters have no
schema identifiers, so summary links to filters use a fixed 'filters' anchor.
KPI and chart links use prefixed IDs derived from validated identifiers.
Proposed by Codex, accepted by the user."
~~~



## Message 3 (Recording tests)

~~~text

Manual accessibility check (done by me, not by Codex)

Page checked: out/stub_dashboard.html, produced by scripts/render_stub.py from the
hand-written stub in tests/stubs/. It is not a real dashboard.
Browser: Chrome, Version 159.0.8154.108.

Keyboard-only pass (mouse not used, except one click on the empty page background to
start). Results:
- The "Skip to main content" link was the first Tab stop and was clearly visible.
- Pressing Enter on it moved focus into the main content. The next Tab landed on the
  first summary link.
- Tabbing through the page, every link showed a clear focus outline and the order
  followed the page from top to bottom.
- Pressing Enter on a summary link jumped to the matching KPI row or chart section.
- Shift+Tab moved backwards through the same stops. I never got stuck.

NVDA pass. NVDA version: 2026.3.2. Results:
- Pressing 1 jumped to the main heading.
- Pressing H moved through the headings in page order.
- Pressing D moved between landmarks, and named regions such as "Summary" were announced.
- Pressing T jumped to tables. Arrow keys inside a table announced column and row
  headers, and estimated values were announced as "estimated".

Problems found: none.
Not checked: other screen readers (JAWS, VoiceOver), other browsers, mobile,
high-contrast mode, zoom and text resizing, and any real (non-stub) dashboard.

~~~

