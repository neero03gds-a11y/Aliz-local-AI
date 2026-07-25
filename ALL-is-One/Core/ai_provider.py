"""Platform-neutral, explicit AI provider contracts."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping, Protocol
from uuid import uuid4


class ProviderStatus(StrEnum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    ERROR = "error"


class ProviderErrorCode(StrEnum):
    UNAVAILABLE = "unavailable"
    TIMEOUT = "timeout"
    INVALID_RESPONSE = "invalid_response"
    REQUEST_FAILED = "request_failed"


class AIProviderError(RuntimeError):
    """An explicit provider call could not safely produce a response."""

    def __init__(self, message: str, *, code: ProviderErrorCode = ProviderErrorCode.REQUEST_FAILED) -> None:
        super().__init__(message)
        self.code = code


class ProviderNotFoundError(AIProviderError):
    """The caller requested an unregistered provider identifier."""


@dataclass(frozen=True, slots=True)
class ProviderAvailability:
    provider_id: str
    status: ProviderStatus
    reason: str | None = None


@dataclass(frozen=True, slots=True)
class AIModel:
    provider_id: str
    name: str
    digest: str | None = None
    capabilities: tuple[str, ...] = ()
    details: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.name.strip():
            raise ValueError("AI model requires a provider and model name.")
        object.__setattr__(self, "details", MappingProxyType(dict(self.details)))


@dataclass(frozen=True, slots=True)
class AIProviderRequest:
    provider_id: str
    model: str
    prompt: str
    id: str = field(default_factory=lambda: str(uuid4()))
    requested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.model.strip() or not self.prompt.strip():
            raise ValueError("AI requests require a provider, model and non-empty prompt.")
        if self.requested_at.tzinfo is None:
            raise ValueError("AI request times must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class AIProviderResponse:
    request_id: str
    provider_id: str
    model: str
    content: str
    completed_at: datetime
    metadata: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.completed_at.tzinfo is None:
            raise ValueError("AI response times must be timezone-aware.")
        object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))


class AIProvider(Protocol):
    """A model capability source; it never owns Core decisions or tasks."""

    @property
    def provider_id(self) -> str: ...

    def availability(self) -> ProviderAvailability: ...

    def list_models(self) -> tuple[AIModel, ...]: ...

    def generate(self, request: AIProviderRequest) -> AIProviderResponse: ...


class AIProviderService:
    """Explicit provider dispatch with no automatic selection or fallback."""

    def __init__(self, providers: tuple[AIProvider, ...] = ()) -> None:
        self._providers = {provider.provider_id: provider for provider in providers}
        if len(self._providers) != len(providers):
            raise ValueError("AI provider identifiers must be unique.")

    def availability(self, provider_id: str) -> ProviderAvailability:
        return self._get(provider_id).availability()

    @property
    def provider_ids(self) -> tuple[str, ...]:
        """Configured provider identifiers; never a remote provider inventory."""
        return tuple(self._providers)

    def list_models(self, provider_id: str) -> tuple[AIModel, ...]:
        return self._get(provider_id).list_models()

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        return self._get(request.provider_id).generate(request)

    def _get(self, provider_id: str) -> AIProvider:
        provider = self._providers.get(provider_id)
        if provider is None:
            raise ProviderNotFoundError(f"AI provider is not configured: {provider_id}")
        return provider
