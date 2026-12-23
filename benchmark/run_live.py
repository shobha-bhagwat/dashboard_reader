"""Manually extract and score every synthetic image using the configured live provider."""

from __future__ import annotations

import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PIL import Image  # noqa: E402

from app.config import Settings, load_settings  # noqa: E402
from app.providers.base import ProviderError  # noqa: E402
from app.providers.openai_provider import OpenAIProvider  # noqa: E402
from app.providers.recorded_provider import image_sha256  # noqa: E402
from benchmark.score import score  # noqa: E402


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    config = load_settings()
    if not config.model or "OPENAI_API_KEY" not in __import__("os").environ:
        parser.error("set DASHBOARD_READER_MODEL and OPENAI_API_KEY in the environment")
    images = sorted((ROOT / "benchmark/images").glob("*.png"))
    if len(images) > 10:
        parser.error("refusing to run on more than 10 images")
    results = []
    failures = 0
    for path in images:
        fixture_path = ROOT / "fixtures/recorded" / f"{path.stem}.json"
        if fixture_path.exists() and not args.force:
            parser.error(f"fixture exists: {fixture_path}; pass --force to replace it")
    provider = OpenAIProvider(Settings(**{**config.model_dump(), "mode": "live"}))
    for path in images:
        truth = json.loads(
            (ROOT / "benchmark/truth" / f"{path.stem}.json").read_text(encoding="utf-8")
        )
        started = time.monotonic()
        try:
            with Image.open(path) as source:
                image = source.convert("RGB")
            response = provider.extract(image)
            fixture = {
                "image_sha256": image_sha256(image),
                "model": config.model,
                "effort": config.reasoning_effort,
                "recorded_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
                "response": response,
            }
            fixture_path = ROOT / "fixtures/recorded" / f"{path.stem}.json"
            fixture_path.parent.mkdir(parents=True, exist_ok=True)
            fixture_path.write_text(
                json.dumps(fixture, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            metrics = score(response, truth)
            results.append(
                {
                    "image": path.stem,
                    "metrics": metrics,
                    "seconds": round(time.monotonic() - started, 3),
                }
            )
            print(_row(path.stem, metrics, time.monotonic() - started))
        except ProviderError as exc:
            failures += 1
            empty = score({}, truth)
            results.append(
                {
                    "image": path.stem,
                    "schema_failure": True,
                    "issues": (exc.issues or str(exc))[:2000],
                    "metrics": empty,
                    "seconds": round(time.monotonic() - started, 3),
                }
            )
            print(f"{path.stem}: schema failure; complete miss")
    print(f"{failures} of {len(images)} images produced no valid document")
    output = {
        "scorer_version": 2,
        "model": config.model,
        "effort": config.reasoning_effort,
        "date": datetime.now(UTC).date().isoformat(),
        "image_count": len(images),
        "no_valid_document_count": failures,
        "results": results,
    }
    (ROOT / "benchmark/results.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8"
    )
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
