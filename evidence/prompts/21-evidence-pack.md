# Prompt 21: Build Evidence Pack

- Date sent: 24 Dec 2026
- Model / effort: 5.6 Luna / LIGHT

~~~text

FOR THIS TASK: I am using model 5.6 Luna at effort LIGHT.
Evidence task. Write scripts/build_evidence_pack.py and a test for it. Do not commit.
Make no live calls.
The script writes one file, docs/CODEX_EVIDENCE_PACK.md, by copying text, never by retyping it:
1. a title, the repository URL and a short overview paragraph;
2. a table of the 8 stages with the PR numbers, the models and efforts, and links, taken from
   EVIDENCE.md and the prompt files;
3. EVIDENCE.md in full;
4. every file in evidence/prompts/ in filename order, verbatim, each under its own heading;
5. a "What this pack does not contain" section stating: Codex token counts and durations per
   task were not captured, and full Codex replies were not saved; the application's own token
   counts and timings appear in the entries where they were recorded;
6. a "Codex capabilities used" section listing only what the repository evidence shows
   (for example AGENTS.md, PLANS.md, /review, local tasks with a branch and pull request per task,
   GitHub Actions CI).
The script must refuse to write the file and exit non-zero if the combined text matches
patterns that look like an API key (for example "sk-" followed by 20 or more characters) or the
text "OPENAI_API_KEY=" followed by a value. The test must cover both the success case and the
refusal. Run pytest, ruff check and ruff format --check, report the exact results, and tell me
the command to run the script. List every file changed and what you did not do.
~~~
