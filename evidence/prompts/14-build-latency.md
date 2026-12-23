# Build: Prompt to improve latency

- Date sent: 23 Dec 2026
- Model / effort: 6 Luna / MEDIUM
- 
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Performance task. Live extraction takes up to about 300 seconds on a chart-heavy dashboard
after the estimation prompt was added; it used to take 47 to 70 seconds. Do not commit.
Make no live calls. Never read, print or log OPENAI_API_KEY, response content or image data.

PART 1: measure. In app/providers/openai_provider.py, extend the existing provider log line
with token counts taken from the response usage object: input_tokens, output_tokens and
reasoning_tokens if present. Log numbers only. If a field is missing, log it as "n/a".
Never log text. Add a test with a stub response object that checks the log line has the
counts and contains no response text.

PART 2: reduce output size. In app/providers/prompts.py, add these rules to the estimation
section, without removing any provenance rule:
- Estimate at most 12 points per series. If a chart has more, estimate only the labelled
  or tick-aligned ones and say so in one warning.
- For pie and donut charts, estimate each slice share once, and do not repeat the data.
- Keep every method, evidence and warning string to one short sentence.
- If a value cannot be estimated from the geometry with reasonable care, omit it and
  report it in warnings, as before. Do not pad the output.
Update the worked example so it follows these rules. Make sure existing tests that check
the prompt still pass. Do not change the schema, the timeout, max_output_tokens or the
reasoning effort.

Run pytest, ruff check and ruff format --check and report the exact results. List every
file you changed and what you did not do.
~~~
