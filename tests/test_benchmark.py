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
from tests.stubs.stub_scorer_series import (
    STUB_KPI_AND_CHART_DOCUMENT,
    document,
    kpi_document,
    series,
)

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


def test_unnamed_series_matches_by_category() -> None:
    metrics = score(
        document([series(None, " North ", 42)]),
        {"printed": [{"label": "Sales", "category": "North", "value": 42, "display": "42"}]},
    )
    assert metrics["printed_exact_match_count"] == {"matched": 1, "total": 1}
    assert metrics["per_value_checks"][0]["pass"] is True


def test_named_series_matches_when_category_is_unique() -> None:
    metrics = score(
        document([series("Revenue", "North", 42)]),
        {"printed": [{"label": "Sales", "category": "north", "value": 42, "display": "42"}]},
    )
    assert metrics["printed_exact_match_count"] == {"matched": 1, "total": 1}


def test_kpi_matches_by_name_and_chart_matches_by_category() -> None:
    metrics = score(
        STUB_KPI_AND_CHART_DOCUMENT,
        {
            "printed": [
                {"label": "Revenue", "category": "tile", "value": 125, "display": "$125"},
                {"label": "Sales", "category": "north", "value": 42, "display": "42"},
            ]
        },
    )
    assert metrics["printed_exact_match_count"] == {"matched": 2, "total": 2}
    assert [check["pass"] for check in metrics["per_value_checks"]] == [True, True]


def test_same_label_kpis_match_distinct_printed_displays() -> None:
    metrics = score(
        kpi_document([("Revenue", "$12,450", "read"), ("Revenue", "+8%", "read")]),
        {
            "printed": [
                {
                    "label": " revenue ",
                    "category": "value",
                    "value": "$12,450",
                    "display": "$12,450",
                },
                {"label": "Revenue", "category": "change", "value": "+8%", "display": "+8%"},
            ]
        },
    )
    assert metrics["printed_exact_match_count"] == {"matched": 2, "total": 2}


def test_kpi_with_wrong_display_fails() -> None:
    metrics = score(
        kpi_document([("Revenue", "$12,400", "read")]),
        {
            "printed": [
                {"label": "Revenue", "category": "value", "value": "$12,450", "display": "$12,450"}
            ]
        },
    )
    assert metrics["printed_exact_match_count"] == {"matched": 0, "total": 1}
    assert metrics["per_value_checks"][0]["status"] == "missing"


def test_kpi_right_display_with_estimated_status_counts_as_mislabeled() -> None:
    metrics = score(
        kpi_document([("Revenue", "$12,450", "estimated")]),
        {
            "printed": [
                {"label": "Revenue", "category": "value", "value": "$12,450", "display": "$12,450"}
            ]
        },
    )
    assert metrics["printed_exact_match_count"] == {"matched": 0, "total": 1}
    assert metrics["printed_wrongly_estimated_count"] == {"matched": 1, "total": 1}


def test_truth_label_disambiguates_duplicate_categories_across_series() -> None:
    metrics = score(
        document([series(None, "North", 12), series("Sales", "North", 42)]),
        {"printed": [{"label": "Sales", "category": "North", "value": 42, "display": "42"}]},
    )
    assert metrics["printed_exact_match_count"] == {"matched": 1, "total": 1}
    assert metrics["per_value_checks"][0]["document_value"] == 42


def test_wrong_value_and_unknown_category_fail() -> None:
    metrics = score(
        document([series(None, "North", 41)]),
        {
            "printed": [
                {"label": "Sales", "category": "North", "value": 42, "display": "42"},
                {"label": "Sales", "category": "West", "value": 83, "display": "83"},
            ]
        },
    )
    assert metrics["printed_exact_match_count"] == {"matched": 0, "total": 2}
    assert [item["pass"] for item in metrics["per_value_checks"]] == [False, False]


def test_read_value_labelled_estimated_counts_as_mislabeled() -> None:
    metrics = score(
        document([series(None, "North", 42, status="estimated")]),
        {"printed": [{"label": "Sales", "category": "North", "value": 42, "display": "42"}]},
    )
    assert metrics["printed_exact_match_rate"] == 0
    assert metrics["printed_wrongly_estimated_count"] == {"matched": 1, "total": 1}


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
        checks = row["metrics"]["per_value_checks"]
        assert all(
            set(check) == {"truth_key", "document_value", "status", "pass"} for check in checks
        )
        if row.get("schema_failure"):
            continue
        image_path = ROOT / "benchmark/images" / f"{row['image']}.png"
        truth = json.loads((ROOT / "benchmark/truth" / f"{row['image']}.json").read_text())
        with Image.open(image_path) as image:
            replayed = score(provider.extract(image.convert("RGB")), truth)
        assert replayed == row["metrics"]
