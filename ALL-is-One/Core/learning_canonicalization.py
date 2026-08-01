"""Review-gated learning proposals for Cognition 20.7.

This module can describe and review a possible canonical learning.  Even an
accepted review remains only eligible for a separate Memory/Knowledge write
path; this module never persists or declares a proposal canonical.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TypeAlias
from uuid import uuid4

from Core.cognition_evidence import CognitionStatement, CognitionTruthStatus
from Core.reflection_engine import ReflectionReport, ReflectionStatus
from Core.origin_attribution import CognitionOriginKind, OriginProfile


LearningScalar: TypeAlias = str | int | float | bool | None


class LearningProposalStatus(StrEnum):
    PROPOSED = "proposed"
    ACCEPTED_FOR_CANONICALIZATION = "accepted_for_canonicalization"
    REJECTED = "rejected"


class LearningReviewDecision(StrEnum):
    ACCEPT = "accept"
    REJECT = "reject"


@dataclass(frozen=True, slots=True)
class LearningCandidate:
    subject_id: str
    predicate: str
    value: LearningScalar

    def __post_init__(self) -> None:
        if not self.subject_id.strip() or not self.predicate.strip():
            raise ValueError("Learning candidates require subject and predicate.")
        _validate_scalar(self.value)


@dataclass(frozen=True, slots=True)
class LearningProposal:
    candidate: LearningCandidate
    supporting_statement_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    reflection_report_id: str
    confidence: float
    origin_kinds: tuple[CognitionOriginKind, ...]
    requires_independent_verification: bool
    status: LearningProposalStatus = LearningProposalStatus.PROPOSED
    proposal_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.supporting_statement_ids or not self.evidence_ids:
            raise ValueError("Learning proposals require statements and evidence.")
        if not self.reflection_report_id.strip() or not self.proposal_id.strip():
            raise ValueError("Learning proposals require reflection and proposal ids.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Learning proposal confidence must be between 0.0 and 1.0.")
        _validate_time(self.created_at)

    @property
    def is_canonical(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "proposal_id": self.proposal_id,
                "status": self.status.value,
                "supporting_statement_count": len(self.supporting_statement_ids),
                "evidence_count": len(self.evidence_ids),
                "reflection_report_id": self.reflection_report_id,
                "confidence": self.confidence,
                "origin_kinds": tuple(kind.value for kind in self.origin_kinds),
                "requires_independent_verification": self.requires_independent_verification,
                "is_canonical": False,
            }
        )


@dataclass(frozen=True, slots=True)
class LearningProposalReview:
    proposal_id: str
    reviewer_id: str
    decision: LearningReviewDecision
    status: LearningProposalStatus
    reviewed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    review_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.proposal_id, self.reviewer_id, self.review_id)):
            raise ValueError("Learning reviews require proposal, reviewer and review ids.")
        expected = (
            LearningProposalStatus.ACCEPTED_FOR_CANONICALIZATION
            if self.decision is LearningReviewDecision.ACCEPT
            else LearningProposalStatus.REJECTED
        )
        if self.status is not expected:
            raise ValueError("Learning review status must match the explicit decision.")
        _validate_time(self.reviewed_at)

    @property
    def wrote_canonical_record(self) -> bool:
        return False


class LearningCanonicalizationService:
    """Prepare and review learning without writing canonical state."""

    def propose(
        self,
        *,
        candidate: LearningCandidate,
        supporting_statements: tuple[CognitionStatement, ...],
        reflection: ReflectionReport,
        origins: OriginProfile,
        confidence_cap: float = 1.0,
    ) -> LearningProposal:
        if reflection.status is not ReflectionStatus.VERIFIED:
            raise ValueError("Learning proposals require a verified reflection report.")
        if not supporting_statements:
            raise ValueError("Learning proposals require supporting cognition statements.")
        if any(not isinstance(item, CognitionStatement) for item in supporting_statements):
            raise TypeError("Learning proposals accept CognitionStatement evidence only.")
        statement_ids = tuple(dict.fromkeys(item.statement_id for item in supporting_statements))
        if any(origins.for_statement(item) is None for item in statement_ids):
            raise ValueError("Every supporting statement requires explicit origin attribution.")
        if any(item.truth_status is CognitionTruthStatus.PROPOSED for item in supporting_statements):
            raise ValueError("Proposed statements cannot recursively support learning proposals.")
        for statement in supporting_statements:
            attribution = origins.for_statement(statement.statement_id)
            if statement.truth_status is CognitionTruthStatus.UNTRUSTED and (
                attribution is None or attribution.origin.kind is not CognitionOriginKind.AI
            ):
                raise ValueError("Untrusted learning input is accepted only with explicit AI origin.")
        if any(item not in reflection.checked_statement_ids for item in statement_ids):
            raise ValueError("Every supporting statement must be covered by the reflection report.")
        if not 0.0 <= confidence_cap <= 1.0:
            raise ValueError("Learning confidence cap must be between 0.0 and 1.0.")
        evidence_ids = tuple(
            dict.fromkeys(
                evidence.evidence_id
                for statement in supporting_statements
                for evidence in statement.evidence
            )
        )
        confidence = min(confidence_cap, *(item.confidence for item in supporting_statements))
        requires_independent_verification = any(
            item.truth_status is CognitionTruthStatus.UNTRUSTED for item in supporting_statements
        ) or (origins.contains_ai and not origins.has_independent_non_ai_origin)
        return LearningProposal(
            candidate,
            statement_ids,
            evidence_ids,
            reflection.report_id,
            confidence,
            origins.kinds,
            requires_independent_verification,
        )

    def review(
        self,
        proposal: LearningProposal,
        *,
        reviewer_id: str,
        decision: LearningReviewDecision,
    ) -> LearningProposalReview:
        if proposal.status is not LearningProposalStatus.PROPOSED:
            raise ValueError("Only a proposed learning can be reviewed.")
        if decision is LearningReviewDecision.ACCEPT and proposal.requires_independent_verification:
            raise ValueError("AI-origin learning requires independent human or system verification before acceptance.")
        status = (
            LearningProposalStatus.ACCEPTED_FOR_CANONICALIZATION
            if decision is LearningReviewDecision.ACCEPT
            else LearningProposalStatus.REJECTED
        )
        return LearningProposalReview(proposal.proposal_id, reviewer_id, decision, status)


def _validate_scalar(value: object) -> None:
    if value is not None and type(value) not in (str, int, float, bool):
        raise ValueError("Learning candidates accept scalar values only.")
    if isinstance(value, str) and (not value.strip() or len(value) > 500):
        raise ValueError("Learning candidate text must contain at most 500 characters.")


def _validate_time(value: datetime) -> None:
    if value.tzinfo is None:
        raise ValueError("Learning timestamps must be timezone-aware.")
