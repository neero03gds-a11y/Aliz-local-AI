from pathlib import Path

from Core.cognition_escalation_gateway import CognitionGatewayStatus
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalogService
from Core.foundation_knowledge_cognition_router import FoundationKnowledgeCognitionRouter
from Core.foundation_knowledge_service import FoundationKnowledgeService
from Core.provider_escalation import EscalationDataClass, EscalationReason, ProviderEscalationPolicy, ProviderEscalationRequest, ProviderRoute


ROOT = Path(__file__).parent / "Knowledge"
PACKS = tuple(ROOT / f"foundation_knowledge_21_2{suffix}.json" for suffix in "abcdefghijklm")


def router() -> FoundationKnowledgeCognitionRouter:
    catalog = FoundationKnowledgeCatalogService().build(PACKS)
    return FoundationKnowledgeCognitionRouter(FoundationKnowledgeService(catalog))


def test_known_knowledge_answers_locally_with_provenance_and_audit() -> None:
    result = router().route("communication-clarify-before-action", locale="hu")
    assert result.local.is_locally_complete
    assert result.sufficiency.may_answer_locally
    assert result.gateway.status is CognitionGatewayStatus.LOCAL_COMPLETE
    assert result.provenance is not None
    assert result.provenance.entries[0].origin_kind == "system"
    assert result.audit.contains_payload is False
    assert result.diagnostic()["provider_called"] is False


def test_unknown_knowledge_is_negative_and_provider_escalation_is_consent_gated() -> None:
    request = ProviderEscalationRequest(
        EscalationReason.INSUFFICIENT_LOCAL_EVIDENCE, ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL, "openai", "model", user_consent=False,
    )
    result = router().route(
        "unknown:concept", escalation_request=request,
        escalation_policy=ProviderEscalationPolicy(require_remote_consent=True),
    )
    assert result.negative_knowledge is not None
    assert result.gateway.status is CognitionGatewayStatus.CONSENT_REQUIRED
    assert result.diagnostic()["provider_called"] is False


def test_unknown_knowledge_never_calls_allowed_provider_in_router() -> None:
    request = ProviderEscalationRequest(
        EscalationReason.INSUFFICIENT_LOCAL_EVIDENCE, ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL, "openai", "model", user_consent=True,
    )
    result = router().route(
        "unknown:concept", escalation_request=request,
        escalation_policy=ProviderEscalationPolicy(require_remote_consent=True),
    )
    assert result.gateway.status is CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED
    assert result.gateway.should_call_provider is True
    assert result.diagnostic()["provider_called"] is False
