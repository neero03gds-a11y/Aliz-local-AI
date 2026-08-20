from datetime import datetime, timedelta, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatementKind,
)
from Core.working_memory import WorkingMemoryItem, WorkingMemoryRole, WorkingMemoryService


NOW = datetime(2026, 8, 20, 8, 0, tzinfo=timezone.utc)


def statement(value: str, *, statement_id: str):
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        f"e-{statement_id}",
        "test",
        1.0,
        NOW,
    )
    return CognitionEvidenceService().derive(
        kind=CognitionStatementKind.INFERENCE,
        payload={"value": value},
        evidence=(evidence,),
        confidence=1.0,
        metadata={"test": "working-memory"},
    )


def item(role: WorkingMemoryRole, number: int) -> WorkingMemoryItem:
    return WorkingMemoryItem(role, statement(f"secret-{number}", statement_id=str(number)), 0.8)


def test_working_memory_is_bounded_ephemeral_and_non_executable() -> None:
    snapshot = WorkingMemoryService().build(
        session_id="session-1",
        items=(item(WorkingMemoryRole.ACTIVE_GOAL, 1), item(WorkingMemoryRole.OPTION, 2)),
        created_at=NOW,
        expires_at=NOW + timedelta(minutes=5),
    )

    assert snapshot.is_current_at(NOW + timedelta(minutes=1))
    assert not snapshot.is_current_at(NOW + timedelta(minutes=6))
    assert snapshot.diagnostic()["persistent"] is False
    assert snapshot.diagnostic()["canonical"] is False
    assert snapshot.diagnostic()["execution_enabled"] is False
    assert "secret-" not in repr(dict(snapshot.diagnostic()))


def test_working_memory_allows_at_most_one_active_goal() -> None:
    with pytest.raises(ValueError, match="at most one active goal"):
        WorkingMemoryService().build(
            session_id="session-1",
            items=(item(WorkingMemoryRole.ACTIVE_GOAL, 1), item(WorkingMemoryRole.ACTIVE_GOAL, 2)),
            created_at=NOW,
            expires_at=NOW + timedelta(minutes=5),
        )


def test_working_memory_rejects_duplicate_statements_and_overflow() -> None:
    repeated = item(WorkingMemoryRole.RELEVANT_FACT, 1)
    with pytest.raises(ValueError, match="must be unique"):
        WorkingMemoryService().build(
            session_id="session-1",
            items=(repeated, repeated),
            created_at=NOW,
            expires_at=NOW + timedelta(minutes=5),
        )
    with pytest.raises(ValueError, match="item limit"):
        WorkingMemoryService().build(
            session_id="session-1",
            items=tuple(item(WorkingMemoryRole.RELEVANT_FACT, value) for value in range(33)),
            created_at=NOW,
            expires_at=NOW + timedelta(minutes=5),
        )


def test_working_memory_revision_preserves_session_and_increments_revision() -> None:
    service = WorkingMemoryService()
    first = service.build(
        session_id="session-1",
        items=(item(WorkingMemoryRole.ACTIVE_GOAL, 1),),
        created_at=NOW,
        expires_at=NOW + timedelta(minutes=5),
    )
    second = service.revise(
        first,
        items=(item(WorkingMemoryRole.ACTIVE_GOAL, 2),),
        created_at=NOW + timedelta(minutes=1),
        expires_at=NOW + timedelta(minutes=6),
    )

    assert second.session_id == first.session_id
    assert second.revision == 2


def test_working_memory_requires_timezone_and_valid_expiry() -> None:
    with pytest.raises(ValueError, match="timezone-aware"):
        WorkingMemoryService().build(
            session_id="session-1",
            items=(),
            created_at=datetime(2026, 8, 20, 8, 0),
            expires_at=NOW,
        )
    with pytest.raises(ValueError, match="must follow"):
        WorkingMemoryService().build(
            session_id="session-1",
            items=(),
            created_at=NOW,
            expires_at=NOW,
        )
