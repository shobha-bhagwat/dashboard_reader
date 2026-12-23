from pathlib import Path

import scripts.record_fixture as record_fixture
from app.config import Settings


class FakeProvider:
    def __init__(self, _settings):
        pass

    def extract(self, _image):
        return {}


def run(monkeypatch, args, fixtures_dir="fixtures/recorded"):
    monkeypatch.setattr(
        record_fixture,
        "load_settings",
        lambda: Settings(model="test-model", fixtures_dir=str(fixtures_dir)),
    )
    monkeypatch.setattr(record_fixture, "OpenAIProvider", FakeProvider)
    monkeypatch.setattr(record_fixture.sys, "argv", ["record_fixture", *map(str, args)])
    return record_fixture.main()


def test_benchmark_image_is_accepted_in_dry_run(monkeypatch, capsys):
    image = Path(record_fixture.root) / "benchmark" / "images" / "printed_bars.png"
    assert run(monkeypatch, [image, "--dry-run"]) == 0
    assert "ok" in capsys.readouterr().out


def test_image_outside_benchmark_directory_is_refused_without_writing(
    monkeypatch, tmp_path, capsys
):
    image = tmp_path / "private.png"
    image.write_bytes(b"placeholder")
    fixture_dir = tmp_path / "fixtures"
    assert run(monkeypatch, [image, "--dry-run"], fixture_dir) == 1
    output = capsys.readouterr()
    assert "benchmark/images/" in output.out
    assert not fixture_dir.exists()


def test_outside_repo_output_requires_directory_outside_repo(monkeypatch, tmp_path, capsys):
    image = Path(record_fixture.root) / "benchmark" / "images" / "printed_bars.png"
    inside_repo = Path(record_fixture.root) / "out"
    assert (
        run(
            monkeypatch,
            [image, "--dry-run", "--outside-repo-output", inside_repo],
        )
        == 1
    )
    assert "must be outside the repository" in capsys.readouterr().out
