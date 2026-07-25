"""One-turn AI interaction boundary; output remains non-authoritative data."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4

from Core.ai_provider import (
    AIProviderError,
    AIProviderRequest,
    AIProviderService,
    ProviderErrorCode,
    ProviderNotFoundError,
    ProviderStatus,
)


class InteractionPurpose(StrEnum):
    CHAT = "chat"
    SUMMARIZE = "summarize"
    EXPLAIN = "explain"
    TRANSLATE = "translate"
    ANALYZE = "analyze"


class InteractionStatus(StrEnum):
    SUCCESS = "success"
    TIMEOUT = "timeout"
    PROVIDER_UNAVAILABLE = "provider_unavailable"
    MODEL_NOT_FOUND = "model_not_found"
    INVALID_RESPONSE = "invalid_response"
    REMOTE_TRANSMISSION_DENIED = "remote_transmission_denied"
    SESSION_RESTRICTED = "session_restricted"


class ContentOrigin(StrEnum):
    AI_GENERATED = "ai_generated"


@dataclass(frozen=True, slots=True)
class AIInteractionRequest:
    provider_id: str
    model: str
    user_text: str
    purpose: InteractionPurpose = InteractionPurpose.CHAT
    id: str = field(default_factory=lambda: str(uuid4()))
    requested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.model.strip() or not self.user_text.strip():
            raise ValueError("AI interactions require a provider, model and non-empty user text.")
        if self.requested_at.tzinfo is None:
            raise ValueError("AI interaction times must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class AIInteractionResponse:
    interaction_id: str
    provider_id: str
    model: str
    purpose: InteractionPurpose
    status: InteractionStatus
    completed_at: datetime
    content: str | None = None
    content_origin: ContentOrigin | None = None
    reason: str | None = None

    def __post_init__(self) -> None:
        if self.completed_at.tzinfo is None:
            raise ValueError("AI interaction completion times must be timezone-aware.")
        if self.status is InteractionStatus.SUCCESS:
            if not self.content or self.content_origin is not ContentOrigin.AI_GENERATED:
                raise ValueError("Successful AI interaction responses require AI-generated content.")
        elif self.content is not None or self.content_origin is not None:
            raise ValueError("Failed AI interaction responses cannot carry generated content.")


class AIInteractionService:
    """Bridge one explicit user request to one provider request without side effects."""

    def __init__(self, providers: AIProviderService) -> None:
        self._providers = providers

    def interact(self, request: AIInteractionRequest) -> AIInteractionResponse:
        try:
            availability = self._providers.availability(request.provider_id)
            if availability.status is not ProviderStatus.AVAILABLE:
                return self._failure(
                    request,
                    InteractionStatus.PROVIDER_UNAVAILABLE,
                    availability.reason or InteractionStatus.PROVIDER_UNAVAILABLE.value,
                )
            models = self._providers.list_models(request.provider_id)
        except ProviderNotFoundError:
            return self._failure(request, InteractionStatus.PROVIDER_UNAVAILABLE)
        except AIProviderError as error:
            return self._failure(request, self._status_for(error), str(error))

        if request.model not in {model.name for model in models}:
            return self._failure(request, InteractionStatus.MODEL_NOT_FOUND)

        try:
            provider_response = self._providers.generate(
                AIProviderRequest(request.provider_id, request.model, request.user_text, id=request.id)
            )
        except AIProviderError as error:
            return self._failure(request, self._status_for(error), str(error))

        if (
            provider_response.request_id != request.id
            or provider_response.provider_id != request.provider_id
            or provider_response.model != request.model
            or not provider_response.content.strip()
        ):
            return self._failure(request, InteractionStatus.INVALID_RESPONSE)
        return AIInteractionResponse(
            request.id,
            request.provider_id,
            request.model,
            request.purpose,
            InteractionStatus.SUCCESS,
            provider_response.completed_at,
            provider_response.content,
            ContentOrigin.AI_GENERATED,
        )

    @staticmethod
    def _status_for(error: AIProviderError) -> InteractionStatus:
        if error.code is ProviderErrorCode.TIMEOUT:
            return InteractionStatus.TIMEOUT
        if error.code is ProviderErrorCode.INVALID_RESPONSE:
            return InteractionStatus.INVALID_RESPONSE
        return InteractionStatus.PROVIDER_UNAVAILABLE

    @staticmethod
    def _failure(
        request: AIInteractionRequest,
        status: InteractionStatus,
        reason: str | None = None,
    ) -> AIInteractionResponse:
        return AIInteractionResponse(
            request.id,
            request.provider_id,
            request.model,
            request.purpose,
            status,
            datetime.now(timezone.utc),
            reason=reason or status.value,
        )
