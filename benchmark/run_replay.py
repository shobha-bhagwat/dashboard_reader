"""Replay named recorded benchmark fixtures and print their scores."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PIL import Image  # noqa: E402

from app.config import Settings  # noqa: E402
from app.providers.base import ProviderError  # noqa: E402
from app.providers.recorded_provider import RecordedProvider  # noqa: E402
from benchmark.score import score  # noqa: E402


def main() -> int:
    provider = RecordedProvider(Settings(fixtures_dir=str(ROOT / "fixtures/recorded")))
    results = []
    failures = 0
    for path in sorted((ROOT / "benchmark/images").glob("*.png")):
        truth = json.loads(
            (ROOT / "benchmark/truth" / f"{path.stem}.json").read_text(encoding="utf-8")
        )
        started = time.monotonic()
        try:
            with Image.open(path) as source:
                response = provider.extract(source.convert("RGB"))
        except ProviderError:
            failures += 1
            metrics = score({}, truth)
            results.append(
                {
                    "image": path.stem,
                    "no_valid_document": True,
                    "metrics": metrics,
                    "seconds": round(time.monotonic() - started, 3),
                }
            )
            print(f"{path.stem}: no valid recorded document")
            continue
        metrics = score(response, truth)
        results.append(
            {
                "image": path.stem,
                "metrics": metrics,
                "seconds": round(time.monotonic() - started, 3),
            }
        )
        print(_row(path.stem, metrics, time.monotonic() - started))
    old = (
        json.loads((ROOT / "benchmark/results.json").read_text(encoding="utf-8"))
        if (ROOT / "benchmark/results.json").exists()
        else {}
    )
    output = {
        "scorer_version": 2,
        "model": old.get("model"),
        "effort": old.get("effort"),
        "date": old.get("date"),
        "image_count": len(results),
        "no_valid_document_count": failures,
        "results": results,
    }
    (ROOT / "benchmark/results.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{failures} of {len(results) + failures} images produced no valid document")
    return 0


def _row(name: str, metrics: dict[str, object], seconds: float) -> str:
    def percent(value: object) -> str:
        return "n/a" if value is None else f"{value:.1%}"

    return (
        f"{name}: exact={percent(metrics['printed_exact_match_rate'])} "
        f"({metrics['printed_exact_match_count']['matched']}/"
        f"{metrics['printed_exact_match_count']['total']}) "
        f"estimated<=5%={percent(metrics['estimated_within_5pct_axis_span'])} "
        f"({metrics['estimated_within_5pct_axis_span_count']['matched']}/"
        f"{metrics['estimated_within_5pct_axis_span_count']['total']}) "
        f"mislabeled-read={percent(metrics['estimated_wrongly_read_rate'])} "
        f"({metrics['estimated_wrongly_read_count']['matched']}/"
        f"{metrics['estimated_wrongly_read_count']['total']}) "
        f"printed-estimated={percent(metrics['printed_wrongly_estimated_rate'])} "
        f"({metrics['printed_wrongly_estimated_count']['matched']}/"
        f"{metrics['printed_wrongly_estimated_count']['total']}) seconds={seconds:.2f}"
    )


if __name__ == "__main__":
    raise SystemExit(main())
