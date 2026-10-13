"""Knowledge domain with typed staging and no canonical write authority."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Knowledge.framework import CurriculumCatalog, KnowledgeRegistry, ResourcePolicy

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

    framework: Mapping[str, object] = field(default_factory=dict)

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "framework": self.framework,
                "proposed_link_count": self.proposed_link_count,
                "canonical_write_enabled": self.canonical_write_enabled,
                "foundation_schema_available": self.foundation_schema_available,
            }
        )


class KnowledgeDomain:
    """Propose typed links without RecordStore, Storage or write access."""

    def __init__(self, *, resource_policy: ResourcePolicy | None = None) -> None:
        self._state = KnowledgeDomainState.CREATED
        self._proposed_links = 0
        self._lock = RLock()
        self._registry = KnowledgeRegistry(self._require_ready, resource_policy)
        self._curriculum = CurriculumCatalog(self._require_ready)


    def start(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            self._proposed_links = 0
            self._registry.reset()
            self._state = KnowledgeDomainState.READY
            return self.snapshot

    def stop(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            self._registry.reset()
            self._state = KnowledgeDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> KnowledgeDomainSnapshot:
        with self._lock:
            return KnowledgeDomainSnapshot(self._state, self._proposed_links, framework={"registry": dict(self._registry.diagnostic), "curriculum": dict(self._curriculum.diagnostic)})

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

    @property
    def registry(self) -> KnowledgeRegistry:
        return self._registry

    @property
    def curriculum(self) -> CurriculumCatalog:
        return self._curriculum

    def _require_ready(self) -> None:
        if self._state is not KnowledgeDomainState.READY:
            raise RuntimeError("Knowledge domain operations require READY state.")
