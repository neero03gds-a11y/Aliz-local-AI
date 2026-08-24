"""Review-only learning lifecycle for COGNITION 20.48."""

from __future__ import annotations

from dataclasses import dataclass, replace
from enum import IntEnum, StrEnum

from Core.experience_formation import ExperienceCandidate


class ConsolidationStage(IntEnum):
    TRANSIENT = 0
    OBSERVED = 1
    REPEATED = 2
    HYPOTHESIS = 3
    SUPPORTED = 4
    CANONICAL_ELIGIBLE = 5


class ConsolidationDecision(StrEnum):
    ADVANCE = "advance"
    HOLD = "hold"
    REJECT = "reject"


@dataclass(frozen=True, slots=True)
class LearningLifecycleRecord:
    record_id: str
    experience_candidate_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    stage: ConsolidationStage = ConsolidationStage.TRANSIENT
    rejected: bool = False

    def __post_init__(self) -> None:
        if not self.record_id.strip() or not self.experience_candidate_ids:
            raise ValueError("Learning lifecycle requires identity and experience candidates.")
        if len(set(self.experience_candidate_ids)) != len(self.experience_candidate_ids) or len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Learning lifecycle references must be unique.")

    @property
    def is_canonical(self) -> bool:
        return False


class LearningConsolidationService:
    def start(self, record_id: str, candidate: ExperienceCandidate) -> LearningLifecycleRecord:
        return LearningLifecycleRecord(record_id, (candidate.candidate_id,), candidate.evidence_ids)

    def review(
        self,
        record: LearningLifecycleRecord,
        *,
        decision: ConsolidationDecision,
        reviewer_reference: str,
    ) -> LearningLifecycleRecord:
        if not reviewer_reference.strip() or record.rejected:
            raise ValueError("Learning review requires an active record and reviewer.")
        if decision is ConsolidationDecision.REJECT:
            return replace(record, rejected=True)
        if decision is ConsolidationDecision.HOLD:
            return record
        if not record.evidence_ids:
            raise ValueError("Learning cannot advance without evidence.")
        next_value = min(int(record.stage) + 1, int(ConsolidationStage.CANONICAL_ELIGIBLE))
        return replace(record, stage=ConsolidationStage(next_value))
