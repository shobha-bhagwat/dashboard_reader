"""Provider interface and safe provider errors."""

from __future__ import annotations

from typing import Any, Protocol


class ProviderError(Exception):
    """Base class for extraction provider failures."""


class ProviderUnavailable(ProviderError):
    """No extraction provider is configured."""


class ExtractionProvider(Protocol):
    def extract(self, image: Any) -> dict[str, Any]:
        """Extract unvalidated JSON-like data from an image."""
