# Prompt 04: Small Edits

- Date sent: 19 Dec 2026
- Model / effort: GPT-5.6 Luna / LIGHT

## Message 1 (original prompt)

~~~text
FOR THIS TASK: I am using model Luna 5.6 at reasoning effort LIGHT, because
these are small, well-specified documentation edits. Record this exactly in
EVIDENCE.md. Do not write code.

A. PLANS.md: Day 20 builds a recorded-response slice, but real captured
   responses will not exist until the live provider and benchmark run. Allow
   clearly labelled test stubs in tests/stubs/ (fake data, named as stubs,
   used only for early unit tests, never presented as recorded fixtures or
   counted in benchmarks). Keep the rule that recorded fixtures are verbatim
   live responses only. Adjust the schedule and Build acceptance criteria.
B. EVIDENCE.md: add a "Codex features used" line to every stage template. For
   the Understand and Plan tasks, write "not recorded" for that line rather
   than guessing.
C. Create an evidence/prompts/ folder with a README saying the user will paste
   verbatim prompts there. Link it from EVIDENCE.md. Do not write the prompts
   yourself.
D. Under stage 2 in EVIDENCE.md, add this reflection exactly: "Revision tasks
   used EXTRA HIGH effort; for small edits a lower setting would have
   sufficed. From here, effort is matched to task difficulty."
Show a diff summary and wait.
E. AGENTS.md: (1) replace the "Do not write application code before ... is
   approved" guardrail with "Implement only the phase named in the task,
   then stop." (2) Align the planned layout with PLANS.md: add benchmarks/,
   scripts/, Dockerfile, services/summary.py, tests/stubs/. (3) State that
   recorded fixtures must be verbatim live model responses, never hand-
   written; clearly labelled fakes go only in tests/stubs/. (4) Clarify that
   live model calls happen only via manual, opt-in benchmark scripts, never
   from pytest or CI. (5) Remove the "repository contains only README.md"
   sentence. (6) Add placeholder commands for the benchmark generator and
   scorer. (7) Add: record the user-supplied model and effort per task in
   EVIDENCE.md, and match effort to task difficulty.
~~~

## Message 2 (follow-up edit)

~~~text
FOR THIS TASK: I am using model Luna 5.6 at reasoning effort LIGHT, because
this is a small, mechanical documentation edit. Record this exactly in
EVIDENCE.md. Do not write code.

My machine has Python 3.13.5 and no "py" launcher. Update AGENTS.md and
PLANS.md: use Python 3.13 everywhere instead of 3.12 (stack, CI description,
Automate stage, planned Docker base image), and change the venv setup command
from "py -3.12 -m venv .venv" to "python -m venv .venv". Add a short
EVIDENCE.md note of the reason: local environment is 3.13.5. Show a diff
summary and wait.
~~~
