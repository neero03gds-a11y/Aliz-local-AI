"""Inactive procedural learning candidate for SKILLS 7.12."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class ProcedureOutcomeKind(StrEnum):
    SUCCESS = "success"
    FAILURE = "failure"
    CORRECTION = "correction"


@dataclass(frozen=True, slots=True)
class ProcedureOutcomeEvidence:
    outcome_id: str
    kind: ProcedureOutcomeKind
    operation_kind: str
    platform: str
    evidence_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.outcome_id.strip() or not self.operation_kind.strip() or not self.platform.strip():
            raise ValueError("Procedure outcome evidence requires symbolic identity and scope.")
        if not self.evidence_ids or len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Procedure outcome evidence requires unique evidence ids.")


@dataclass(frozen=True, slots=True)
class ProceduralLearningCandidate:
    candidate_id: str
    operation_kind: str
    platform: str
    outcome_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    proposed_step_keys: tuple[str, ...]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "candidate_id": self.candidate_id,
            "operation_kind": self.operation_kind,
            "platform": self.platform,
            "outcome_count": len(self.outcome_ids),
            "evidence_count": len(self.evidence_ids),
            "step_count": len(self.proposed_step_keys),
            "is_skill": False,
            "active": False,
            "execution_enabled": False,
        })


class ProceduralLearningCandidateService:
    def propose(
        self,
        *,
        candidate_id: str,
        outcomes: tuple[ProcedureOutcomeEvidence, ...],
        proposed_step_keys: tuple[str, ...],
    ) -> ProceduralLearningCandidate:
        if not candidate_id.strip() or not outcomes or not proposed_step_keys:
            raise ValueError("Procedural candidate requires identity, outcomes and proposed steps.")
        if len(outcomes) > 64 or len(proposed_step_keys) > 32:
            raise ValueError("Procedural candidate inputs must be bounded.")
        operation_kinds = {item.operation_kind for item in outcomes}
        platforms = {item.platform for item in outcomes}
        if len(operation_kinds) != 1 or len(platforms) != 1:
            raise ValueError("Procedural evidence must share operation kind and platform.")
        if not any(item.kind is ProcedureOutcomeKind.CORRECTION for item in outcomes):
            raise ValueError("A procedural learning candidate requires explicit correction evidence.")
        return ProceduralLearningCandidate(
            candidate_id, next(iter(operation_kinds)), next(iter(platforms)),
            tuple(item.outcome_id for item in outcomes),
            tuple(dict.fromkeys(evidence for item in outcomes for evidence in item.evidence_ids)),
            proposed_step_keys,
        )
