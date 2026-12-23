# Prompt 18: Automate CI

- Date sent: 24 Dec 2026
- Model / effort: 5.6 Luna / LIGHT

~~~text
FOR THIS TASK: I am using model 5.6 Luna at effort LIGHT.
Automate task. Add .github/workflows/ci.yml. Do not commit. Make no live calls.
On push and pull_request: use ubuntu-latest, set up Python 3.13, install the project with its
dev extras exactly as AGENTS.md or pyproject.toml documents, then run ruff check,
ruff format --check and pytest. Use permissions: contents: read. The workflow must not use
any secrets and must not set OPENAI_API_KEY or live mode; tests must run offline. Use the
current major versions of actions/checkout and actions/setup-python. Tell me that you cannot
verify these versions or run the workflow offline, and that the first GitHub run must be
checked by me. Do not add badges anywhere. Report the file you created and what you did not do.
~~~
