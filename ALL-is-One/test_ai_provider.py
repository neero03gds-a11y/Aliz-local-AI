from __future__ import annotations

import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from typing import Any

from Core.ai_provider import (
    AIProviderError,
    AIProviderRequest,
    AIProviderResponse,
    AIProviderService,
    ProviderNotFoundError,
    ProviderStatus,
)
from Platform.ollama_provider import LocalOllamaProvider


class _OllamaHandler(BaseHTTPRequestHandler):
    received_generate: dict[str, Any] | None = None

    def do_GET(self) -> None:  # noqa: N802 - HTTP server callback name
        if self.path != "/api/tags":
            self.send_error(404)
            return
        self._json(
            {
                "models": [
                    {
                        "name": "test-model:latest",
                        "digest": "sha256:test",
                        "details": {"family": "test"},
                    }
                ]
            }
        )

    def do_POST(self) -> None:  # noqa: N802 - HTTP server callback name
        if self.path != "/api/generate":
            self.send_error(404)
            return
        length = int(self.headers["Content-Length"])
        type(self).received_generate = json.loads(self.rfile.read(length))
        self._json(
            {
                "model": "test-model:latest",
                "created_at": "2026-07-23T09:00:00Z",
                "response": "Local test response",
                "done": True,
                "eval_count": 4,
            }
        )

    def _json(self, body: dict[str, object]) -> None:
        encoded = json.dumps(body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, _format: str, *_args: object) -> None:
        pass


class LocalOllamaTestServer:
    def __enter__(self) -> str:
        _OllamaHandler.received_generate = None
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _OllamaHandler)
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        return f"http://127.0.0.1:{self.server.server_port}/api"

    def __exit__(self, *_exception: object) -> None:
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()


def test_local_ollama_provider_lists_and_generates_using_explicit_loopback_request() -> None:
    with LocalOllamaTestServer() as base_url:
        provider = LocalOllamaProvider(base_url)

        assert provider.availability().status is ProviderStatus.AVAILABLE
        models = provider.list_models()
        assert models[0].provider_id == "ollama"
        assert models[0].name == "test-model:latest"

        request = AIProviderRequest("ollama", "test-model:latest", "Hello")
        response = provider.generate(request)

        assert response.request_id == request.id
        assert response.content == "Local test response"
        assert response.completed_at == datetime(2026, 7, 23, 9, 0, tzinfo=timezone.utc)
        assert _OllamaHandler.received_generate == {
            "model": "test-model:latest",
            "prompt": "Hello",
            "stream": False,
        }


def test_local_ollama_provider_is_loopback_only_and_unavailable_services_are_explicit() -> None:
    try:
        LocalOllamaProvider("https://example.com/api")
    except ValueError:
        pass
    else:
        raise AssertionError("The local provider must reject non-loopback endpoints.")

    provider = LocalOllamaProvider("http://127.0.0.1:1/api", timeout=0.1)
    assert provider.availability().status is ProviderStatus.UNAVAILABLE
    try:
        provider.list_models()
    except AIProviderError:
        pass
    else:
        raise AssertionError("An unavailable service must not produce a model inventory.")


def test_provider_service_requires_an_explicit_known_provider() -> None:
    with LocalOllamaTestServer() as base_url:
        service = AIProviderService((LocalOllamaProvider(base_url),))
        assert service.generate(AIProviderRequest("ollama", "test-model:latest", "Hello")).content
        try:
            service.list_models("unknown")
        except ProviderNotFoundError:
            pass
        else:
            raise AssertionError("Provider dispatch must never select a fallback automatically.")
