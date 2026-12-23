import json
import logging

import pytest
from openai import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    PermissionDeniedError,
    RateLimitError,
)
from PIL import Image

from app.config import Settings
from app.providers import ProviderError, ProviderUnavailable, get_provider
from app.providers.openai_provider import OpenAIProvider
from app.providers.prompts import EXTRACTION_PROMPT, WORKED_EXAMPLE
from app.providers.recorded_provider import RecordedProvider, image_sha256
from tests.stubs.stub_dashboard import STUB_DOCUMENT
from tests.stubs.stub_series_names import STUB_SERIES_NAMES


class Response:
    def __init__(self, output_text, usage=None):
        self.output_text = output_text
        self.usage = usage


class FakeResponses:
    def __init__(self, outputs):
        self.outputs = list(outputs)
        self.calls = []

    def create(self, **arguments):
        self.calls.append(arguments)
        output = self.outputs.pop(0)
        if isinstance(output, Exception):
            raise output
        if isinstance(output, Response):
            return output
        return Response(output)


class FakeClient:
    def __init__(self, outputs):
        self.responses = FakeResponses(outputs)


def image(color="white"):
    return Image.new("RGB", (3, 2), color)


def provider(client):
    return OpenAIProvider(Settings(mode="live", model="test-model"), client)


def sdk_error(error_type, message):
    error = error_type.__new__(error_type)
    Exception.__init__(error, message)
    return error


def test_successful_extraction_uses_json_mode_and_image_data_url(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    client = FakeClient([json.dumps(STUB_DOCUMENT)])
    result = provider(client).extract(image())
    assert result == STUB_DOCUMENT
    assert len(client.responses.calls) == 1
    call = client.responses.calls[0]
    assert call["text"] == {"format": {"type": "json_object"}}
    assert call["input"][0]["content"][1]["image_url"].startswith("data:image/png;base64,")


def test_provider_log_records_token_counts_without_response_text(monkeypatch, caplog):
    from types import SimpleNamespace

    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    response_text = json.dumps(STUB_DOCUMENT) + " PRIVATE RESPONSE CONTENT"
    response = Response(
        response_text.replace(" PRIVATE RESPONSE CONTENT", ""),
        usage=SimpleNamespace(
            input_tokens=123,
            output_tokens=45,
            output_tokens_details=SimpleNamespace(reasoning_tokens=7),
        ),
    )
    caplog.set_level(logging.INFO, logger="app.providers.openai_provider")
    provider(FakeClient([response])).extract(image())
    assert "input_tokens=123" in caplog.text
    assert "output_tokens=45" in caplog.text
    assert "reasoning_tokens=7" in caplog.text
    assert "PRIVATE RESPONSE CONTENT" not in caplog.text
    assert json.dumps(STUB_DOCUMENT) not in caplog.text


def test_missing_provider_token_counts_are_logged_as_na(monkeypatch, caplog):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    caplog.set_level(logging.INFO, logger="app.providers.openai_provider")
    provider(FakeClient([Response(json.dumps(STUB_DOCUMENT))])).extract(image())
    assert "input_tokens=n/a" in caplog.text
    assert "output_tokens=n/a" in caplog.text
    assert "reasoning_tokens=n/a" in caplog.text


def test_invalid_json_then_valid_retries_exactly_once(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    client = FakeClient(["{bad", json.dumps(STUB_DOCUMENT)])
    assert provider(client).extract(image()) == STUB_DOCUMENT
    assert len(client.responses.calls) == 2
    assert "corrected JSON only" in client.responses.calls[1]["input"][0]["content"][0]["text"]


def test_invalid_responses_twice_raise_provider_error(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    client = FakeClient(["{bad", "[]"])
    with pytest.raises(ProviderError, match="did not match"):
        provider(client).extract(image())
    assert len(client.responses.calls) == 2


def test_wrong_evidence_shape_repairs_with_collapsed_issues_and_example(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    wrong = json.loads(json.dumps(STUB_DOCUMENT))
    kpi = wrong["kpis"][0]
    wrong["kpis"] = [
        {**kpi, "id": f"kpi-{index}", "value": {**kpi["value"], "evidence": "visible_text"}}
        for index in range(8)
    ]
    client = FakeClient([json.dumps(wrong), json.dumps(STUB_DOCUMENT)])
    assert provider(client).extract(image()) == STUB_DOCUMENT
    assert len(client.responses.calls) == 2
    repair = client.responses.calls[1]["input"][0]["content"][0]["text"]
    assert repair.count("kpis.") <= 5
    assert "8 errors" in repair
    assert len(repair) <= 2000 + len(WORKED_EXAMPLE) + 500
    summary, example = repair.split("Worked example:", maxsplit=1)
    assert "visible_text" not in summary
    assert '"visible_text"' in example


def test_two_wrong_evidence_responses_expose_collapsed_issues(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    wrong = json.loads(json.dumps(STUB_DOCUMENT))
    kpi = wrong["kpis"][0]
    wrong["kpis"] = [
        {**kpi, "id": f"kpi-{index}", "value": {**kpi["value"], "evidence": "visible_text"}}
        for index in range(8)
    ]
    client = FakeClient([json.dumps(wrong), json.dumps(wrong)])
    with pytest.raises(ProviderError) as caught:
        provider(client).extract(image())
    assert len(client.responses.calls) == 2
    assert "8 errors" in caught.value.issues
    assert caught.value.issues.count("kpis.") <= 5
    assert len(caught.value.issues) <= 2000
    assert "visible_text" not in caught.value.issues


def test_single_validation_error_summary_has_one_path_and_message(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    wrong = json.loads(json.dumps(STUB_DOCUMENT))
    wrong["kpis"][0]["value"]["evidence"] = "visible_text"
    with pytest.raises(ProviderError) as caught:
        provider(FakeClient([json.dumps(wrong), json.dumps(wrong)])).extract(image())
    summary = caught.value.issues
    assert "kpis.0.value.estimated.evidence" in summary
    assert "valid dictionary" in summary
    assert "2 errors" not in summary and "8 errors" not in summary


def test_worked_example_validates_and_is_in_prompt():
    from app.schemas.dashboard import DashboardDocument

    assert DashboardDocument.model_validate(json.loads(WORKED_EXAMPLE))
    assert WORKED_EXAMPLE in EXTRACTION_PROMPT
    assert "every text field" in EXTRACTION_PROMPT.lower()
    assert "Estimating chart values" in EXTRACTION_PROMPT
    assert '"chart_type": "pie"' in WORKED_EXAMPLE
    assert '"chart_type": "bar"' in WORKED_EXAMPLE


def test_bare_string_series_name_repairs(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    invalid = json.loads(json.dumps(STUB_SERIES_NAMES))
    invalid["charts"][0]["series"][0]["name"] = "Actual"
    client = FakeClient([json.dumps(invalid), json.dumps(STUB_SERIES_NAMES)])
    assert provider(client).extract(image()) == STUB_SERIES_NAMES
    assert len(client.responses.calls) == 2


@pytest.mark.parametrize(
    "error_type",
    [
        AuthenticationError,
        PermissionDeniedError,
        RateLimitError,
        APITimeoutError,
        APIConnectionError,
    ],
)
def test_sdk_availability_errors_are_generic(monkeypatch, error_type):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    error = sdk_error(error_type, "secret fake-do-not-log")
    with pytest.raises(ProviderUnavailable) as caught:
        provider(FakeClient([error])).extract(image())
    assert "fake-do-not-log" not in str(caught.value)


def test_missing_key_and_model_are_generic(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ProviderUnavailable, match="The OpenAI API key is not configured"):
        OpenAIProvider(Settings(mode="live", model="test-model"), FakeClient([])).extract(image())
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    with pytest.raises(ProviderUnavailable, match="model is not configured"):
        OpenAIProvider(Settings(mode="live"), FakeClient([])).extract(image())


def test_fake_key_never_appears_in_logs_or_errors(monkeypatch, caplog):
    secret = "fake-key-value-xyz"
    monkeypatch.setenv("OPENAI_API_KEY", secret)
    caplog.set_level(logging.INFO)
    with pytest.raises(ProviderUnavailable) as caught:
        provider(FakeClient([sdk_error(RateLimitError, secret)])).extract(image())
    assert secret not in caplog.text
    assert secret not in str(caught.value)


def test_recorded_provider_hit_miss_and_hash_stability(tmp_path):
    config = Settings(fixtures_dir=str(tmp_path))
    first = image()
    second = image()
    digest = image_sha256(first)
    assert digest == image_sha256(second)
    (tmp_path / f"{digest}.json").write_text(
        json.dumps(
            {
                "image_sha256": digest,
                "model": "recorded",
                "effort": None,
                "recorded_at": "2026-12-22T00:00:00Z",
                "response": STUB_DOCUMENT,
            }
        ),
        encoding="utf-8",
    )
    assert RecordedProvider(config).extract(first) == STUB_DOCUMENT
    with pytest.raises(ProviderUnavailable, match="No recorded response"):
        RecordedProvider(config).extract(image("black"))


def test_factory_uses_mode():
    assert type(get_provider(Settings(mode="recorded"))) is RecordedProvider
    assert type(get_provider(Settings(mode="live", model="test-model"))) is OpenAIProvider


def test_live_mode_requires_model():
    config = Settings(mode="live")
    assert config.model is None


def test_request_timeout_defaults_to_180_seconds():
    assert Settings().request_timeout == 180


def test_provider_does_not_write_files(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake-do-not-log")
    monkeypatch.chdir(tmp_path)
    provider(FakeClient([json.dumps(STUB_DOCUMENT)])).extract(image())
    assert list(tmp_path.iterdir()) == []
