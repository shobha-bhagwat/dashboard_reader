"""OpenAI Responses API extraction provider with one bounded repair attempt."""

from __future__ import annotations

import base64
import io
import json
import logging
import os
import time
from typing import Any

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    OpenAI,
    PermissionDeniedError,
    RateLimitError,
)
from pydantic import ValidationError

from app.config import Settings
from app.config import settings as default_settings
from app.providers.base import ProviderError, ProviderUnavailable
from app.providers.prompts import EXTRACTION_PROMPT, WORKED_EXAMPLE
from app.schemas.dashboard import DashboardDocument

logger = logging.getLogger(__name__)
_UNAVAILABLE_ERRORS = (
    AuthenticationError,
    PermissionDeniedError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
)


class OpenAIProvider:
    """Extract dashboard JSON using the OpenAI Python SDK Responses API."""

    def __init__(self, config: Settings = default_settings, client: Any | None = None) -> None:
        self.config = config
        self.client = client

    def extract(self, image: Any) -> dict[str, Any]:
        if "OPENAI_API_KEY" not in os.environ:
            raise ProviderUnavailable("The OpenAI API key is not configured.")
        if not self.config.model:
            raise ProviderUnavailable("The OpenAI model is not configured.")
        client = (
            self.client
            if self.client is not None
            else OpenAI(timeout=self.config.request_timeout, max_retries=0)
        )
        # Convert the detached pixels to a standard PNG for the image data URL.
        output = io.BytesIO()
        image.convert("RGB").save(output, format="PNG")
        data_url = "data:image/png;base64," + base64.b64encode(output.getvalue()).decode("ascii")

        repair_message: str | None = None
        for attempt in range(2):
            started = time.monotonic()
            try:
                text, usage = self._request(client, data_url, repair_message)
            except _UNAVAILABLE_ERRORS as exc:
                self._log("unavailable", type(exc).__name__, time.monotonic() - started)
                raise ProviderUnavailable("The OpenAI service is temporarily unavailable.") from exc
            except Exception as exc:
                self._log("failed", type(exc).__name__, time.monotonic() - started)
                if isinstance(exc, APIStatusError) and exc.status_code in {401, 403, 408, 429}:
                    raise ProviderUnavailable(
                        "The OpenAI service is temporarily unavailable."
                    ) from exc
                raise ProviderError("The OpenAI extraction request failed.") from exc
            try:
                result = json.loads(text)
                if not isinstance(result, dict):
                    raise ValueError("$: expected a JSON object")
                DashboardDocument.model_validate(result)
                self._log("ok", "none", time.monotonic() - started, usage)
                return result
            except (json.JSONDecodeError, ValidationError, ValueError) as exc:
                summary = _collapse_issues(exc)
                self._log("invalid_output", type(exc).__name__, time.monotonic() - started, usage)
                if attempt == 0:
                    repair_message = (
                        "Correct the JSON using these validation issues and return corrected "
                        "JSON only. Values you cannot read from the image must be omitted or "
                        "null where the schema allows it, never invented. "
                        "Wherever an issue says 'valid dictionary or instance of X', the value "
                        "must be a JSON object shaped like X in the worked example, not a string. "
                        "Validation issues: " + summary + " Worked example: " + WORKED_EXAMPLE
                    )
                else:
                    raise ProviderError(
                        "The OpenAI response did not match the dashboard schema.",
                        issues=_collapse_issues(exc),
                    ) from exc
        raise ProviderError("The OpenAI response did not match the dashboard schema.")

    def _request(
        self, client: Any, image_url: str, repair_message: str | None
    ) -> tuple[str, dict[str, int | str]]:
        content: list[dict[str, str]] = [
            {"type": "input_text", "text": EXTRACTION_PROMPT},
            {"type": "input_image", "image_url": image_url},
        ]
        if repair_message:
            content.insert(0, {"type": "input_text", "text": repair_message})
        arguments: dict[str, Any] = {
            "model": self.config.model,
            "input": [{"role": "user", "content": content}],
            "text": {"format": {"type": "json_object"}},
            "max_output_tokens": self.config.max_output_tokens,
        }
        if self.config.reasoning_effort:
            arguments["reasoning"] = {"effort": self.config.reasoning_effort}
        response = client.responses.create(**arguments)
        return response.output_text, _usage_counts(getattr(response, "usage", None))

    @staticmethod
    def _log(
        status: str,
        error_kind: str,
        elapsed: float,
        usage: dict[str, int | str] | None = None,
    ) -> None:
        usage = usage or {"input_tokens": "n/a", "output_tokens": "n/a", "reasoning_tokens": "n/a"}
        logger.info(
            "provider status=%s error_kind=%s elapsed_seconds=%.3f "
            "input_tokens=%s output_tokens=%s reasoning_tokens=%s",
            status,
            error_kind,
            elapsed,
            usage["input_tokens"],
            usage["output_tokens"],
            usage["reasoning_tokens"],
        )


def _usage_counts(usage: Any) -> dict[str, int | str]:
    def count(value: Any) -> int | str:
        return value if isinstance(value, int) and not isinstance(value, bool) else "n/a"

    details = _field(usage, "output_tokens_details")
    reasoning = _field(details, "reasoning_tokens")
    if reasoning is None:
        reasoning = _field(usage, "reasoning_tokens")
    return {
        "input_tokens": count(_field(usage, "input_tokens")),
        "output_tokens": count(_field(usage, "output_tokens")),
        "reasoning_tokens": count(reasoning),
    }


def _field(value: Any, name: str) -> Any:
    return value.get(name) if isinstance(value, dict) else getattr(value, name, None)


def _validation_summary(error: Exception) -> str:
    if isinstance(error, ValidationError):
        issues = [
            f"{'.'.join(str(part) for part in item['loc']) or '$'}: {item['msg']}"
            for item in error.errors(include_url=False, include_context=False, include_input=False)
        ]
    elif isinstance(error, json.JSONDecodeError):
        issues = [f"$: invalid JSON at character {error.pos}"]
    else:
        issues = [str(error)]
    return "\n".join(issues)[:2000]


def _collapse_issues(error: Exception) -> str:
    if not isinstance(error, ValidationError):
        return _validation_summary(error)
    entries = [
        (".".join(str(part) for part in item["loc"]), item["msg"])
        for item in error.errors(include_url=False, include_context=False, include_input=False)
    ]
    if not entries:
        return _validation_summary(error)
    message = entries[0][1]
    matching = [path for path, msg in entries if msg == message]
    if len(matching) > 1:
        shown = matching[:5]
        rest = len(matching) - len(shown)
        paths = ", ".join(shown) + (f" (+{rest} more)" if rest else "")
        summary = f"{len(entries)} errors; most common: {message} at {paths}"
    else:
        summary = "; ".join(f"{path}: {msg}" for path, msg in entries[:5])
        if len(entries) > 5:
            summary += f" (+{len(entries) - 5} more)"
    return summary[:2000]
