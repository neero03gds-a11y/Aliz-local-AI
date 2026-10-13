"""Learning candidate lifecycle with no review fabrication or write path."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Learning.framework import CompetencyRunner, LearningWorkflow

from Learning.contracts import LearningCandidateEnvelope


class LearningDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class LearningDomainSnapshot:
    state: LearningDomainState
    proposed_candidate_count: int
    canonical_write_enabled: bool = False
    autonomous_training_enabled: bool = False

    framework: Mapping[str, object] = field(default_factory=dict)

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "framework": self.framework,
                "proposed_candidate_count": self.proposed_candidate_count,
                "canonical_write_enabled": self.canonical_write_enabled,
                "autonomous_training_enabled": self.autonomous_training_enabled,
            }
        )


class LearningDomain:
    def __init__(self) -> None:
        self._state = LearningDomainState.CREATED
        self._proposed_candidates = 0
        self._lock = RLock()
        self._workflow = LearningWorkflow(self._require_ready)
        self._competencies = CompetencyRunner(self._require_ready)


    def start(self) -> LearningDomainSnapshot:
        with self._lock:
            self._proposed_candidates = 0
            self._workflow.reset()
            self._competencies.reset()
            self._state = LearningDomainState.READY
            return self.snapshot

    def stop(self) -> LearningDomainSnapshot:
        with self._lock:
            self._workflow.reset()
            self._competencies.reset()
            self._state = LearningDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> LearningDomainSnapshot:
        with self._lock:
            return LearningDomainSnapshot(self._state, self._proposed_candidates, framework={"workflow": dict(self._workflow.diagnostic), "competencies": dict(self._competencies.diagnostic)})

    def propose_candidate(
        self,
        *,
        subject_id: str,
        predicate: str,
        value: str,
        source_reference: str,
        provenance_reference: str,
    ) -> LearningCandidateEnvelope:
        with self._lock:
            self._require_ready()
            candidate = LearningCandidateEnvelope(
                subject_id, predicate, value, source_reference, provenance_reference,
            )
            self._proposed_candidates += 1
            return candidate

    @property
    def workflow(self) -> LearningWorkflow:
        return self._workflow

    @property
    def competencies(self) -> CompetencyRunner:
        return self._competencies

    def _require_ready(self) -> None:
        if self._state is not LearningDomainState.READY:
            raise RuntimeError("Learning domain operations require READY state.")
