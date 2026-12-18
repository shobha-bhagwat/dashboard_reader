# Prompt 03: Plan final revision

- Date sent: 19 Dec 2026
- Model / effort: GPT-6 Luna / EXTRA HIGH

## Message 

~~~text
Final revision of PLANS.md; do not write code. Changes:
1. Recorded fixtures must be real model responses captured from a live
   benchmark run, not hand-written. State that CI replay validates the
   pipeline and scorer, and the manual live run is the accuracy evidence.
2. Change benchmark "gates" to targets: >=95% exact printed numbers; >=90% of
   estimated chart values within 5% of axis span; <5% estimated labelled
   "read". Require honest reporting of actual results even if missed.
3. Add a "Codex usage map": which Codex features (Plan mode, /review, parallel
   tasks/branches, codex exec for local repeatable checks) are used at each of
   the 8 stages, and what artifact proves it in EVIDENCE.md.
4. Add a day-by-day schedule 19-24 Dec with a buffer day, and an ordered cut
   list (second-model comparison, then Structured Outputs evaluation, then
   hosted URL).
5. Add acceptance criteria for the upload page: labelled form controls,
   keyboard operation, and aria-live announcements for loading, success and
   error states.
6. Add a live benchmark cost cap: ~20-30 synthetic dashboards, at most two
   model/effort settings.
Update EVIDENCE.md for this revision. Show a diff summary and wait.
~~~
