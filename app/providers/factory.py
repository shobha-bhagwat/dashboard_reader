"""Provider selection for the current unconfigured runtime modes."""

from app.config import Settings
from app.config import settings as default_settings
from app.providers.base import ProviderUnavailable


class UnconfiguredProvider:
    def extract(self, image: object) -> dict:
        raise ProviderUnavailable("No extraction provider is configured yet.")


def get_provider(settings: Settings = default_settings) -> UnconfiguredProvider:
    """Return the provider placeholder until a runtime provider is implemented."""
    return UnconfiguredProvider()
