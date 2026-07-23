"""Local-only Ollama implementation of the Core AI provider contract."""

from __future__ import annotations

import json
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


class LocalOllamaProvider:
    """Use only a loopback Ollama API; no cloud host or model mutation exists here."""

    provider_id = "ollama"

    def __init__(self, base_url: str = "http://127.0.0.1:11434/api", timeout: float = 30.0) -> None:
        parsed = urlparse(base_url)
        if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "::1", "localhost"}:
            raise ValueError("The first Ollama provider supports loopback HTTP endpoints only.")
        if timeout <= 0:
            raise ValueError("Ollama provider timeout must be positive.")
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    def availability(self) -> ProviderAvailability:
        try:
            self._request("GET", "/tags")
        except AIProviderError as error:
            return ProviderAvailability(self.provider_id, ProviderStatus.UNAVAILABLE, str(error))
        return ProviderAvailability(self.provider_id, ProviderStatus.AVAILABLE)

    def list_models(self) -> tuple[AIModel, ...]:
        payload = self._request("GET", "/tags")
        models = payload.get("models")
        if not isinstance(models, list):
            raise AIProviderError("Ollama returned an invalid model inventory.", code=ProviderErrorCode.INVALID_RESPONSE)
        result: list[AIModel] = []
        for item in models:
            if not isinstance(item, dict) or not isinstance(item.get("name"), str):
                raise AIProviderError("Ollama returned an invalid model entry.", code=ProviderErrorCode.INVALID_RESPONSE)
            details = item.get("details") if isinstance(item.get("details"), dict) else {}
            result.append(
                AIModel(
                    self.provider_id,
                    item["name"],
                    item.get("digest") if isinstance(item.get("digest"), str) else None,
                    tuple(item.get("capabilities", ())) if isinstance(item.get("capabilities"), list) else (),
                    details,
                )
            )
        return tuple(result)

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        if request.provider_id != self.provider_id:
            raise AIProviderError("The request provider does not match this adapter.")
        payload = self._request(
            "POST",
            "/generate",
            {"model": request.model, "prompt": request.prompt, "stream": False},
        )
        model = payload.get("model")
        content = payload.get("response")
        if not isinstance(model, str) or not isinstance(content, str) or payload.get("done") is not True:
            raise AIProviderError("Ollama returned an incomplete generation response.", code=ProviderErrorCode.INVALID_RESPONSE)
        return AIProviderResponse(
            request.id,
            self.provider_id,
            model,
            content,
            _response_time(payload.get("created_at")),
            {
                key: payload[key]
                for key in ("done_reason", "total_duration", "load_duration", "prompt_eval_count", "eval_count")
                if key in payload
            },
        )

    def _request(self, method: str, path: str, body: dict[str, object] | None = None) -> dict[str, Any]:
        request = Request(
            f"{self._base_url}{path}",
            data=None if body is None else json.dumps(body).encode("utf-8"),
            method=method,
            headers={"Accept": "application/json", **({"Content-Type": "application/json"} if body else {})},
        )
        try:
            with urlopen(request, timeout=self._timeout) as response:
                payload = json.load(response)
        except TimeoutError as error:
            raise AIProviderError("Local Ollama provider request timed out.", code=ProviderErrorCode.TIMEOUT) from error
        except (HTTPError, URLError, OSError) as error:
            raise AIProviderError("Local Ollama provider is unavailable.", code=ProviderErrorCode.UNAVAILABLE) from error
        except json.JSONDecodeError as error:
            raise AIProviderError("Ollama returned invalid JSON.", code=ProviderErrorCode.INVALID_RESPONSE) from error
        if not isinstance(payload, dict):
            raise AIProviderError("Ollama returned an invalid JSON document.", code=ProviderErrorCode.INVALID_RESPONSE)
        return payload


def _response_time(value: object) -> datetime:
    if isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if parsed.tzinfo is not None:
                return parsed
        except ValueError:
            pass
    return datetime.now(timezone.utc)
