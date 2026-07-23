from __future__ import annotations

import json
from urllib.error import HTTPError

from Core.ai_provider import AIProviderError, AIProviderRequest, ProviderErrorCode, ProviderStatus
from Platform.openai_provider import OpenAIProvider


class FakeCredentialStore:
    def __init__(self, value: str | None = "test-key") -> None:
        self.value = value

    def has_credential(self, _provider_id: str) -> bool:
        return self.value is not None

    def get_credential(self, _provider_id: str) -> str | None:
        return self.value


def _completed_response(model: str = "gpt-5.6-sol") -> dict[str, object]:
    return {
        "id": "resp_test",
        "status": "completed",
        "model": model,
        "output": [
            {
                "type": "message",
                "role": "assistant",
                "content": [{"type": "output_text", "text": "Hello from OpenAI."}],
            }
        ],
    }


def test_openai_provider_uses_responses_api_without_remote_state_or_tools() -> None:
    captured: dict[str, object] = {}

    def transport(request, timeout: float):
        captured["url"] = request.full_url
        captured["timeout"] = timeout
        captured["headers"] = dict(request.header_items())
        captured["body"] = json.loads(request.data.decode("utf-8"))
        return _completed_response()

    provider = OpenAIProvider(("gpt-5.6-sol",), credential_store=FakeCredentialStore(), transport=transport)
    response = provider.generate(AIProviderRequest("openai", "gpt-5.6-sol", "Hello", id="request-123"))

    assert response.content == "Hello from OpenAI."
    assert response.metadata == {"id": "resp_test", "status": "completed"}
    assert captured["url"] == "https://api.openai.com/v1/responses"
    assert captured["timeout"] == 60.0
    assert captured["body"] == {
        "model": "gpt-5.6-sol",
        "input": [{"role": "user", "content": [{"type": "input_text", "text": "Hello"}]}],
        "store": False,
    }
    headers = captured["headers"]
    assert headers["Authorization"] == "Bearer test-key"
    assert headers["X-client-request-id"] == "request-123"


def test_openai_provider_availability_and_model_inventory_are_local_only() -> None:
    provider = OpenAIProvider(
        ("gpt-5.6-sol", "gpt-5.6-terra", "gpt-5.6-luna"),
        credential_store=FakeCredentialStore(None),
    )
    assert provider.availability().status is ProviderStatus.UNAVAILABLE
    assert tuple(model.name for model in provider.list_models()) == (
        "gpt-5.6-sol",
        "gpt-5.6-terra",
        "gpt-5.6-luna",
    )


def test_openai_provider_normalizes_http_errors_without_returning_body() -> None:
    def transport(_request, _timeout: float):
        raise HTTPError("https://api.openai.com/v1/responses", 401, "Unauthorized", {}, None)

    provider = OpenAIProvider(("gpt-5.6-sol",), credential_store=FakeCredentialStore(), transport=transport)
    try:
        provider.generate(AIProviderRequest("openai", "gpt-5.6-sol", "Hello"))
    except AIProviderError as error:
        assert error.code is ProviderErrorCode.REQUEST_FAILED
        assert str(error) == "OpenAI provider request failed with HTTP status 401."
    else:
        raise AssertionError("Expected a normalized OpenAI provider error.")
