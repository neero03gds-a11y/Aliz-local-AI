"""Knowledge-domain scaffold with candidate-only language/concept linkage."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Knowledge.Concepts.contracts import ConceptReference, LanguageConceptLinkCandidate
from Knowledge.Language.contracts import SenseReference


class KnowledgeDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class KnowledgeDomainSnapshot:
    state: KnowledgeDomainState
    proposed_link_count: int
    canonical_write_enabled: bool = False
    foundation_schema_available: bool = True

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "proposed_link_count": self.proposed_link_count,
                "canonical_write_enabled": self.canonical_write_enabled,
                "foundation_schema_available": self.foundation_schema_available,
            }
        )


class KnowledgeDomain:
    """Propose typed links without RecordStore, Storage or write access."""

    def __init__(self) -> None:
        self._state = KnowledgeDomainState.CREATED
        self._proposed_links = 0
        self._lock = RLock()

    def start(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            self._proposed_links = 0
            self._state = KnowledgeDomainState.READY
            return self.snapshot

    def stop(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            self._state = KnowledgeDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            return KnowledgeDomainSnapshot(self._state, self._proposed_links)

    def propose_language_concept_link(
        self,
        *,
        sense: SenseReference,
        concept: ConceptReference,
        provenance_reference: str,
        confidence: float | None = None,
    ) -> LanguageConceptLinkCandidate:
        with self._lock:
            self._require_ready()
            candidate = LanguageConceptLinkCandidate(
                sense, concept, provenance_reference, confidence
            )
            self._proposed_links += 1
            return candidate

    def _require_ready(self) -> None:
        if self._state is not KnowledgeDomainState.READY:
            raise RuntimeError("Knowledge domain operations require READY state.")
