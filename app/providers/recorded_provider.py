"""Replay verbatim extraction responses keyed by normalized RGB pixels."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from app.config import Settings
from app.config import settings as default_settings
from app.providers.base import ProviderUnavailable


def image_sha256(image: Any) -> str:
    """Hash the row-major RGB pixel bytes (no metadata or dimensions included)."""
    return hashlib.sha256(image.convert("RGB").tobytes()).hexdigest()


class RecordedProvider:
    def __init__(self, config: Settings = default_settings) -> None:
        self.fixtures_dir = Path(config.fixtures_dir)

    def extract(self, image: Any) -> dict[str, Any]:
        digest = image_sha256(image)
        path = self.fixtures_dir / f"{digest}.json"
        if not path.exists():
            path = next(
                (
                    candidate
                    for candidate in self.fixtures_dir.glob("*.json")
                    if _fixture_matches(candidate, digest)
                ),
                path,
            )
        try:
            fixture = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise ProviderUnavailable("No recorded response for this image.") from exc
        except (OSError, json.JSONDecodeError) as exc:
            raise ProviderUnavailable("The recorded response is unavailable.") from exc
        if not isinstance(fixture, dict) or fixture.get("image_sha256") != digest:
            raise ProviderUnavailable("The recorded response is unavailable.")
        response = fixture.get("response")
        if not isinstance(response, dict):
            raise ProviderUnavailable("The recorded response is unavailable.")
        return response


def _fixture_matches(path: Path, digest: str) -> bool:
    """Allow named benchmark fixtures while preserving image-hash verification."""
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("image_sha256") == digest
    except (OSError, json.JSONDecodeError, AttributeError):
        return False
