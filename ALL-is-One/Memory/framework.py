"""Explicit owner/project scoped transient memory, not canonical persistence."""
from __future__ import annotations
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Callable, Mapping
from uuid import uuid4

from Knowledge.framework import AccessScope, text
from Knowledge.state import StoragePort, assert_acyclic, envelope, unpack
from Memory.contracts import MemoryKind


class MemoryState(StrEnum):
    ACTIVE = 'active'
    SUPERSEDED = 'superseded'
    REVOKED = 'revoked'


class MemoryEvidence(StrEnum):
    REPORTED = 'reported'
    DERIVED = 'derived'
    REVIEWED = 'reviewed'


@dataclass(frozen=True, slots=True)
class MemoryEntry:
    entry_id: str
    scope: AccessScope
    kind: MemoryKind
    summary: str
    source_references: tuple[str, ...]
    dependencies: tuple[str, ...]
    created_at: datetime
    expires_at: datetime | None
    evidence: MemoryEvidence
    state: MemoryState = MemoryState.ACTIVE
    revision: int = 1
    supersedes: str | None = None

    def __post_init__(self):
        for value in (self.entry_id, self.summary):
            text(value, 'Memory content')
        if not isinstance(self.scope, AccessScope) or not isinstance(self.kind, MemoryKind) or not isinstance(self.evidence, MemoryEvidence) or not isinstance(self.state, MemoryState):
            raise ValueError('Typed memory scope, kind and state required.')
        if not isinstance(self.source_references, tuple) or not self.source_references:
            raise ValueError('Memory needs explicit source references.')
        if not isinstance(self.dependencies, tuple):
            raise ValueError('Memory dependencies must be immutable.')
        for value in self.source_references + self.dependencies:
            text(value, 'Memory reference')
        if len(set(self.dependencies)) != len(self.dependencies) or self.entry_id in self.dependencies:
            raise ValueError('Invalid memory dependencies.')
        if not isinstance(self.created_at, datetime) or self.created_at.tzinfo is None or (self.expires_at is not None and (not isinstance(self.expires_at, datetime) or self.expires_at.tzinfo is None or self.expires_at <= self.created_at)):
            raise ValueError('Valid timezone-aware memory lifetime required.')
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError('Positive memory revision required.')
        if self.supersedes is not None:
            text(self.supersedes, 'Superseded entry')

    @property
    def canonical(self) -> bool:
        return False


class ScopedMemoryStore:
    def __init__(self, require_ready: Callable[[], None]) -> None:
        self._guard = require_ready
        self._entries: dict[str, MemoryEntry] = {}
        self._forgotten: set[tuple[AccessScope, str]] = set()
        self._revoked: set[tuple[AccessScope, str]] = set()

    def reset(self) -> None:
        self._entries.clear()
        self._forgotten.clear()
        self._revoked.clear()

    @staticmethod
    def _moment(moment: datetime | None) -> datetime:
        result = moment or datetime.now(timezone.utc)
        if not isinstance(result, datetime) or result.tzinfo is None:
            raise ValueError('Timezone-aware query time required.')
        return result

    def _get(self, identifier: str, scope: AccessScope) -> MemoryEntry:
        self._guard()
        entry = self._entries.get(identifier)
        if entry is None or entry.scope != scope:
            raise KeyError('No accessible memory entry.')
        return entry

    def add(self, *, scope: AccessScope, kind: MemoryKind, summary: str, source_references: tuple[str, ...], created_at: datetime, expires_at: datetime | None = None, entry_id: str | None = None) -> MemoryEntry:
        self._guard()
        identifier = entry_id or str(uuid4())
        if identifier in self._entries or (scope, identifier) in self._forgotten:
            raise ValueError('Memory entry IDs cannot be reused.')
        if any((scope, source) in self._revoked for source in source_references):
            raise ValueError("Revoked source cannot create memory.")
        entry = MemoryEntry(identifier, scope, kind, summary, source_references, (), created_at, expires_at, MemoryEvidence.REPORTED)
        self._entries[identifier] = entry
        return entry

    def retrieve(self, *, scope: AccessScope, query: str = '', kind: MemoryKind | None = None, now: datetime | None = None, limit: int = 20, include_history: bool = False) -> tuple[MemoryEntry, ...]:
        self._guard()
        if not isinstance(scope, AccessScope) or not isinstance(query, str) or type(limit) is not int or not 1 <= limit <= 100 or type(include_history) is not bool:
            raise ValueError('Explicit scope and bounded retrieval required.')
        moment = self._moment(now)
        entries = [x for x in self._entries.values() if x.scope == scope and x.created_at <= moment and (x.expires_at is None or moment < x.expires_at) and (include_history or x.state is MemoryState.ACTIVE) and (kind is None or x.kind is kind) and query.casefold() in x.summary.casefold()]
        return tuple(sorted(entries, key=lambda x: (x.created_at, x.entry_id), reverse=True)[:limit])

    def correct(self, entry_id: str, *, scope: AccessScope, summary: str, source_reference: str, corrected_at: datetime) -> MemoryEntry:
        self._guard()
        old = self._get(entry_id, scope)
        self._moment(corrected_at)
        if (scope, source_reference) in self._revoked:
            raise ValueError("Revoked correction source.")
        if old.state is not MemoryState.ACTIVE or corrected_at < old.created_at:
            raise ValueError('Only active memory can receive a chronological correction.')
        new = MemoryEntry(str(uuid4()), scope, old.kind, summary, (source_reference,), (), corrected_at, None, MemoryEvidence.REPORTED, revision=old.revision + 1, supersedes=old.entry_id)
        # Invalidate derived results before replacing the input; never mutate old content.
        self.revoke_dependency(entry_id, scope=scope)
        self._entries[entry_id] = replace(old, state=MemoryState.SUPERSEDED)
        self._entries[new.entry_id] = new
        return new

    def consolidate(self, entry_ids: tuple[str, ...], *, scope: AccessScope, summary: str, created_at: datetime) -> MemoryEntry:
        self._guard()
        if not isinstance(entry_ids, tuple) or len(set(entry_ids)) != len(entry_ids) or len(entry_ids) < 2:
            raise ValueError('Consolidation requires at least two distinct inputs.')
        self._moment(created_at)
        inputs = tuple(self._get(i, scope) for i in entry_ids)
        if any(x.state is not MemoryState.ACTIVE or x.created_at > created_at or (x.expires_at is not None and created_at >= x.expires_at) for x in inputs):
            raise ValueError('Consolidation inputs must be active and current.')
        sources = tuple(dict.fromkeys(s for x in inputs for s in x.source_references))
        expiry = min((x.expires_at for x in inputs if x.expires_at is not None), default=None)
        result = MemoryEntry(str(uuid4()), scope, MemoryKind.SEMANTIC, summary, sources, entry_ids, created_at, expiry, MemoryEvidence.DERIVED)
        self._entries[result.entry_id] = result
        return result

    def revoke_dependency(self, dependency: str, *, scope: AccessScope) -> tuple[str, ...]:
        self._guard()
        text(dependency, 'Dependency')
        affected = {dependency}
        revoked = set()
        while True:
            more = {x.entry_id for x in self._entries.values() if x.scope == scope and (x.entry_id in affected or affected.intersection(x.dependencies) or x.supersedes in affected or dependency in x.source_references)} - revoked
            if not more:
                break
            revoked |= more
            affected |= more
        for identifier in revoked:
            self._entries[identifier] = replace(self._entries[identifier], state=MemoryState.REVOKED)
        self._revoked.update((scope, identifier) for identifier in affected)
        return tuple(sorted(revoked))

    def forget(self, entry_id: str, *, scope: AccessScope) -> tuple[str, ...]:
        self._guard()
        self._get(entry_id, scope)
        # Derived summaries can contain the forgotten payload: delete them too.
        dependents = self.revoke_dependency(entry_id, scope=scope)
        ids = set(dependents) | {entry_id}
        for identifier in ids:
            self._entries.pop(identifier, None)
            self._forgotten.add((scope, identifier))
        return tuple(sorted(ids))

    def export_state(self, *, scope: AccessScope) -> dict:
        self._guard()
        if not isinstance(scope, AccessScope):
            raise ValueError('Typed checkpoint scope required.')
        return envelope('memory', scope, {'entries': tuple(x for x in self._entries.values() if x.scope == scope), 'forgotten': tuple(sorted(i for s, i in self._forgotten if s == scope)), 'revoked': tuple(sorted(i for s, i in self._revoked if s == scope))})

    def restore_state(self, state: Mapping[str, object], *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        types = {c.__name__: c for c in (AccessScope, MemoryEntry, MemoryState, MemoryEvidence, MemoryKind)}
        payload = unpack(state, 'memory', scope, expected_checksum, types)
        if set(payload) != {'entries', 'forgotten', 'revoked'} or any(not isinstance(v, tuple) for v in payload.values()):
            raise ValueError('Invalid memory checkpoint payload.')
        entries = payload['entries']
        if any(not isinstance(x, MemoryEntry) or x.scope != scope for x in entries) or len({x.entry_id for x in entries}) != len(entries):
            raise ValueError('Memory checkpoint scopes or IDs are invalid.')
        forgotten = payload['forgotten']
        if any(not isinstance(x, str) or not x.strip() for x in payload['revoked']):
            raise ValueError('Invalid memory revocation identifier.')
        revoked = set(payload['revoked']) | {i for s, i in self._revoked if s == scope}
        if any(not isinstance(x, str) or not x.strip() for x in forgotten):
            raise ValueError('Invalid forgetting tombstone.')
        incoming = {x.entry_id: x for x in entries}
        if set(incoming).intersection(forgotten) or any(x.entry_id in self._entries and self._entries[x.entry_id].scope != scope for x in entries):
            raise ValueError('Checkpoint collision or forgotten payload.')
        # Local forgetting is monotonic and cannot be undone by an older checkpoint.
        if set(incoming).intersection(i for s, i in self._forgotten if s == scope):
            raise ValueError('Checkpoint would restore forgotten memory.')
        for x in entries:
            if x.state is MemoryState.ACTIVE and (x.entry_id in revoked or revoked.intersection(x.dependencies) or revoked.intersection(x.source_references)):
                raise ValueError("Checkpoint would reactivate revoked memory.")
            if any(d not in incoming for d in x.dependencies):
                raise ValueError('Missing consolidation input.')
            if x.state is MemoryState.ACTIVE and any(incoming[d].state is not MemoryState.ACTIVE for d in x.dependencies):
                raise ValueError('Active memory depends on inactive memory.')
            if x.supersedes is not None:
                previous = incoming.get(x.supersedes)
                allowed_previous = {MemoryState.SUPERSEDED}
                if x.state is MemoryState.REVOKED:
                    allowed_previous.add(MemoryState.REVOKED)
                if previous is None or previous.state not in allowed_previous or previous.revision + 1 != x.revision or previous.created_at > x.created_at:
                    raise ValueError('Invalid correction chain.')
        assert_acyclic({x.entry_id: x.dependencies + ((x.supersedes,) if x.supersedes else ()) for x in entries})
        # No mutation before all validation has completed.
        retained = {i: x for i, x in self._entries.items() if x.scope != scope}
        retained.update(incoming)
        self._entries = retained
        self._forgotten.update((scope, i) for i in forgotten)
        self._revoked.update((scope, i) for i in revoked)

    def checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope) -> str:
        text(key, 'Storage key')
        state = self.export_state(scope=scope)
        port.save(key, state)
        return state['sha256']

    def restore_checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        text(key, 'Storage key')
        self.restore_state(port.load(key), scope=scope, expected_checksum=expected_checksum)

    @property
    def diagnostic(self):
        return MappingProxyType({'entry_count': len(self._entries), 'active_count': sum(x.state is MemoryState.ACTIVE for x in self._entries.values()), 'forgotten_count': len(self._forgotten), 'persistent': False, 'canonical_write_enabled': False, 'retrieval_mode': 'scoped_in_memory', 'consolidation_requires_explicit_inputs': True})
