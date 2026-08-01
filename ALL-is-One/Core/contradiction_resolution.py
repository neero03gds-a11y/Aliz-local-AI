"""Non-authoritative proposal for resolving contradictory canonical sources."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType
from uuid import uuid4

from Core.semantic_state import SemanticPredicateState, SemanticPredicateStatus


@dataclass(frozen=True, slots=True)
class ContradictionResolutionProposal:
    subject_id: str
    predicate: str
    statement_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    proposal_id: str = ""

    def __post_init__(self) -> None:
        if not self.subject_id.strip() or not self.predicate.strip():
            raise ValueError("Contradiction proposals require subject and predicate.")
        if len(self.statement_ids) < 2 or len(set(self.statement_ids)) != len(self.statement_ids):
            raise ValueError("Contradiction proposals require distinct statements.")
        if not self.evidence_ids:
            raise ValueError("Contradiction proposals require evidence references.")
        if not self.proposal_id:
            object.__setattr__(self, "proposal_id", str(uuid4()))
        elif not self.proposal_id.strip():
            raise ValueError("Contradiction proposal id cannot be blank.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "proposal_id": self.proposal_id,
                "subject_id": self.subject_id,
                "predicate": self.predicate,
                "statement_count": len(self.statement_ids),
                "evidence_count": len(self.evidence_ids),
                "requires_user_choice": True,
                "resolved": False,
            }
        )


class ContradictionResolutionService:
    def propose(
        self,
        *,
        subject_id: str,
        predicate_state: SemanticPredicateState,
    ) -> ContradictionResolutionProposal:
        if predicate_state.status is not SemanticPredicateStatus.CONFLICTED:
            raise ValueError("A contradiction proposal requires conflicted semantic state.")
        return ContradictionResolutionProposal(
            subject_id,
            predicate_state.predicate,
            tuple(item.statement_id for item in predicate_state.assertions),
            tuple(
                dict.fromkeys(
                    evidence_id
                    for item in predicate_state.assertions
                    for evidence_id in item.evidence_ids
                )
            ),
        )
