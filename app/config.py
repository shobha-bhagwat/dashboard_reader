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
    model: str | None = Field(default=None, min_length=1, max_length=200)
    reasoning_effort: str | None = Field(default=None, min_length=1, max_length=40)
    request_timeout: float = Field(default=180, gt=0, le=600)
    max_output_tokens: int = Field(default=12000, ge=1, le=100000)
    fixtures_dir: str = "fixtures/recorded"

    @field_validator("model", "reasoning_effort")
    @classmethod
    def non_blank(cls, value: str | None) -> str | None:
        if value is None:
            return None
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
        "reasoning_effort": "DASHBOARD_READER_REASONING_EFFORT",
        "request_timeout": "DASHBOARD_READER_REQUEST_TIMEOUT",
        "max_output_tokens": "DASHBOARD_READER_MAX_OUTPUT_TOKENS",
        "fixtures_dir": "DASHBOARD_READER_FIXTURES_DIR",
    }
    raw: dict[str, str] = {field: values[key] for field, key in names.items() if key in values}
    for key in ("max_upload_bytes", "max_pixels", "max_output_tokens"):
        if key in raw:
            try:
                raw[key] = int(raw[key])  # type: ignore[assignment]
            except ValueError as exc:
                raise ValueError(f"{names[key]} must be an integer") from exc
    if "request_timeout" in raw:
        try:
            raw["request_timeout"] = float(raw["request_timeout"])
        except ValueError as exc:
            raise ValueError(f"{names['request_timeout']} must be a number") from exc
    return Settings.model_validate(raw)


settings = load_settings()
