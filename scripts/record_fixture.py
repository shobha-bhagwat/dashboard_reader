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

Image = import_module("PIL.Image")
APIStatusError = import_module("openai").APIStatusError
Settings = import_module("app.config").Settings
load_settings = import_module("app.config").load_settings
OpenAIProvider = import_module("app.providers.openai_provider").OpenAIProvider
image_sha256 = import_module("app.providers.recorded_provider").image_sha256


class UsageError(ValueError):
    """A safe, user-facing refusal before image processing or model calls."""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--force", action="store_true", help="replace an existing fixture")
    parser.add_argument("--dry-run", action="store_true", help="call the model without writing")
    parser.add_argument(
        "--outside-repo-output",
        type=Path,
        metavar="DIR",
        help="allow another image path and write its response under DIR outside the repository",
    )
    arguments = parser.parse_args()
    config = load_settings()
    model = config.model or "not-configured"
    fixture_path: Path | None = None
    try:
        image_path = arguments.image.resolve()
        benchmark_images = (root / "benchmark" / "images").resolve()
        try:
            image_path.relative_to(benchmark_images)
            is_benchmark_image = image_path.is_file()
        except ValueError:
            is_benchmark_image = False

        output_dir = (root / config.fixtures_dir).resolve()
        if arguments.outside_repo_output is not None:
            output_dir = arguments.outside_repo_output.resolve()
            try:
                output_dir.relative_to(root.resolve())
            except ValueError:
                pass
            else:
                raise UsageError("--outside-repo-output DIR must be outside the repository")
            if output_dir.exists() and not output_dir.is_dir():
                raise UsageError("--outside-repo-output DIR must be a directory")
            if not is_benchmark_image:
                print(
                    "Warning: this image will be sent to OpenAI; "
                    "the response must not be committed.",
                    file=sys.stderr,
                )
        elif not is_benchmark_image:
            raise UsageError(
                "image must be located under benchmark/images/; use --outside-repo-output DIR "
                "for another image (DIR must be outside the repository)"
            )
        if not config.model:
            raise ValueError("model is not configured")
        with Image.open(image_path) as source:
            image = source.convert("RGB")
        digest = image_sha256(image)
        fixture_path = output_dir / f"{digest}.json"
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
        detail = f" detail={exc}" if isinstance(exc, UsageError) else ""
        print(
            f"path={fixture_path or arguments.image} model={model} "
            f"failed error={type(exc).__name__}{status}{detail}"
        )
        if getattr(exc, "issues", None):
            print(f"issues={exc.issues}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
