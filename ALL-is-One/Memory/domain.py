"""Scoped transient Memory workflows, with explicit checkpoint ports only."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Memory.framework import ScopedMemoryStore

from Memory.contracts import MemoryCandidate, MemoryKind


class MemoryDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class MemoryDomainSnapshot:
    state: MemoryDomainState
    persistence_available: bool
    proposed_candidate_count: int
    canonical_write_enabled: bool = False
    retrieval_enabled: bool = False
    consolidation_enabled: bool = False
    forgetting_enabled: bool = False

    framework: Mapping[str, object] = field(default_factory=dict)

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "framework": self.framework,
                "persistence_available": self.persistence_available,
                "proposed_candidate_count": self.proposed_candidate_count,
                "canonical_write_enabled": self.canonical_write_enabled,
                "retrieval_enabled": self.retrieval_enabled,
                "consolidation_enabled": self.consolidation_enabled,
                "forgetting_enabled": self.forgetting_enabled,
            }
        )


class MemoryDomain:
    """Prepare explicit candidates; reviewed Core writes remain the only write path."""

    def __init__(self) -> None:
        self._state = MemoryDomainState.CREATED
        self._persistence_available = False
        self._proposed_candidates = 0
        self._lock = RLock()
        self._store = ScopedMemoryStore(self._require_ready)


    def start(self, *, persistence_available: bool) -> MemoryDomainSnapshot:
        with self._lock:
            self._persistence_available = bool(persistence_available)
            self._proposed_candidates = 0
            self._store.reset()
            self._state = MemoryDomainState.READY
            return self.snapshot

    def stop(self) -> MemoryDomainSnapshot:
        with self._lock:
            self._store.reset()
            self._state = MemoryDomainState.STOPPED
            self._persistence_available = False
            return self.snapshot

    @property
    def snapshot(self) -> MemoryDomainSnapshot:
        with self._lock:
            return MemoryDomainSnapshot(
                self._state, self._persistence_available, self._proposed_candidates,
                retrieval_enabled=self._state is MemoryDomainState.READY,
                consolidation_enabled=self._state is MemoryDomainState.READY,
                forgetting_enabled=self._state is MemoryDomainState.READY,
                framework=dict(self._store.diagnostic),
            )

    def propose_candidate(
        self,
        *,
        kind: MemoryKind,
        owner_id: str,
        source_reference: str,
        summary: str,
    ) -> MemoryCandidate:
        with self._lock:
            self._require_ready()
            candidate = MemoryCandidate(kind, owner_id, source_reference, summary)
            self._proposed_candidates += 1
            return candidate

    @property
    def store(self) -> ScopedMemoryStore:
        return self._store

    def _require_ready(self) -> None:
        if self._state is not MemoryDomainState.READY:
            raise RuntimeError("Memory domain operations require READY state.")
