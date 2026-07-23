"""Explicit OpenAI Responses API adapter behind the Core provider contract."""

from __future__ import annotations

import json
from collections.abc import Callable
from datetime import datetime, timezone
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from Core.ai_provider import (
    AIModel,
    AIProviderError,
    AIProviderRequest,
    AIProviderResponse,
    ProviderAvailability,
    ProviderErrorCode,
    ProviderStatus,
)
from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore


class OpenAIProvider:
    """A remote language provider with no autonomous routing, tools or state."""

    provider_id = "openai"

    def __init__(
        self,
        models: tuple[str, ...],
        *,
        endpoint: str = "https://api.openai.com/v1",
        credential_store: MacOSRemoteProviderCredentialStore | None = None,
        timeout: float = 60.0,
        transport: Callable[[Request, float], dict[str, Any]] | None = None,
    ) -> None:
        parsed = urlparse(endpoint)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("OpenAI provider requires an HTTPS endpoint.")
        if not models or any(not model.strip() for model in models):
            raise ValueError("OpenAI provider requires one or more explicit permitted models.")
        if len(set(models)) != len(models):
            raise ValueError("OpenAI provider model names must be unique.")
        if timeout <= 0:
            raise ValueError("OpenAI provider timeout must be positive.")
        self._models = tuple(models)
        self._endpoint = endpoint.rstrip("/")
        self._credential_store = credential_store or MacOSRemoteProviderCredentialStore()
        self._timeout = timeout
        self._transport = transport or _urlopen_json

    def availability(self) -> ProviderAvailability:
        try:
            available = self._credential_store.has_credential(self.provider_id)
        except RuntimeError as error:
            return ProviderAvailability(self.provider_id, ProviderStatus.ERROR, str(error))
        if not available:
            return ProviderAvailability(self.provider_id, ProviderStatus.UNAVAILABLE, "OpenAI credential is not configured.")
        return ProviderAvailability(self.provider_id, ProviderStatus.AVAILABLE)

    def list_models(self) -> tuple[AIModel, ...]:
        """Return only the locally permitted model list; do not query remote inventory."""
        return tuple(AIModel(self.provider_id, model, capabilities=("text_generation",)) for model in self._models)

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        if request.provider_id != self.provider_id:
            raise AIProviderError("The request provider does not match this adapter.")
        if request.model not in self._models:
            raise AIProviderError("The selected OpenAI model is not permitted by this adapter.")
        credential = self._credential_store.get_credential(self.provider_id)
        if credential is None:
            raise AIProviderError("OpenAI credential is unavailable.", code=ProviderErrorCode.UNAVAILABLE)

        payload = self._request(request, credential)
        model = payload.get("model")
        content = _output_text(payload)
        if payload.get("status") != "completed" or not isinstance(model, str) or not content:
            raise AIProviderError("OpenAI returned an incomplete response.", code=ProviderErrorCode.INVALID_RESPONSE)
        return AIProviderResponse(
            request.id,
            self.provider_id,
            model,
            content,
            datetime.now(timezone.utc),
            {
                key: payload[key]
                for key in ("id", "status")
                if isinstance(payload.get(key), str)
            },
        )

    def _request(self, request: AIProviderRequest, credential: str) -> dict[str, Any]:
        body = {
            "model": request.model,
            "input": [
                {
                    "role": "user",
                    "content": [{"type": "input_text", "text": request.prompt}],
                }
            ],
            # The ALL-is-One Core keeps this first remote interaction stateless.
            "store": False,
        }
        http_request = Request(
            f"{self._endpoint}/responses",
            data=json.dumps(body).encode("utf-8"),
            method="POST",
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {credential}",
                "X-Client-Request-Id": request.id,
            },
        )
        try:
            return self._transport(http_request, self._timeout)
        except TimeoutError as error:
            raise AIProviderError("OpenAI provider request timed out.", code=ProviderErrorCode.TIMEOUT) from error
        except HTTPError as error:
            raise AIProviderError(
                f"OpenAI provider request failed with HTTP status {error.code}.",
                code=ProviderErrorCode.UNAVAILABLE if error.code in {408, 429, 500, 502, 503, 504} else ProviderErrorCode.REQUEST_FAILED,
            ) from error
        except (URLError, OSError) as error:
            raise AIProviderError("OpenAI provider is unavailable.", code=ProviderErrorCode.UNAVAILABLE) from error
        except (TypeError, ValueError, json.JSONDecodeError) as error:
            raise AIProviderError("OpenAI returned an invalid response.", code=ProviderErrorCode.INVALID_RESPONSE) from error


def _urlopen_json(request: Request, timeout: float) -> dict[str, Any]:
    with urlopen(request, timeout=timeout) as response:
        payload = json.load(response)
    if not isinstance(payload, dict):
        raise ValueError("Response is not an object.")
    return payload


def _output_text(payload: dict[str, Any]) -> str | None:
    """Extract text only from completed assistant message content."""
    output = payload.get("output")
    if not isinstance(output, list):
        return None
    fragments: list[str] = []
    for item in output:
        if not isinstance(item, dict) or item.get("type") != "message" or item.get("role") != "assistant":
            continue
        content = item.get("content")
        if not isinstance(content, list):
            continue
        for part in content:
            if isinstance(part, dict) and part.get("type") == "output_text" and isinstance(part.get("text"), str):
                fragments.append(part["text"])
    text = "".join(fragments).strip()
    return text or None
