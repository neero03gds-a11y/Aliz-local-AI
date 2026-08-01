"""Explicit relationship and repeat-pattern proposals for Cognition 20.2.

Relationships are supplied by a caller together with a labelled Cognition
statement.  This module does not extract relations from language, infer a
missing edge, predict future behaviour, persist knowledge or canonicalize a
pattern.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from uuid import uuid4

from Core.cognition_evidence import (
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)


class RelationshipObservationStatus(StrEnum):
    CURRENT = "current"
    EXPIRED = "expired"


class PatternProposalStatus(StrEnum):
    PROPOSED = "proposed"


@dataclass(frozen=True, slots=True)
class RelationshipObservation:
    """One explicit directed edge backed by one cognition statement."""

    subject_id: str
    relation: str
    object_id: str
    statement_id: str
    statement_kind: CognitionStatementKind
    truth_status: CognitionTruthStatus
    confidence: float
    evidence_ids: tuple[str, ...]
    observed_at: datetime
    status: RelationshipObservationStatus
    observation_id: str = ""

    def __post_init__(self) -> None:
        for value in (self.subject_id, self.relation, self.object_id, self.statement_id):
            if not value.strip():
                raise ValueError("Relationship observations require non-blank identifiers.")
        if self.subject_id == self.object_id:
            raise ValueError("A relationship observation cannot target its own subject.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Relationship confidence must be between 0.0 and 1.0.")
        if not self.evidence_ids or any(not item.strip() for item in self.evidence_ids):
            raise ValueError("Relationship observations require evidence ids.")
        _validate_time(self.observed_at, "Relationship observation time")
        if not self.observation_id:
            object.__setattr__(self, "observation_id", str(uuid4()))

    @property
    def is_sourced(self) -> bool:
        return self.truth_status is CognitionTruthStatus.SOURCED


@dataclass(frozen=True, slots=True)
class RelationshipSnapshot:
    observations: tuple[RelationshipObservation, ...]
    created_at: datetime

    def __post_init__(self) -> None:
        _validate_time(self.created_at, "Relationship snapshot time")
        if len({item.observation_id for item in self.observations}) != len(self.observations):
            raise ValueError("Relationship observation ids must be unique.")

    def sourced_targets(self, subject_id: str, relation: str) -> tuple[str, ...]:
        targets: list[str] = []
        for item in self.observations:
            if (
                item.subject_id == subject_id
                and item.relation == relation
                and item.status is RelationshipObservationStatus.CURRENT
                and item.is_sourced
                and item.object_id not in targets
            ):
                targets.append(item.object_id)
        return tuple(targets)

    def diagnostic(self) -> Mapping[str, object]:
        """Expose relation vocabulary and counts, not subject/object identifiers."""
        current = tuple(
            item for item in self.observations if item.status is RelationshipObservationStatus.CURRENT
        )
        return MappingProxyType(
            {
                "observation_count": len(self.observations),
                "current_count": len(current),
                "expired_count": len(self.observations) - len(current),
                "relations": tuple(sorted({item.relation for item in self.observations})),
                "sourced_count": sum(item.is_sourced for item in current),
                "created_at": self.created_at.isoformat(),
            }
        )


@dataclass(frozen=True, slots=True)
class RelationshipPatternProposal:
    """A repeated sourced edge; still not knowledge, memory or prediction."""

    subject_id: str
    relation: str
    object_id: str
    occurrence_count: int
    first_observed_at: datetime
    last_observed_at: datetime
    confidence: float
    evidence_ids: tuple[str, ...]
    status: PatternProposalStatus = PatternProposalStatus.PROPOSED
    proposal_id: str = ""

    def __post_init__(self) -> None:
        if self.occurrence_count < 2:
            raise ValueError("A relationship pattern requires at least two occurrences.")
        _validate_time(self.first_observed_at, "Pattern first observation time")
        _validate_time(self.last_observed_at, "Pattern last observation time")
        if self.last_observed_at <= self.first_observed_at:
            raise ValueError("A relationship pattern requires distinct ordered observations.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Pattern confidence must be between 0.0 and 1.0.")
        if len(set(self.evidence_ids)) < 2:
            raise ValueError("A relationship pattern requires distinct evidence.")
        if not self.proposal_id:
            object.__setattr__(self, "proposal_id", str(uuid4()))

    @property
    def is_canonical(self) -> bool:
        return False

    @property
    def predicts_future_events(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "proposal_id": self.proposal_id,
                "relation": self.relation,
                "occurrence_count": self.occurrence_count,
                "confidence": self.confidence,
                "status": self.status.value,
                "is_canonical": False,
                "predicts_future_events": False,
                "first_observed_at": self.first_observed_at.isoformat(),
                "last_observed_at": self.last_observed_at.isoformat(),
            }
        )


class RelationshipModelService:
    """Create explicit edges and bounded repetition proposals without learning."""

    def observe(
        self,
        *,
        subject_id: str,
        relation: str,
        object_id: str,
        statement: CognitionStatement,
        observed_at: datetime | None = None,
        now: datetime | None = None,
    ) -> RelationshipObservation:
        if not isinstance(statement, CognitionStatement):
            raise TypeError("Relationship observation requires a CognitionStatement.")
        moment = now or datetime.now(timezone.utc)
        event_time = observed_at or statement.created_at
        _validate_time(moment, "Relationship observation query time")
        _validate_time(event_time, "Relationship observation event time")
        status = (
            RelationshipObservationStatus.CURRENT
            if all(item.is_current_at(moment) for item in statement.evidence)
            else RelationshipObservationStatus.EXPIRED
        )
        return RelationshipObservation(
            subject_id.strip(),
            relation.strip(),
            object_id.strip(),
            statement.statement_id,
            statement.kind,
            statement.truth_status,
            statement.confidence,
            tuple(item.evidence_id for item in statement.evidence),
            event_time,
            status,
        )

    def snapshot(
        self,
        observations: Iterable[RelationshipObservation],
        *,
        now: datetime | None = None,
    ) -> RelationshipSnapshot:
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Relationship snapshot time")
        items = tuple(observations)
        if any(not isinstance(item, RelationshipObservation) for item in items):
            raise TypeError("Relationship snapshots accept observations only.")
        return RelationshipSnapshot(items, moment)

    def propose_repetition(
        self,
        observations: Iterable[RelationshipObservation],
        *,
        minimum_occurrences: int = 3,
    ) -> RelationshipPatternProposal | None:
        if minimum_occurrences < 2:
            raise ValueError("Pattern minimum occurrences cannot be less than two.")
        candidates = tuple(
            item
            for item in observations
            if item.status is RelationshipObservationStatus.CURRENT and item.is_sourced
        )
        if not candidates:
            return None
        edges = sorted(
            {(item.subject_id, item.relation, item.object_id) for item in candidates}
        )
        for edge in edges:
            matching = tuple(
                item
                for item in candidates
                if (item.subject_id, item.relation, item.object_id) == edge
            )
            distinct = _distinct_observations(matching)
            if len(distinct) < minimum_occurrences:
                continue
            ordered = tuple(sorted(distinct, key=lambda item: item.observed_at))
            return RelationshipPatternProposal(
                edge[0],
                edge[1],
                edge[2],
                len(ordered),
                ordered[0].observed_at,
                ordered[-1].observed_at,
                min(item.confidence for item in ordered),
                tuple(evidence_id for item in ordered for evidence_id in item.evidence_ids),
            )
        return None


def _distinct_observations(
    observations: Iterable[RelationshipObservation],
) -> tuple[RelationshipObservation, ...]:
    distinct: list[RelationshipObservation] = []
    seen_evidence: set[tuple[str, ...]] = set()
    for item in observations:
        key = tuple(sorted(item.evidence_ids))
        if key not in seen_evidence:
            seen_evidence.add(key)
            distinct.append(item)
    return tuple(distinct)


def _validate_time(value: datetime, label: str) -> None:
    if value.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
