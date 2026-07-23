from __future__ import annotations

from datetime import datetime, timezone

from Core.ai_interaction import (
    AIInteractionRequest,
    AIInteractionService,
    ContentOrigin,
    InteractionPurpose,
    InteractionStatus,
)
from Core.ai_provider import (
    AIModel,
    AIProviderError,
    AIProviderRequest,
    AIProviderResponse,
    AIProviderService,
    ProviderAvailability,
    ProviderErrorCode,
    ProviderStatus,
)


class FakeProvider:
    provider_id = "fake"

    def __init__(self, *, availability: ProviderStatus = ProviderStatus.AVAILABLE, error: AIProviderError | None = None, invalid: bool = False) -> None:
        self._availability = availability
        self._error = error
        self._invalid = invalid
        self.received: AIProviderRequest | None = None

    def availability(self) -> ProviderAvailability:
        return ProviderAvailability(self.provider_id, self._availability)

    def list_models(self) -> tuple[AIModel, ...]:
        if self._error is not None and self._error.code is ProviderErrorCode.TIMEOUT:
            raise self._error
        return (AIModel(self.provider_id, "test-model"),)

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        self.received = request
        if self._error is not None:
            raise self._error
        return AIProviderResponse(
            "unexpected-id" if self._invalid else request.id,
            self.provider_id,
            request.model,
            "Generated test content",
            datetime.now(timezone.utc),
        )


def _interact(provider: FakeProvider, request: AIInteractionRequest | None = None):
    return AIInteractionService(AIProviderService((provider,))).interact(
        request or AIInteractionRequest("fake", "test-model", "Explain this", InteractionPurpose.EXPLAIN)
    )


def test_interaction_is_one_turn_explicit_and_marks_ai_generated_content() -> None:
    provider = FakeProvider()
    response = _interact(provider)

    assert response.status is InteractionStatus.SUCCESS
    assert response.content == "Generated test content"
    assert response.content_origin is ContentOrigin.AI_GENERATED
    assert response.purpose is InteractionPurpose.EXPLAIN
    assert provider.received is not None
    assert provider.received.prompt == "Explain this"


def test_interaction_reports_unavailable_provider_and_missing_model_without_generation() -> None:
    unavailable = FakeProvider(availability=ProviderStatus.UNAVAILABLE)
    unavailable_response = _interact(unavailable)
    assert unavailable_response.status is InteractionStatus.PROVIDER_UNAVAILABLE
    assert unavailable.received is None

    missing = FakeProvider()
    missing_response = _interact(missing, AIInteractionRequest("fake", "absent", "Hello"))
    assert missing_response.status is InteractionStatus.MODEL_NOT_FOUND
    assert missing.received is None


def test_interaction_distinguishes_timeout_and_invalid_provider_output() -> None:
    timeout = _interact(FakeProvider(error=AIProviderError("slow", code=ProviderErrorCode.TIMEOUT)))
    assert timeout.status is InteractionStatus.TIMEOUT
    assert timeout.reason == "slow"
    assert timeout.content is None
    assert timeout.content_origin is None

    invalid = _interact(FakeProvider(invalid=True))
    assert invalid.status is InteractionStatus.INVALID_RESPONSE
