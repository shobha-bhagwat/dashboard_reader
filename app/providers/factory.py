"""Provider selection for recorded and live modes."""

from app.config import Settings
from app.config import settings as default_settings
from app.providers.openai_provider import OpenAIProvider
from app.providers.recorded_provider import RecordedProvider


def get_provider(settings: Settings = default_settings) -> OpenAIProvider | RecordedProvider:
    """Build the provider selected by DASHBOARD_READER_MODE."""
    if settings.mode == "live":
        return OpenAIProvider(settings)
    return RecordedProvider(settings)
