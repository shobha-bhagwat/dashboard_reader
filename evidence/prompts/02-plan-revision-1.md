# Prompt 02: Plan revision 1

- Date sent: 19 Dec 2026
- Model / effort: GPT-6 Luna / EXTRA HIGH

## Message 1 

~~~text
Revise PLANS.md; do not write code. Changes:
1. Make bbox optional; confidence only on numeric values; add a
   retry/repair step for schema-invalid model output; evaluate OpenAI
   structured outputs.
2. Add benchmarks/ and scripts/ to the layout: synthetic dashboard generator,
   ground-truth JSON, scorer. Define thresholds: >=95% exact match on printed
   numbers, chart values within 5% of axis range, <5% estimates mislabelled
   "read". Live runs are manual; results go in docs/BENCHMARK.md; CI replays
   recorded responses only.
3. Ship stage: choose runnable release (Docker + run instructions) as the
   baseline; live URL optional with rate limit and bring-your-own-key.
4. Generate number-bearing summary sentences deterministically from validated
   data; the model supplies no numbers in prose.
5. Add to risks: the "read" label cannot be independently verified; list an
   optional OCR cross-check as a stretch.
6. Add structural accessibility tests (heading order, landmarks, table
   headers) to the Test stage.
Update EVIDENCE.md with this revision. Show me a diff summary and wait.
~~~
