from datetime import datetime, timedelta, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatementKind,
)
from Core.records import (
    AccessScope,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
    MemoryRecord,
)
from Core.semantic_state import (
    SemanticAssertionStatus,
    SemanticPredicateStatus,
    SemanticStateService,
)


NOW = datetime(2026, 8, 1, 10, 0, tzinfo=timezone.utc)


def state(value: str, *, valid_until: datetime | None = None) -> StateRecord:
    return StateRecord(
        RecordMetadata(
            RecordType.STATE,
            "owner-1",
            "platform-test",
            Sensitivity.NORMAL,
            Retention.SESSION,
            Provenance("platform-test"),
            AccessScope.PRIVATE,
            created_at=NOW,
        ),
        {"availability": value},
        NOW,
        valid_until,
    )


def evidence(*, confidence: float = 1.0, valid_until: datetime | None = None) -> CognitionEvidenceReference:
    return CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "fact-1",
        "test",
        confidence,
        NOW,
        valid_until=valid_until,
    )


def test_builds_resolved_semantic_state_from_sourced_statement() -> None:
    statement = CognitionEvidenceService().from_state(state("available"))
    snapshot = SemanticStateService().build(subject="calendar", statements=(statement,), now=NOW)

    assert snapshot.sourced_value("availability") == "available"
    assert snapshot.predicates["availability"].status is SemanticPredicateStatus.RESOLVED


def test_conflicting_sourced_values_remain_unresolved() -> None:
    service = CognitionEvidenceService()
    snapshot = SemanticStateService().build(
        subject="calendar",
        statements=(service.from_state(state("available")), service.from_state(state("unavailable"))),
        now=NOW,
    )

    assert snapshot.predicates["availability"].status is SemanticPredicateStatus.CONFLICTED
    assert snapshot.sourced_value("availability") is None


def test_identical_sourced_values_are_not_a_conflict() -> None:
    service = CognitionEvidenceService()
    snapshot = SemanticStateService().build(
        subject="calendar",
        statements=(service.from_state(state("available")), service.from_state(state("available"))),
        now=NOW,
    )

    assert snapshot.sourced_value("availability") == "available"


def test_boolean_and_integer_values_do_not_collapse_into_one_value() -> None:
    service = CognitionEvidenceService()
    first = service.from_state(
        StateRecord(metadata=state("available").metadata, payload={"value": True}, observed_at=NOW)
    )
    second = service.from_state(
        StateRecord(metadata=state("available").metadata, payload={"value": 1}, observed_at=NOW)
    )
    snapshot = SemanticStateService().build(subject="setting", statements=(first, second), now=NOW)

    assert snapshot.predicates["value"].status is SemanticPredicateStatus.CONFLICTED
    assert snapshot.sourced_value("value") is None


def test_memory_event_does_not_become_current_semantic_value() -> None:
    memory_metadata = RecordMetadata(
        RecordType.MEMORY,
        "owner-1",
        "memory-test",
        Sensitivity.NORMAL,
        Retention.SESSION,
        Provenance("memory-test"),
        AccessScope.PRIVATE,
        created_at=NOW,
    )
    statement = CognitionEvidenceService().from_memory(
        MemoryRecord(memory_metadata, {"availability": "available"}, NOW)
    )
    snapshot = SemanticStateService().build(subject="calendar", statements=(statement,), now=NOW)

    assert snapshot.predicates["availability"].status is SemanticPredicateStatus.HISTORICAL_ONLY
    assert snapshot.sourced_value("availability") is None


def test_expired_evidence_cannot_resolve_a_value() -> None:
    statement = CognitionEvidenceService().from_state(state("available", valid_until=NOW + timedelta(seconds=1)))
    snapshot = SemanticStateService().build(
        subject="calendar",
        statements=(statement,),
        now=NOW + timedelta(seconds=2),
    )

    assertion = snapshot.predicates["availability"].assertions[0]
    assert assertion.status is SemanticAssertionStatus.EXPIRED
    assert snapshot.predicates["availability"].status is SemanticPredicateStatus.EXPIRED_ONLY
    assert snapshot.sourced_value("availability") is None


def test_inference_never_resolves_as_sourced_value() -> None:
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"availability": "likely_available"},
        evidence=(evidence(confidence=0.8),),
        confidence=0.7,
    )
    snapshot = SemanticStateService().build(subject="calendar", statements=(statement,), now=NOW)

    assert snapshot.predicates["availability"].status is SemanticPredicateStatus.DERIVED_ONLY
    assert snapshot.sourced_value("availability") is None


def test_provider_output_is_explicitly_untrusted_only() -> None:
    provider_evidence = CognitionEvidenceReference(
        CognitionSourceKind.PROVIDER_OUTPUT,
        "response-1",
        "openai:gpt-test",
        0.8,
        NOW,
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.PROVIDER_SUGGESTION,
        payload={"application": "Calendar"},
        evidence=(provider_evidence,),
        confidence=0.7,
    )
    snapshot = SemanticStateService().build(subject="request", statements=(statement,), now=NOW)

    assert snapshot.predicates["application"].status is SemanticPredicateStatus.UNTRUSTED_ONLY
    assert snapshot.sourced_value("application") is None


def test_learning_proposal_remains_proposed_only() -> None:
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.LEARNING_PROPOSAL,
        payload={"alias": "naptáram"},
        evidence=(evidence(confidence=0.9),),
        confidence=0.8,
    )
    snapshot = SemanticStateService().build(subject="owner", statements=(statement,), now=NOW)

    assert snapshot.predicates["alias"].status is SemanticPredicateStatus.PROPOSED_ONLY
    assert snapshot.sourced_value("alias") is None


def test_diagnostic_exposes_predicates_and_conflicts_but_not_values() -> None:
    service = CognitionEvidenceService()
    snapshot = SemanticStateService().build(
        subject="calendar",
        statements=(service.from_state(state("available")), service.from_state(state("unavailable"))),
        now=NOW,
    )
    diagnostic = dict(snapshot.diagnostic())

    assert diagnostic["statuses"]["availability"] == "conflicted"
    assert "available" not in repr(diagnostic)
    assert "unavailable" not in repr(diagnostic)


def test_semantic_state_rejects_nested_or_collection_values() -> None:
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"applications": ["Calendar"]},
        evidence=(evidence(),),
        confidence=1.0,
    )

    with pytest.raises(ValueError, match="scalar values only"):
        SemanticStateService().build(subject="system", statements=(statement,), now=NOW)


def test_semantic_state_requires_timezone_aware_snapshot_time() -> None:
    statement = CognitionEvidenceService().from_state(state("available"))

    with pytest.raises(ValueError, match="timezone-aware"):
        SemanticStateService().build(
            subject="calendar",
            statements=(statement,),
            now=datetime(2026, 8, 1, 10, 0),
        )
