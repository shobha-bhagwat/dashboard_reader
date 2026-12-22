"""Capture one verbatim live model response as a recorded fixture."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from importlib import import_module
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

Image = import_module("PIL.Image").Image
APIStatusError = import_module("openai").APIStatusError
Settings = import_module("app.config").Settings
load_settings = import_module("app.config").load_settings
OpenAIProvider = import_module("app.providers.openai_provider").OpenAIProvider
image_sha256 = import_module("app.providers.recorded_provider").image_sha256


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--force", action="store_true", help="replace an existing fixture")
    parser.add_argument("--dry-run", action="store_true", help="call the model without writing")
    arguments = parser.parse_args()
    config = load_settings()
    model = config.model or "not-configured"
    fixture_path: Path | None = None
    try:
        if not config.model:
            raise ValueError("model is not configured")
        with Image.open(arguments.image) as source:
            image = source.convert("RGB")
        digest = image_sha256(image)
        fixture_path = Path(config.fixtures_dir) / f"{digest}.json"
        if fixture_path.exists() and not arguments.force and not arguments.dry_run:
            raise FileExistsError("fixture exists")
        response = OpenAIProvider(Settings(**{**config.model_dump(), "mode": "live"})).extract(
            image
        )
        if not arguments.dry_run:
            fixture_path.parent.mkdir(parents=True, exist_ok=True)
            fixture = {
                "image_sha256": digest,
                "model": config.model,
                "effort": config.reasoning_effort,
                "recorded_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
                "response": response,
            }
            fixture_path.write_text(
                json.dumps(fixture, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
        print(f"path={fixture_path or arguments.image} model={model} ok")
        return 0
    except Exception as exc:
        status = f" status={exc.status_code}" if isinstance(exc, APIStatusError) else ""
        print(
            f"path={fixture_path or arguments.image} model={model} "
            f"failed error={type(exc).__name__}{status}"
        )
        if getattr(exc, "issues", None):
            print(f"issues={exc.issues}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
