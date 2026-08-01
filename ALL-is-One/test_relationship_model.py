from datetime import datetime, timedelta, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatementKind,
)
from Core.relationship_model import (
    PatternProposalStatus,
    RelationshipModelService,
    RelationshipObservationStatus,
)


NOW = datetime(2026, 8, 1, 12, 0, tzinfo=timezone.utc)


def evidence(identifier: str, *, valid_until: datetime | None = None) -> CognitionEvidenceReference:
    return CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        identifier,
        "test",
        0.9,
        NOW,
        valid_until=valid_until,
    )


def sourced_statement(identifier: str):
    reference = evidence(identifier)
    return CognitionEvidenceService()._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {"event": "opened"},
        reference,
    )


def test_explicit_sourced_relationship_is_queryable() -> None:
    service = RelationshipModelService()
    observation = service.observe(
        subject_id="owner-1",
        relation="opened",
        object_id="calendar-app",
        statement=sourced_statement("event-1"),
        observed_at=NOW,
        now=NOW,
    )
    snapshot = service.snapshot((observation,), now=NOW)

    assert observation.status is RelationshipObservationStatus.CURRENT
    assert snapshot.sourced_targets("owner-1", "opened") == ("calendar-app",)


def test_provider_relationship_never_becomes_sourced() -> None:
    provider = CognitionEvidenceReference(
        CognitionSourceKind.PROVIDER_OUTPUT,
        "response-1",
        "provider:model",
        0.8,
        NOW,
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.PROVIDER_SUGGESTION,
        payload={"relation": "prefers"},
        evidence=(provider,),
        confidence=0.7,
    )
    service = RelationshipModelService()
    observation = service.observe(
        subject_id="owner-1",
        relation="prefers",
        object_id="calendar-app",
        statement=statement,
        now=NOW,
    )

    assert service.snapshot((observation,), now=NOW).sourced_targets("owner-1", "prefers") == ()


def test_expired_relationship_is_visible_but_not_queryable_as_current() -> None:
    reference = evidence("event-1", valid_until=NOW + timedelta(seconds=1))
    statement = CognitionEvidenceService()._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {"event": "opened"},
        reference,
    )
    service = RelationshipModelService()
    observation = service.observe(
        subject_id="owner-1",
        relation="opened",
        object_id="calendar-app",
        statement=statement,
        now=NOW + timedelta(seconds=2),
    )

    assert observation.status is RelationshipObservationStatus.EXPIRED
    assert service.snapshot((observation,), now=NOW).sourced_targets("owner-1", "opened") == ()


def test_repetition_requires_minimum_distinct_sourced_occurrences() -> None:
    service = RelationshipModelService()
    observations = tuple(
        service.observe(
            subject_id="owner-1",
            relation="opened",
            object_id="calendar-app",
            statement=sourced_statement(f"event-{index}"),
            observed_at=NOW + timedelta(days=index),
            now=NOW,
        )
        for index in range(3)
    )

    proposal = service.propose_repetition(observations)

    assert proposal is not None
    assert proposal.status is PatternProposalStatus.PROPOSED
    assert proposal.occurrence_count == 3
    assert proposal.confidence == 0.9
    assert not proposal.is_canonical
    assert not proposal.predicts_future_events


def test_repetition_does_not_count_duplicate_evidence_twice() -> None:
    service = RelationshipModelService()
    statement = sourced_statement("event-1")
    observations = tuple(
        service.observe(
            subject_id="owner-1",
            relation="opened",
            object_id="calendar-app",
            statement=statement,
            observed_at=NOW + timedelta(days=index),
            now=NOW,
        )
        for index in range(3)
    )

    assert service.propose_repetition(observations) is None


def test_repetition_ignores_other_edges() -> None:
    service = RelationshipModelService()
    observations = (
        service.observe(
            subject_id="owner-1",
            relation="opened",
            object_id="calendar-app",
            statement=sourced_statement("event-1"),
            observed_at=NOW,
            now=NOW,
        ),
        service.observe(
            subject_id="owner-1",
            relation="opened",
            object_id="notes-app",
            statement=sourced_statement("event-2"),
            observed_at=NOW + timedelta(days=1),
            now=NOW,
        ),
    )

    assert service.propose_repetition(observations, minimum_occurrences=2) is None


def test_repetition_finds_a_qualified_edge_after_an_unqualified_edge() -> None:
    service = RelationshipModelService()
    observations = (
        service.observe(
            subject_id="a-owner",
            relation="opened",
            object_id="notes-app",
            statement=sourced_statement("notes-1"),
            observed_at=NOW,
            now=NOW,
        ),
        *tuple(
            service.observe(
                subject_id="b-owner",
                relation="opened",
                object_id="calendar-app",
                statement=sourced_statement(f"calendar-{index}"),
                observed_at=NOW + timedelta(days=index),
                now=NOW,
            )
            for index in range(2)
        ),
    )

    proposal = service.propose_repetition(observations, minimum_occurrences=2)

    assert proposal is not None
    assert proposal.subject_id == "b-owner"
    assert proposal.object_id == "calendar-app"


def test_relationship_rejects_self_edge() -> None:
    with pytest.raises(ValueError, match="own subject"):
        RelationshipModelService().observe(
            subject_id="owner-1",
            relation="owns",
            object_id="owner-1",
            statement=sourced_statement("event-1"),
            now=NOW,
        )


def test_diagnostic_hides_subject_and_object_identifiers() -> None:
    service = RelationshipModelService()
    observation = service.observe(
        subject_id="private-owner",
        relation="opened",
        object_id="private-app",
        statement=sourced_statement("event-1"),
        now=NOW,
    )
    diagnostic = dict(service.snapshot((observation,), now=NOW).diagnostic())

    assert diagnostic["relations"] == ("opened",)
    assert "private-owner" not in repr(diagnostic)
    assert "private-app" not in repr(diagnostic)


def test_pattern_minimum_cannot_be_less_than_two() -> None:
    with pytest.raises(ValueError, match="less than two"):
        RelationshipModelService().propose_repetition((), minimum_occurrences=1)
