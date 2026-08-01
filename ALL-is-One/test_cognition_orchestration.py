from datetime import datetime, timezone

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.cognition_escalation_gateway import (
    CognitionEscalationGateway,
    CognitionGatewayStatus,
)
from Core.cognition_interaction_contract import (
    CognitionInteractionContractService,
    CognitionInteractionStatus,
    CognitionUserAction,
)
from Core.cognition_orchestrator import (
    CognitionOrchestrationStatus,
    LocalCognitionOrchestrator,
)
from Core.origin_attribution import CognitionOriginKind
from Core.provider_escalation import (
    EscalationDataClass,
    EscalationReason,
    ProviderEscalationPolicy,
    ProviderEscalationRequest,
    ProviderRoute,
)
from Core.response_composition import ResponseLanguage


NOW = datetime(2026, 8, 1, 22, 0, tzinfo=timezone.utc)


def statement() -> CognitionStatement:
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.STATE_RECORD,
        "state-1",
        "core",
        1.0,
        NOW,
    )
    return CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"ready": True},
        (evidence,),
        1.0,
        {"subject_id": "system.core"},
    )


def escalation(consent=False):
    return ProviderEscalationRequest(
        EscalationReason.INSUFFICIENT_LOCAL_EVIDENCE,
        ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL,
        "openai",
        "language-model",
        consent,
    )


def test_verified_local_response_bypasses_provider_handoff() -> None:
    local = LocalCognitionOrchestrator().respond((statement(),))
    gateway = CognitionEscalationGateway().route(
        local,
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
    )
    view = CognitionInteractionContractService().build(gateway)

    assert local.status is CognitionOrchestrationStatus.LOCAL_RESPONSE
    assert gateway.status is CognitionGatewayStatus.LOCAL_COMPLETE
    assert not gateway.should_call_provider
    assert view.status is CognitionInteractionStatus.ANSWER
    assert view.required_user_action is CognitionUserAction.NONE
    assert "Ellenőrzött tény" in view.message


def test_insufficient_local_input_requests_remote_consent() -> None:
    local = LocalCognitionOrchestrator().respond(())
    gateway = CognitionEscalationGateway().route(
        local,
        escalation_request=escalation(False),
        policy=ProviderEscalationPolicy(),
    )
    view = CognitionInteractionContractService().build(
        gateway, origin_kinds=(CognitionOriginKind.SYSTEM,)
    )

    assert local.status is CognitionOrchestrationStatus.INSUFFICIENT_INPUT
    assert gateway.status is CognitionGatewayStatus.CONSENT_REQUIRED
    assert view.status is CognitionInteractionStatus.WAITING_FOR_CONSENT
    assert view.required_user_action is CognitionUserAction.REMOTE_CONSENT
    assert gateway.called_provider is False


def test_consent_allows_handoff_but_gateway_never_calls_provider() -> None:
    local = LocalCognitionOrchestrator().respond(())
    gateway = CognitionEscalationGateway().route(
        local,
        escalation_request=escalation(True),
        policy=ProviderEscalationPolicy(),
    )
    view = CognitionInteractionContractService().build(
        gateway, origin_kinds=(CognitionOriginKind.SYSTEM, CognitionOriginKind.AI)
    )

    assert gateway.status is CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED
    assert gateway.should_call_provider
    assert not gateway.called_provider
    assert view.status is CognitionInteractionStatus.PROVIDER_HANDOFF_READY
    assert view.origin_kinds == (CognitionOriginKind.AI, CognitionOriginKind.SYSTEM)


def test_missing_escalation_policy_returns_needs_context() -> None:
    local = LocalCognitionOrchestrator().respond(())
    gateway = CognitionEscalationGateway().route(local)
    view = CognitionInteractionContractService().build(gateway)

    assert gateway.status is CognitionGatewayStatus.ESCALATION_DENIED
    assert view.status is CognitionInteractionStatus.NEEDS_CONTEXT
    assert view.required_user_action is CognitionUserAction.ADDITIONAL_CONTEXT


def test_english_interaction_state_is_available() -> None:
    local = LocalCognitionOrchestrator().respond(())
    gateway = CognitionEscalationGateway().route(local)
    view = CognitionInteractionContractService().build(
        gateway, language=ResponseLanguage.ENGLISH
    )
    assert view.message == "There is not enough verified local information to answer."


def test_interaction_diagnostic_hides_human_message() -> None:
    local = LocalCognitionOrchestrator().respond((statement(),))
    gateway = CognitionEscalationGateway().route(local)
    view = CognitionInteractionContractService().build(gateway)
    diagnostic = dict(view.diagnostic())

    assert view.message not in repr(diagnostic)
    assert diagnostic["segment_kinds"] == ("fact",)
