from datetime import datetime, timedelta, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.records import (
    AccessScope,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.task_context import TaskContextFact, TaskContextScope


NOW = datetime(2026, 8, 1, 8, 0, tzinfo=timezone.utc)


def metadata(record_type: RecordType) -> RecordMetadata:
    return RecordMetadata(
        record_type=record_type,
        owner_id="owner-1",
        source="core-test",
        sensitivity=Sensitivity.NORMAL,
        retention=Retention.SESSION,
        provenance=Provenance("test-suite"),
        access_scope=AccessScope.PRIVATE,
        created_at=NOW,
    )


def test_state_becomes_sourced_noncanonical_observation() -> None:
    service = CognitionEvidenceService()
    statement = service.from_state(
        StateRecord(metadata(RecordType.STATE), {"network": "online"}, NOW, NOW + timedelta(minutes=1))
    )

    assert statement.kind is CognitionStatementKind.OBSERVATION
    assert statement.truth_status is CognitionTruthStatus.SOURCED
    assert statement.is_canonical is False
    assert statement.payload["network"] == "online"
    assert statement.evidence[0].source_kind is CognitionSourceKind.STATE_RECORD


def test_memory_is_sourced_but_not_promoted_to_fact() -> None:
    statement = CognitionEvidenceService().from_memory(
        MemoryRecord(metadata(RecordType.MEMORY), {"event": "opened"}, NOW)
    )

    assert statement.kind is CognitionStatementKind.MEMORY
    assert statement.truth_status is CognitionTruthStatus.SOURCED
    assert not statement.is_canonical


def test_knowledge_keeps_source_reference_and_confidence() -> None:
    statement = CognitionEvidenceService().from_knowledge(
        KnowledgeRecord(
            metadata(RecordType.KNOWLEDGE),
            {"calendar_name": "Naptár"},
            "platform-discovery:calendar",
            NOW,
            0.8,
        )
    )

    assert statement.confidence == 0.8
    assert statement.evidence[0].source_reference == "platform-discovery:calendar"
    assert statement.kind is CognitionStatementKind.KNOWLEDGE_ASSERTION


def test_context_fact_keeps_task_and_source_boundary() -> None:
    statement = CognitionEvidenceService().from_context_fact(
        TaskContextFact("workspace_name", "ALL-is-One", "workspace.orientation", TaskContextScope.WORKSPACE),
        task_id="task-1",
    )

    assert statement.kind is CognitionStatementKind.CONTEXT_ASSERTION
    assert statement.evidence[0].source_id == "task-1:workspace_name"
    assert statement.evidence[0].source == "workspace.orientation"


def test_inference_is_always_derived_and_noncanonical() -> None:
    source = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        0.7,
        NOW,
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"status": "likely_ready"},
        evidence=(source,),
        confidence=0.6,
    )

    assert statement.truth_status is CognitionTruthStatus.DERIVED
    assert not statement.is_canonical


def test_statement_cannot_exceed_weakest_evidence_confidence() -> None:
    source = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        0.5,
        NOW,
    )

    with pytest.raises(ValueError, match="weakest evidence"):
        CognitionEvidenceService().derive(
            kind=CognitionStatementKind.INFERENCE,
            payload={"status": "ready"},
            evidence=(source,),
            confidence=0.6,
        )


def test_provider_suggestion_requires_provider_evidence() -> None:
    local = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        1.0,
        NOW,
    )

    with pytest.raises(ValueError, match="provider-output evidence"):
        CognitionEvidenceService().derive(
            kind=CognitionStatementKind.PROVIDER_SUGGESTION,
            payload={"suggestion": "open_calendar"},
            evidence=(local,),
            confidence=0.7,
        )


def test_learning_proposal_requires_review_and_never_becomes_canonical() -> None:
    source = CognitionEvidenceReference(
        CognitionSourceKind.USER_STATEMENT,
        "turn-1",
        "interaction",
        0.9,
        NOW,
    )
    proposal = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.LEARNING_PROPOSAL,
        payload={"alias": "naptáram"},
        evidence=(source,),
        confidence=0.8,
    )

    assert proposal.truth_status is CognitionTruthStatus.PROPOSED
    assert proposal.requires_review_before_learning
    assert not proposal.is_canonical


def test_kind_and_truth_status_cannot_be_mislabelled() -> None:
    source = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        1.0,
        NOW,
    )

    with pytest.raises(ValueError, match="requires truth status"):
        CognitionStatement(
            CognitionStatementKind.INFERENCE,
            CognitionTruthStatus.SOURCED,
            {"status": "ready"},
            (source,),
            1.0,
        )


def test_diagnostic_does_not_expose_payload_values_or_source_reference() -> None:
    reference = CognitionEvidenceReference(
        CognitionSourceKind.KNOWLEDGE_RECORD,
        "knowledge-1",
        "core",
        0.9,
        NOW,
        source_reference="private-reference",
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"private_value": "secret"},
        evidence=(reference,),
        confidence=0.8,
    )

    assert "secret" not in repr(dict(statement.diagnostic()))
    assert "private-reference" not in repr(dict(reference.diagnostic()))
    assert statement.diagnostic()["payload_keys"] == ("private_value",)


def test_statement_metadata_is_immutable_and_diagnostic_lists_keys_only() -> None:
    reference = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        1.0,
        NOW,
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"status": "ready"},
        evidence=(reference,),
        confidence=1.0,
        metadata={"rule_id": "private-rule"},
    )

    assert statement.metadata["rule_id"] == "private-rule"
    assert statement.diagnostic()["metadata_keys"] == ("rule_id",)
    assert "private-rule" not in repr(dict(statement.diagnostic()))
    with pytest.raises(TypeError):
        statement.metadata["rule_id"] = "changed"
