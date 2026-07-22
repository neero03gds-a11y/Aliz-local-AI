from __future__ import annotations

from datetime import datetime, timedelta, timezone

from Core.Identity.identity import IdentityRegistry, UserRole
from Core.records import (
    AccessScope,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordStore,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)


def _identities() -> tuple[IdentityRegistry, str, str, str, str]:
    identities = IdentityRegistry.initialize_owner("Owner")
    adult = identities.register_user("Adult", UserRole.AUTHORIZED_ADULT)
    minor = identities.register_user("Minor", UserRole.MINOR)
    unverified = identities.register_user("Unverified", UserRole.UNVERIFIED)
    return identities, identities.owner.id, adult.id, minor.id, unverified.id


def _metadata(
    record_type: RecordType,
    owner_id: str,
    *,
    access_scope: AccessScope = AccessScope.PRIVATE,
    retention: Retention = Retention.UNTIL_DELETED,
    expires_at: datetime | None = None,
) -> RecordMetadata:
    return RecordMetadata(
        record_type=record_type,
        owner_id=owner_id,
        source="test.source",
        sensitivity=Sensitivity.PERSONAL,
        retention=retention,
        provenance=Provenance("test.source", path=("test", record_type.value)),
        access_scope=access_scope,
        expires_at=expires_at,
    )


def test_state_memory_and_knowledge_are_distinct_record_types() -> None:
    _registry, owner_id, _adult_id, _minor_id, _unverified_id = _identities()
    moment = datetime(2026, 7, 22, 13, 15, tzinfo=timezone.utc)
    state = StateRecord(
        _metadata(RecordType.STATE, owner_id),
        {"temperature_celsius": 23.4},
        observed_at=moment,
        valid_until=moment + timedelta(minutes=5),
    )
    memory = MemoryRecord(
        _metadata(RecordType.MEMORY, owner_id),
        {"event": "project_changed"},
        event_time=moment,
    )
    knowledge = KnowledgeRecord(
        _metadata(RecordType.KNOWLEDGE, owner_id),
        {"claim": "A sourced general assertion."},
        source_reference="test://official-source",
        confidence=0.7,
    )

    assert state.is_current_at(moment + timedelta(minutes=4))
    assert not state.is_current_at(moment + timedelta(minutes=6))
    assert memory.metadata.record_type is RecordType.MEMORY
    assert knowledge.metadata.record_type is RecordType.KNOWLEDGE
    assert knowledge.confidence == 0.7

    store = RecordStore(_registry)
    store.add(state)
    assert store.get(state.metadata.id, owner_id, now=moment + timedelta(minutes=6)) is None


def test_private_shared_and_system_records_have_separate_access_boundaries() -> None:
    identities, owner_id, adult_id, minor_id, unverified_id = _identities()
    store = RecordStore(identities)
    private = MemoryRecord(
        _metadata(RecordType.MEMORY, adult_id), {"note": "private"}, datetime.now(timezone.utc)
    )
    shared = MemoryRecord(
        _metadata(RecordType.MEMORY, adult_id, access_scope=AccessScope.SHARED),
        {"note": "shared"},
        datetime.now(timezone.utc),
    )
    system = MemoryRecord(
        _metadata(RecordType.MEMORY, owner_id, access_scope=AccessScope.SYSTEM),
        {"note": "system"},
        datetime.now(timezone.utc),
    )
    for record in (private, shared, system):
        store.add(record)

    assert store.get(private.metadata.id, owner_id) is None
    assert store.get(private.metadata.id, adult_id) == private
    assert store.get(shared.metadata.id, minor_id) == shared
    assert store.get(shared.metadata.id, unverified_id) is None
    assert store.get(system.metadata.id, owner_id) == system
    assert store.get(system.metadata.id, adult_id) is None
    assert {record.metadata.id for record in store.query(adult_id, record_type=RecordType.MEMORY)} == {
        private.metadata.id,
        shared.metadata.id,
    }
    assert not store.delete(private.metadata.id, owner_id)
    assert store.delete(private.metadata.id, adult_id)
    assert store.get(private.metadata.id, adult_id) is None


def test_retention_expiry_and_session_cleanup_are_explicit() -> None:
    identities, owner_id, _adult_id, _minor_id, _unverified_id = _identities()
    store = RecordStore(identities)
    now = datetime(2026, 7, 22, 13, 15, tzinfo=timezone.utc)
    temporary = StateRecord(
        _metadata(
            RecordType.STATE,
            owner_id,
            retention=Retention.TEMPORARY,
            expires_at=now + timedelta(minutes=1),
        ),
        {"door": "open"},
        observed_at=now,
    )
    session = MemoryRecord(
        _metadata(RecordType.MEMORY, owner_id, retention=Retention.SESSION),
        {"note": "this run"},
        event_time=now,
    )
    store.add(temporary)
    store.add(session)

    assert store.get(temporary.metadata.id, owner_id, now=now) == temporary
    assert store.purge_expired(now=now + timedelta(minutes=1)) == (temporary.metadata.id,)
    assert store.clear_session() == (session.metadata.id,)


def test_knowledge_confidence_and_provenance_are_validated() -> None:
    _registry, owner_id, _adult_id, _minor_id, _unverified_id = _identities()
    try:
        KnowledgeRecord(
            _metadata(RecordType.KNOWLEDGE, owner_id),
            {"claim": "invalid confidence"},
            source_reference="test://source",
            confidence=1.1,
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Knowledge confidence must remain within 0.0 and 1.0.")

    try:
        Provenance("")
    except ValueError:
        pass
    else:
        raise AssertionError("Provenance requires a source.")
