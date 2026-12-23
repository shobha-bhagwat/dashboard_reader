# Prompt 22: Evidence Pack Scan Fix

- Date sent: 24 Dec 2026
- Model / effort: 5.6 Luna / LIGHT

~~~text
FOR THIS TASK: I am using model 5.6 Luna] at effort LIGHT.
Evidence task, small fix. Edit scripts/build_evidence_pack.py and tests/test_build_evidence_pack.py
only. Do not commit. Make no live calls.
The script refuses to write the pack with "possible API key detected" because its patterns
match text that merely describes the patterns, for example the sentence in
evidence/prompts/21-evidence-pack.md about "OPENAI_API_KEY=" followed by a value. Tighten the
patterns so they match real key shapes only: "sk-" followed by 20 or more of [A-Za-z0-9_-], and
OPENAI_API_KEY with an equals sign followed by an optional quote and then 20 or more of
[A-Za-z0-9_-]. When refusing, print only the file name and line number of each match, never any
matched text. Do not edit EVIDENCE.md or any prompt file. In the tests, build any key-shaped test
string at runtime by joining pieces, so that the repository never contains a literal key-shaped
string. Add tests: descriptive text about the patterns passes; a runtime-built fake key is
refused and the message shows no matched text. Run pytest, ruff check and ruff format --check
and report the exact results. List the files changed and what you did not do.

~~~
