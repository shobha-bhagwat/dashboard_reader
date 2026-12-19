# Prompt 05: Build B1

- Date sent: 20 Dec 2026
- Model / effort: 6 Luna / Medium

## Message 1 (original prompt)

~~~text
FOR THIS TASK: I am using model GPT-6 Luna at reasoning effort MEDIUM,
because this is well-specified scaffolding and validation code with clear
acceptance criteria. Record this exactly in EVIDENCE.md under stage 3 (Build).
Do not guess or change it. For "Codex features used", write only what you
actually used.

Read AGENTS.md and PLANS.md first. Implement ONLY this phase, then stop:

Phase B1: project scaffold, strict schema, image validation.
- .gitignore covering .venv/, __pycache__/, .pytest_cache/, .ruff_cache/,
  build/, dist/, *.egg-info/, .env and .env.*.
- pyproject.toml per AGENTS.md (setuptools; dev extra: pytest, ruff, build;
  requires-python matching AGENTS.md). Runtime deps kept minimal: fastapi,
  uvicorn, pydantic, pillow, python-multipart. Justify any other dependency.
- app/config.py: environment-backed settings (mode recorded|live, max upload
  bytes, max pixels, model, effort). Propose and document safe defaults, for
  example 5 MiB and 20 megapixels. Never log secrets.
- app/schemas/dashboard.py: Pydantic models following the PLANS.md contract:
  typed numeric observations (status read|estimated, evidence rules,
  confidence), text observations, optional bounding boxes validated to 0-1,
  bounded array and string sizes, extra properties forbidden. If the
  contract is ambiguous, list the ambiguity in your summary instead of
  guessing.
- app/services/image_validation.py: byte limit, extension, MIME hint, magic
  bytes, decoded format, pixel limit checked from the image header before
  full decoding, orientation normalization, reject corrupt files with clear
  errors.
- tests/test_schema.py and tests/test_image_validation.py. Generate tiny
  synthetic images inside the tests with Pillow. Cover: untagged numbers
  rejected, extra keys rejected, estimated value without a method rejected,
  read value without visible text rejected, out-of-range bbox rejected,
  oversized, corrupt, wrong-type and mismatched-extension files rejected,
  valid PNG and JPG accepted.
- Do NOT build routes, rendering, summaries or providers yet.

If the sandbox blocks network access for package installation, tell me and
do not work around it. Use the commands in AGENTS.md. Do not claim any check
passed unless you ran it and show the real output. Work on the current
branch. Do not commit. Summarise what you created and wait.

~~~
