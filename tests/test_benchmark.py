"""Offline tests for synthetic benchmark generation and scoring."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from benchmark.run_live import _row as live_row
from benchmark.run_replay import _row as replay_row
from benchmark.score import score

ROOT = Path(__file__).resolve().parents[1]


def test_scorer_counts_exact_and_provenance() -> None:
    truth = json.loads((ROOT / "tests/stubs/stub_benchmark_truth.json").read_text())
    document = json.loads((ROOT / "tests/stubs/stub_benchmark_document.json").read_text())
    metrics = score(document, truth)
    assert metrics["printed_exact_match_rate"] == 1
    assert metrics["estimated_within_5pct_axis_span"] == 1
    assert metrics["estimated_wrongly_read_rate"] == 0
    assert metrics["printed_wrongly_estimated_rate"] == 0


def test_scorer_uses_null_rates_and_n_a_for_empty_denominators() -> None:
    metrics = score({}, {"printed": [], "estimated": []})
    assert metrics["printed_exact_match_rate"] is None
    assert metrics["estimated_within_5pct_axis_span"] is None
    assert metrics["estimated_wrongly_read_rate"] is None
    assert metrics["printed_wrongly_estimated_rate"] is None
    assert metrics["estimated_within_5pct_axis_span_count"] == {"matched": 0, "total": 0}
    assert "n/a" in live_row("empty", metrics, 0)
    assert "n/a" in replay_row("empty", metrics, 0)


def test_generator_is_deterministic() -> None:
    command = [sys.executable, str(ROOT / "benchmark/generate.py")]
    subprocess.run(command, cwd=ROOT, check=True, capture_output=True)
    first = {
        p.relative_to(ROOT).as_posix(): p.read_bytes()
        for folder in ("images", "truth")
        for p in (ROOT / "benchmark" / folder).iterdir()
    }
    subprocess.run(command, cwd=ROOT, check=True, capture_output=True)
    second = {
        p.relative_to(ROOT).as_posix(): p.read_bytes()
        for folder in ("images", "truth")
        for p in (ROOT / "benchmark" / folder).iterdir()
    }
    assert first == second
    assert len(list((ROOT / "benchmark/images").glob("*.png"))) == 3


def test_recorded_replay_matches_results_when_available() -> None:
    fixture_dir = ROOT / "fixtures/recorded"
    if not fixture_dir.exists() or not list(fixture_dir.glob("*.json")):
        pytest.skip("no live recorded fixtures available; run the manual benchmark first")
    results_path = ROOT / "benchmark/results.json"
    if not results_path.exists():
        pytest.skip("benchmark/results.json is not available for replay comparison")
    from PIL import Image

    from app.config import Settings
    from app.providers.recorded_provider import RecordedProvider

    provider = RecordedProvider(Settings(fixtures_dir=str(fixture_dir)))
    for row in json.loads(results_path.read_text(encoding="utf-8"))["results"]:
        if row.get("schema_failure"):
            continue
        image_path = ROOT / "benchmark/images" / f"{row['image']}.png"
        truth = json.loads((ROOT / "benchmark/truth" / f"{row['image']}.json").read_text())
        with Image.open(image_path) as image:
            replayed = score(provider.extract(image.convert("RGB")), truth)
        assert replayed == row["metrics"]
