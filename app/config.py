"""Environment-backed application settings with conservative upload defaults."""

from __future__ import annotations

import os
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Settings(BaseModel):
    """Validated runtime configuration; secrets are deliberately not included."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    mode: Literal["recorded", "live"] = "recorded"
    max_upload_bytes: int = Field(default=5 * 1024 * 1024, ge=1)
    max_pixels: int = Field(default=20_000_000, ge=1)
    model: str = Field(default="gpt-4.1-mini", min_length=1, max_length=200)
    effort: str = Field(default="medium", min_length=1, max_length=40)

    @field_validator("model", "effort")
    @classmethod
    def non_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value.strip()


def load_settings(environ: dict[str, str] | None = None) -> Settings:
    """Load known settings from the environment without reading/logging secrets."""
    values = os.environ if environ is None else environ
    names = {
        "mode": "DASHBOARD_READER_MODE",
        "max_upload_bytes": "DASHBOARD_READER_MAX_UPLOAD_BYTES",
        "max_pixels": "DASHBOARD_READER_MAX_PIXELS",
        "model": "DASHBOARD_READER_MODEL",
        "effort": "DASHBOARD_READER_EFFORT",
    }
    raw: dict[str, str] = {field: values[key] for field, key in names.items() if key in values}
    for key in ("max_upload_bytes", "max_pixels"):
        if key in raw:
            try:
                raw[key] = int(raw[key])  # type: ignore[assignment]
            except ValueError as exc:
                raise ValueError(f"{names[key]} must be an integer") from exc
    return Settings.model_validate(raw)


settings = load_settings()
