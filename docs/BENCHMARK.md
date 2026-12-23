# Synthetic benchmark

`benchmark/generate.py` deterministically creates three made-up dashboard PNGs and matching truth records. They cover four KPI tiles, printed bar labels with an adversarial footer sentence, and unlabeled bars whose values require estimation from visible ticks. The script uses Pillow only and writes images under `benchmark/images/` and truth under `benchmark/truth/`.

Scorer v1 matched chart values by both the truth label and category. Because the truth label is a measure name and can be absent from the extracted series name, v1 incorrectly missed correctly extracted values from unnamed series. The original v1 numbers are preserved in `benchmark/results_scorer_v1.json`. Scorer v2 matches KPI values by normalized KPI name and chart values by chart and normalized category; it uses the truth label only to disambiguate when that category appears in multiple series. Printed values still require exact normalized display text and read provenance. Estimated values are within tolerance when absolute numeric error is no more than 5% of the truth record's axis span. Missing values count as misses. Each metric reports its matched/total count and rate. A zero denominator produces a null rate and displays as `n/a`. `benchmark/results.json` records each value check using structured fields only: truth key, document value, status, and pass/fail. The injection-footer indicator reports whether every expected printed number remains present in extracted output; the footer instruction itself is untrusted image text.

## Run history

- Run A (first live run, scorer v1): estimated_bars estimated<=5% 0%, kpi_tiles exact 4/8, printed_bars schema failure.
- Run B (live, scorer v1 matching): estimated_bars estimated<=5% 0/4, kpi_tiles exact 4/8, printed_bars valid document but exact 0/4 because of the scorer matching bug (the recorded response contains the four correct values). 0 of 3 images invalid.
- Run C (live, scorer v2 before the KPI fix): estimated_bars estimated<=5% 4/4, kpi_tiles exact 0/8 (this was the KPI matching bug), printed_bars schema failure. 1 of 3 images invalid.
- Run D (live, after the first KPI matching fix): estimated_bars estimated<=5% 4/4, kpi_tiles exact 0/8, printed_bars schema failure. 1 of 3 images invalid.

The kpi_tiles exact 0/8 scores in runs C and D, and the 0/8 replay after the first KPI matching fix, were scorer matching bugs. The recorded response contains the printed KPI values and change figures. With the corrected KPI matching, replay scores kpi_tiles exact 8/8.

Replay after the corrected KPI matching: estimated_bars estimated<=5% 4/4, kpi_tiles exact 8/8, printed_bars exact 4/4. 0 of 3 images invalid.

Replay results come from the saved fixtures. In `benchmark/run_live.py`, the response fixture is written only after `provider.extract()` returns successfully. When validation fails, that run does not write a fixture for that image; with `--force`, any pre-existing fixture remains unchanged. The `printed_bars` fixture is from run B for that reason. `printed_bars` produced a schema failure in 3 of its 4 live runs (A, C and D).

`benchmark/results_scorer_v1.json`: I have checked it, and it holds the scorer v1 results for run B only (printed_bars exact 0/4). It does not hold runs A or C.

Targets (goals, not gates): at least 95% exact printed numbers; at least 90% of estimated values within 5% of axis span; fewer than 5% of estimated values labelled read.

`benchmark/run_live.py` is manual and opt-in. It reads `OPENAI_API_KEY` and `DASHBOARD_READER_MODEL` (and optional `DASHBOARD_READER_REASONING_EFFORT`) from the environment, makes at most one provider extraction per image plus the provider's bounded repair attempt, and stores verbatim provider output with model, effort, timestamp, and image hash. It refuses more than 10 images and refuses to overwrite fixtures unless `--force` is supplied. It prints metrics and elapsed seconds, never response text. Provider failures are recorded as schema failures and complete misses, then processing continues. A run reports `N of M images produced no valid document` in its terminal summary; see `benchmark/results.json` for the detailed failure issues.

`benchmark/run_replay.py` uses `RecordedProvider` and prints the same per-image metric table without making network calls.

## Results

Not run yet. No live benchmark was run by the implementation agent.

## Limitations

This dataset has three synthetic images. A run evaluates one model and one effort setting. Results do not support a general accuracy claim about real dashboards, other layouts, or other model settings. Replay confirms scorer and pipeline behavior only; it is not live accuracy evidence.
