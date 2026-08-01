from datetime import datetime, timezone

import pytest

from Core.ai_interaction import (
    AIInteractionResponse,
    ContentOrigin,
    InteractionPurpose,
    InteractionStatus,
)
from Core.cognition_escalation_gateway import CognitionEscalationGateway
from Core.cognition_interaction_contract import CognitionInteractionContractService
from Core.cognition_orchestrator import LocalCognitionOrchestrator
from Core.origin_attribution import CognitionOriginKind
from Core.provider_escalation import (
    EscalationDataClass,
    EscalationReason,
    ProviderEscalationPolicy,
    ProviderEscalationRequest,
    ProviderRoute,
)
from Core.provider_result_ingestion import ProviderResultIngestionService


NOW = datetime(2026, 8, 1, 23, 0, tzinfo=timezone.utc)


def gateway(*, consent=True):
    local = LocalCognitionOrchestrator().respond(())
    request = ProviderEscalationRequest(
        EscalationReason.INSUFFICIENT_LOCAL_EVIDENCE,
        ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL,
        "openai",
        "language-model",
        consent,
    )
    return CognitionEscalationGateway().route(
        local, escalation_request=request, policy=ProviderEscalationPolicy()
    )


def response(**changes):
    values = {
        "interaction_id": "interaction-1",
        "provider_id": "openai",
        "model": "language-model",
        "purpose": InteractionPurpose.CHAT,
        "status": InteractionStatus.SUCCESS,
        "completed_at": NOW,
        "content": "A provider által javasolt válasz.",
        "content_origin": ContentOrigin.AI_GENERATED,
    }
    values.update(changes)
    return AIInteractionResponse(**values)


def test_allowed_provider_result_becomes_untrusted_ai_attributed_statement() -> None:
    ingested = ProviderResultIngestionService().ingest(
        gateway=gateway(), response=response(), model_version="2026-08"
    )

    assert ingested.statement.truth_status.value == "untrusted"
    assert ingested.attribution.origin.kind is CognitionOriginKind.AI
    assert ingested.attribution.origin.model_version == "2026-08"
    assert not ingested.is_canonical
    assert not ingested.is_human_origin


def test_ingested_result_uses_normal_response_and_reflection_chain() -> None:
    ingested = ProviderResultIngestionService().ingest(
        gateway=gateway(), response=response(), model_version="2026-08"
    )
    local = LocalCognitionOrchestrator().respond((ingested.statement,))
    final_gateway = CognitionEscalationGateway().route(local)
    view = CognitionInteractionContractService().build(
        final_gateway, origin_kinds=(CognitionOriginKind.AI,)
    )

    assert local.is_locally_complete
    assert view.origin_kinds == (CognitionOriginKind.AI,)
    assert view.segments[0].kind.value == "uncertainty"
    assert view.message.startswith("Nem ellenőrzött állítás")


def test_result_requires_allowed_handoff_and_exact_provider_model() -> None:
    service = ProviderResultIngestionService()
    with pytest.raises(ValueError, match="explicitly allowed"):
        service.ingest(
            gateway=gateway(consent=False), response=response(), model_version="2026-08"
        )
    with pytest.raises(ValueError, match="match the allowed provider and model"):
        service.ingest(
            gateway=gateway(),
            response=response(model="other-model"),
            model_version="2026-08",
        )


def test_failed_or_oversized_result_is_rejected() -> None:
    service = ProviderResultIngestionService(max_content_length=20)
    failed = AIInteractionResponse(
        "interaction-1",
        "openai",
        "language-model",
        InteractionPurpose.CHAT,
        InteractionStatus.TIMEOUT,
        NOW,
        reason="timeout",
    )
    with pytest.raises(ValueError, match="successful"):
        service.ingest(gateway=gateway(), response=failed, model_version="2026-08")
    with pytest.raises(ValueError, match="bounded cognition response length"):
        service.ingest(gateway=gateway(), response=response(), model_version="2026-08")


def test_model_version_is_mandatory() -> None:
    with pytest.raises(ValueError, match="explicit model version"):
        ProviderResultIngestionService().ingest(
            gateway=gateway(), response=response(), model_version=""
        )
