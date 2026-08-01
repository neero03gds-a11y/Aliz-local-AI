from datetime import datetime, timezone

import pytest

from Core.ai_interaction import AIInteractionResponse, ContentOrigin, InteractionPurpose, InteractionStatus
from Core.cognition_audit import CognitionAuditEvent, CognitionAuditEventKind
from Core.cognition_clarification import ClarificationReason, CognitionClarificationService
from Core.cognition_escalation_gateway import CognitionEscalationGateway
from Core.cognition_orchestrator import LocalCognitionOrchestrator
from Core.cognition_sufficiency import (
    CognitionSufficiencyPolicy,
    CognitionSufficiencyService,
    SufficiencyStatus,
)
from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.origin_attribution import (
    AIOrigin,
    OriginProfile,
    StatementOriginAttribution,
    SystemOrigin,
)
from Core.provider_comparison import ProviderComparisonService
from Core.provider_escalation import (
    EscalationDataClass,
    EscalationReason,
    ProviderEscalationPolicy,
    ProviderEscalationRequest,
    ProviderRoute,
)
from Core.provider_result_ingestion import ProviderResultIngestionService
from Core.response_provenance import ResponseProvenanceService


NOW = datetime(2026, 8, 2, 1, 0, tzinfo=timezone.utc)


def cognition_statement(*, truth=CognitionTruthStatus.SOURCED, confidence=0.9):
    kind = {
        CognitionTruthStatus.SOURCED: CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.DERIVED: CognitionStatementKind.INFERENCE,
        CognitionTruthStatus.UNTRUSTED: CognitionStatementKind.PROVIDER_SUGGESTION,
    }[truth]
    source_kind = CognitionSourceKind.PROVIDER_OUTPUT if truth is CognitionTruthStatus.UNTRUSTED else CognitionSourceKind.STATE_RECORD
    evidence = CognitionEvidenceReference(source_kind, "source-1", "test", confidence, NOW)
    return CognitionStatement(
        kind, truth, {"ready": True}, (evidence,), confidence, {"subject_id": "system.core"}
    )


def allowed_gateway():
    local = LocalCognitionOrchestrator().respond(())
    request = ProviderEscalationRequest(
        EscalationReason.LANGUAGE_ASSISTANCE,
        ProviderRoute.REMOTE,
        EscalationDataClass.NORMAL,
        "openai",
        "model",
        True,
    )
    return CognitionEscalationGateway().route(
        local, escalation_request=request, policy=ProviderEscalationPolicy()
    )


def provider_result(content, interaction_id, version):
    response = AIInteractionResponse(
        interaction_id,
        "openai",
        "model",
        InteractionPurpose.CHAT,
        InteractionStatus.SUCCESS,
        NOW,
        content,
        ContentOrigin.AI_GENERATED,
    )
    return ProviderResultIngestionService().ingest(
        gateway=allowed_gateway(), response=response, model_version=version
    )


def test_response_provenance_binds_verified_response_to_system_origin() -> None:
    statement = cognition_statement()
    result = LocalCognitionOrchestrator().respond((statement,))
    origins = OriginProfile(
        (StatementOriginAttribution(statement.statement_id, SystemOrigin("core", "1.0"), NOW),)
    )
    manifest = ResponseProvenanceService().build(
        response=result.response, reflection=result.reflection, origins=origins
    )

    assert manifest.entries[0].statement_id == statement.statement_id
    assert manifest.entries[0].origin_kind == "system"
    assert "ready" not in repr(dict(manifest.diagnostic()))


def test_provenance_rejects_missing_origin() -> None:
    statement = cognition_statement()
    result = LocalCognitionOrchestrator().respond((statement,))
    other = StatementOriginAttribution("other", AIOrigin("p", "m", "v"), NOW)
    with pytest.raises(ValueError, match="origin attribution"):
        ResponseProvenanceService().build(
            response=result.response,
            reflection=result.reflection,
            origins=OriginProfile((other,)),
        )


def test_sufficiency_policy_accepts_strong_fact_and_rejects_weak_or_untrusted() -> None:
    service = CognitionSufficiencyService()
    policy = CognitionSufficiencyPolicy()
    strong = LocalCognitionOrchestrator().respond((cognition_statement(confidence=0.9),))
    weak = LocalCognitionOrchestrator().respond((cognition_statement(confidence=0.4),))
    untrusted = LocalCognitionOrchestrator().respond(
        (cognition_statement(truth=CognitionTruthStatus.UNTRUSTED),)
    )

    assert service.evaluate(strong, policy=policy).status is SufficiencyStatus.SUFFICIENT
    assert service.evaluate(weak, policy=policy).status is SufficiencyStatus.INSUFFICIENT
    assert service.evaluate(untrusted, policy=policy).status is SufficiencyStatus.INSUFFICIENT


def test_clarification_is_bounded_and_localized() -> None:
    request = CognitionClarificationService().prepare(
        reason=ClarificationReason.AMBIGUOUS_TARGET,
        required_field="target.application",
        options=("Calendar", "Google Calendar"),
    )
    assert request.prompt == "Több lehetséges cél van; kérlek, válassz."
    assert len(request.options) == 2
    with pytest.raises(ValueError, match="symbolic identifiers"):
        CognitionClarificationService().prepare(
            reason=ClarificationReason.MISSING_INFORMATION,
            required_field="/private/path",
        )


def test_provider_comparison_preserves_sources_and_selects_no_winner() -> None:
    first = provider_result("first", "interaction-1", "v1")
    second = provider_result("second", "interaction-2", "v2")
    comparison = ProviderComparisonService().compare((first, second))

    assert comparison.has_content_difference
    assert comparison.selected_winner is None
    assert tuple(item.model_version for item in comparison.entries) == ("v1", "v2")


def test_provider_comparison_requires_multiple_distinct_suggestions() -> None:
    first = provider_result("first", "interaction-1", "v1")
    with pytest.raises(ValueError, match="at least two"):
        ProviderComparisonService().compare((first,))


def test_audit_event_contains_references_but_no_payload() -> None:
    event = CognitionAuditEvent(
        CognitionAuditEventKind.PROVIDER_RESULT_INGESTED,
        "interaction-1",
        ("statement-1", "evidence-1"),
        occurred_at=NOW,
    )
    assert not event.contains_payload
    assert not hasattr(event, "content")


def test_audit_event_rejects_duplicate_related_ids() -> None:
    with pytest.raises(ValueError, match="must be unique"):
        CognitionAuditEvent(
            CognitionAuditEventKind.LOCAL_RESPONSE,
            "response-1",
            ("same", "same"),
            occurred_at=NOW,
        )
