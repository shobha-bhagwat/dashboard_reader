"""Build a self-contained, secret-checked lifecycle evidence pack."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "CODEX_EVIDENCE_PACK.md"
SECRET_PATTERNS = (
    re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r'OPENAI_API_KEY="?[A-Za-z0-9_-]{20,}'),
)
STAGE_PATTERN = re.compile(r"^## (\d+\. .+?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
PR_PATTERN = re.compile(r"PR:\s*(?:\[)?#?(\d+)", re.IGNORECASE)
MODEL_PATTERN = re.compile(r"\*\*Model(?: and effort)?\*\*:\s*([^\n]+)")
EFFORT_PATTERN = re.compile(r"\*\*Reasoning effort\*\*:\s*([^\n]+)")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def stage_rows(evidence: str) -> str:
    rows: list[str] = []
    for match in STAGE_PATTERN.finditer(evidence):
        heading, body = match.group(1), match.group(0)
        pr = PR_PATTERN.search(body)
        model = MODEL_PATTERN.search(body)
        effort = EFFORT_PATTERN.search(body)
        pr_text = f"PR #{pr.group(1)}" if pr else "not recorded"
        model_text = model.group(1).strip() if model else "not recorded"
        effort_text = effort.group(1).strip() if effort else "not recorded"
        anchor = f"{heading.split('.')[0]}-{heading[3:].lower().replace(' ', '-')}"
        link = f"[EVIDENCE.md](../EVIDENCE.md#{anchor})"
        rows.append(f"| {heading} | {pr_text} | {model_text} | {effort_text} | {link} |")
    return "\n".join(rows)


def secret_locations(sources: list[tuple[str, str]]) -> list[str]:
    locations: list[str] = []
    for filename, text in sources:
        for pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                line_number = text.count("\n", 0, match.start()) + 1
                locations.append(f"{filename}:{line_number}")
    return locations


def build_pack(root: Path = ROOT, output: Path = OUTPUT) -> Path:
    evidence_path = root / "EVIDENCE.md"
    prompt_dir = root / "evidence" / "prompts"
    evidence = read(evidence_path)
    prompt_paths = sorted(prompt_dir.iterdir(), key=lambda path: path.name)
    prompt_text = "\n\n".join(
        f"## Prompt file: `{path.name}`\n\n{read(path)}" for path in prompt_paths
    )
    sources = [(evidence_path.name, evidence)] + [(path.name, read(path)) for path in prompt_paths]
    pack = "\n".join(
        (
            "# Codex Evidence Pack",
            "",
            "Repository: https://github.com/shobha-bhagwat/dashboard_reader",
            "",
            "This pack collects the repository's lifecycle evidence and verbatim prompt artifacts.",
            "",
            "## Lifecycle stages",
            "",
            "| Stage | PR | Models | Efforts | Evidence |",
            "| --- | --- | --- | --- | --- |",
            stage_rows(evidence),
            "",
            "## EVIDENCE.md",
            "",
            evidence,
            "",
            "## Prompt files",
            "",
            prompt_text,
            "",
            "## What this pack does not contain",
            "",
            "Codex token counts and durations per task were not captured; "
            "full Codex replies were not saved; the application's own token counts "
            "and timings appear in the entries where they were recorded.",
            "",
            "## Codex capabilities used",
            "",
            "The repository evidence shows use of AGENTS.md, PLANS.md, /review, local tasks with a "
            "and pull request per task, and GitHub Actions CI.",
            "",
        )
    )
    locations = secret_locations(sources)
    if locations:
        raise ValueError("\n".join(locations))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(pack, encoding="utf-8")
    return output


def main() -> int:
    try:
        path = build_pack()
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
