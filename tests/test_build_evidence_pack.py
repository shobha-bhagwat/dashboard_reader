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


def test_descriptive_secret_patterns_are_not_rejected(tmp_path: Path) -> None:
    root = make_repo(
        tmp_path,
        "## 1. Understand\n\nUse sk- followed by 20 or more characters, or "
        "OPENAI_API_KEY= followed by a value.\n",
    )

    output = build_pack(root, root / "docs" / "pack.md")

    assert output.exists()


def test_refuses_possible_api_key_without_writing(tmp_path: Path) -> None:
    key_prefix = "sk-"
    key_body = "".join(("A1_b", "2-C3", "d4_E5", "f6-G7", "h8_I9"))
    fake_key = key_prefix + key_body
    root = make_repo(tmp_path, f"safe text\n{fake_key}\n")
    output = root / "docs" / "pack.md"

    with pytest.raises(ValueError) as exc_info:
        build_pack(root, output)

    assert str(exc_info.value) == "EVIDENCE.md:2"
    assert fake_key not in str(exc_info.value)
    assert not output.exists()


def test_refuses_openai_key_and_reports_only_location(tmp_path: Path) -> None:
    key_name = "OPENAI_API" + "_KEY="
    key_value = "".join(("a1B2_", "c3D4-", "e5F6_", "g7H8-", "i9J0"))
    fake_key = key_name + '"' + key_value
    root = make_repo(tmp_path, f"{fake_key}\n")

    with pytest.raises(ValueError) as exc_info:
        build_pack(root, root / "docs" / "pack.md")

    assert str(exc_info.value) == "EVIDENCE.md:1"
    assert fake_key not in str(exc_info.value)
