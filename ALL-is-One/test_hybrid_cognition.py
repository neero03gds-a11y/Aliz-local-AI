from datetime import datetime, timezone

from Core.ai_interaction import AIInteractionRequest, AIInteractionService, InteractionStatus
from Core.ai_provider import (
    AIModel,
    AIProviderRequest,
    AIProviderResponse,
    AIProviderService,
    ProviderAvailability,
    ProviderStatus,
)
from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.cognition_interaction_contract import CognitionInteractionStatus, CognitionUserAction
from Core.hybrid_cognition import HybridCognitionService, HybridCognitionStatus
from Core.origin_attribution import CognitionOriginKind
from Core.provider_escalation import (
    EscalationDataClass,
    EscalationReason,
    ProviderEscalationPolicy,
    ProviderEscalationRequest,
    ProviderRoute,
)


NOW = datetime(2026, 8, 2, 0, 0, tzinfo=timezone.utc)


class FakeProvider:
    provider_id = "openai"

    def __init__(self, available=True):
        self.available = available
        self.calls = 0

    def availability(self):
        return ProviderAvailability(
            self.provider_id,
            ProviderStatus.AVAILABLE if self.available else ProviderStatus.UNAVAILABLE,
        )

    def list_models(self):
        return (AIModel(self.provider_id, "language-model"),)

    def generate(self, request: AIProviderRequest):
        self.calls += 1
        return AIProviderResponse(
            request.id,
            request.provider_id,
            request.model,
            "Provider suggestion",
            NOW,
        )


def service(provider):
    return HybridCognitionService(
        AIInteractionService(AIProviderService((provider,)))
    )


def local_statement():
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.STATE_RECORD, "state-1", "core", 1.0, NOW
    )
    return CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"ready": True},
        (evidence,),
        1.0,
        {"subject_id": "system.core"},
    )


def escalation(consent):
    return ProviderEscalationRequest(
        EscalationReason.INSUFFICIENT_LOCAL_EVIDENCE,
        ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL,
        "openai",
        "language-model",
        consent,
    )


def ai_request():
    return AIInteractionRequest("openai", "language-model", "Help answer")


def test_local_response_has_priority_and_provider_is_not_called() -> None:
    provider = FakeProvider()
    result = service(provider).respond(
        (local_statement(),),
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
        ai_request=ai_request(),
        model_version="2026-08",
    )

    assert result.status is HybridCognitionStatus.LOCAL_RESPONSE
    assert provider.calls == 0
    assert not result.provider_was_called


def test_missing_consent_stops_before_provider_call() -> None:
    provider = FakeProvider()
    result = service(provider).respond(
        (),
        escalation_request=escalation(False),
        policy=ProviderEscalationPolicy(),
        ai_request=ai_request(),
        model_version="2026-08",
    )

    assert result.status is HybridCognitionStatus.WAITING_FOR_CONSENT
    assert result.view.required_user_action is CognitionUserAction.REMOTE_CONSENT
    assert provider.calls == 0


def test_authorized_round_trip_returns_ai_origin_uncertainty() -> None:
    provider = FakeProvider()
    result = service(provider).respond(
        (),
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
        ai_request=ai_request(),
        model_version="2026-08",
    )

    assert result.status is HybridCognitionStatus.PROVIDER_RESPONSE
    assert provider.calls == 1
    assert result.provider_was_called
    assert result.provider_attribution is not None
    assert result.provider_attribution.origin.kind is CognitionOriginKind.AI
    assert result.view.origin_kinds == (CognitionOriginKind.AI,)
    assert result.view.segments[0].kind.value == "uncertainty"


def test_provider_failure_returns_retry_without_generated_content() -> None:
    provider = FakeProvider(available=False)
    result = service(provider).respond(
        (),
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
        ai_request=ai_request(),
        model_version="2026-08",
    )

    assert result.status is HybridCognitionStatus.PROVIDER_FAILED
    assert result.interaction_response is not None
    assert result.interaction_response.status is InteractionStatus.PROVIDER_UNAVAILABLE
    assert result.view.status is CognitionInteractionStatus.PROVIDER_FAILED
    assert result.view.required_user_action is CognitionUserAction.RETRY


def test_allowed_handoff_can_be_prepared_without_calling_provider() -> None:
    provider = FakeProvider()
    result = service(provider).respond(
        (),
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
    )
    assert result.status is HybridCognitionStatus.PROVIDER_HANDOFF_READY
    assert provider.calls == 0
