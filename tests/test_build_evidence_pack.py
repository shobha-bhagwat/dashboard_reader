from pathlib import Path

import pytest

from scripts.build_evidence_pack import build_pack


def make_repo(tmp_path: Path, evidence: str = "## 1. Understand\n") -> Path:
    (tmp_path / "evidence" / "prompts").mkdir(parents=True)
    (tmp_path / "docs").mkdir()
    (tmp_path / "EVIDENCE.md").write_text(evidence, encoding="utf-8")
    (tmp_path / "evidence" / "prompts" / "01.md").write_text(
        "FOR THIS TASK: copied prompt", encoding="utf-8"
    )
    return tmp_path


def test_builds_pack_from_verbatim_sources(tmp_path: Path) -> None:
    root = make_repo(tmp_path, "## 1. Understand\n\nEvidence source\n")

    output = build_pack(root, root / "docs" / "pack.md")

    text = output.read_text(encoding="utf-8")
    assert "Evidence source" in text
    assert "FOR THIS TASK: copied prompt" in text
    assert "What this pack does not contain" in text


def test_refuses_possible_api_key_without_writing(tmp_path: Path) -> None:
    root = make_repo(tmp_path, "OPENAI_API_KEY=secret-value\n")
    output = root / "docs" / "pack.md"

    with pytest.raises(ValueError, match="possible API key"):
        build_pack(root, output)

    assert not output.exists()
