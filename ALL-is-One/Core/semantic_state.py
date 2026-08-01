"""Conflict-aware semantic state built from Cognition 20.0 statements.

The model groups already-labelled statements by subject and predicate.  It
does not parse language, infer missing values, resolve conflicts, persist
state or grant authority to provider output.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TypeAlias

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)


SemanticScalar: TypeAlias = str | int | float | bool


class SemanticAssertionStatus(StrEnum):
    CURRENT = "current"
    EXPIRED = "expired"


class SemanticPredicateStatus(StrEnum):
    RESOLVED = "resolved"
    CONFLICTED = "conflicted"
    EXPIRED_ONLY = "expired_only"
    HISTORICAL_ONLY = "historical_only"
    DERIVED_ONLY = "derived_only"
    UNTRUSTED_ONLY = "untrusted_only"
    PROPOSED_ONLY = "proposed_only"


@dataclass(frozen=True, slots=True)
class SemanticAssertion:
    """One scalar value linked back to a labelled cognition statement."""

    subject: str
    predicate: str
    value: SemanticScalar
    statement_id: str
    statement_kind: CognitionStatementKind
    truth_status: CognitionTruthStatus
    confidence: float
    evidence: tuple[CognitionEvidenceReference, ...]
    status: SemanticAssertionStatus

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.subject, self.predicate, self.statement_id)):
            raise ValueError("Semantic assertions require subject, predicate and statement id.")
        if not isinstance(self.value, (str, int, float, bool)) or isinstance(self.value, str) and not self.value.strip():
            raise ValueError("Semantic assertion values must be non-blank scalar values.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Semantic assertion confidence must be between 0.0 and 1.0.")
        if not self.evidence:
            raise ValueError("Semantic assertions require evidence references.")

    @property
    def evidence_ids(self) -> tuple[str, ...]:
        return tuple(item.evidence_id for item in self.evidence)


@dataclass(frozen=True, slots=True)
class SemanticPredicateState:
    """All current assertions for one predicate, without silently choosing."""

    predicate: str
    status: SemanticPredicateStatus
    assertions: tuple[SemanticAssertion, ...]

    @property
    def sourced_value(self) -> SemanticScalar | None:
        """Return one unambiguous sourced value; derived output cannot become fact."""
        sourced = tuple(
            item.value
            for item in self.assertions
            if item.status is SemanticAssertionStatus.CURRENT
            and item.truth_status is CognitionTruthStatus.SOURCED
            and item.statement_kind
            in {
                CognitionStatementKind.OBSERVATION,
                CognitionStatementKind.KNOWLEDGE_ASSERTION,
                CognitionStatementKind.CONTEXT_ASSERTION,
            }
        )
        unique = _unique_values(sourced)
        return unique[0] if len(unique) == 1 else None


@dataclass(frozen=True, slots=True)
class SemanticStateSnapshot:
    """Immutable semantic view for one subject at one explicit moment."""

    subject: str
    predicates: Mapping[str, SemanticPredicateState]
    created_at: datetime

    def __post_init__(self) -> None:
        if not self.subject.strip():
            raise ValueError("A semantic state snapshot requires a subject.")
        _validate_time(self.created_at, "Semantic state snapshot time")
        object.__setattr__(self, "predicates", MappingProxyType(dict(self.predicates)))

    def sourced_value(self, predicate: str) -> SemanticScalar | None:
        state = self.predicates.get(predicate)
        return state.sourced_value if state is not None else None

    def diagnostic(self) -> Mapping[str, object]:
        """Expose structure and conflicts, never semantic values."""
        return MappingProxyType(
            {
                "subject": self.subject,
                "predicate_count": len(self.predicates),
                "predicates": tuple(sorted(self.predicates)),
                "statuses": MappingProxyType(
                    {key: state.status.value for key, state in sorted(self.predicates.items())}
                ),
                "assertion_count": sum(len(state.assertions) for state in self.predicates.values()),
                "created_at": self.created_at.isoformat(),
            }
        )


class SemanticStateService:
    """Project labelled statements into a deterministic semantic snapshot."""

    def build(
        self,
        *,
        subject: str,
        statements: Iterable[CognitionStatement],
        now: datetime | None = None,
    ) -> SemanticStateSnapshot:
        if not subject.strip():
            raise ValueError("Semantic state requires a subject.")
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Semantic state build time")
        grouped: dict[str, list[SemanticAssertion]] = {}
        for statement in statements:
            if not isinstance(statement, CognitionStatement):
                raise TypeError("Semantic state accepts CognitionStatement objects only.")
            status = (
                SemanticAssertionStatus.CURRENT
                if all(item.is_current_at(moment) for item in statement.evidence)
                else SemanticAssertionStatus.EXPIRED
            )
            for predicate, value in statement.payload.items():
                scalar = _require_scalar(value)
                assertion = SemanticAssertion(
                    subject.strip(),
                    str(predicate).strip(),
                    scalar,
                    statement.statement_id,
                    statement.kind,
                    statement.truth_status,
                    statement.confidence,
                    statement.evidence,
                    status,
                )
                grouped.setdefault(assertion.predicate, []).append(assertion)

        predicate_states = {
            predicate: SemanticPredicateState(
                predicate,
                _predicate_status(tuple(assertions)),
                tuple(assertions),
            )
            for predicate, assertions in sorted(grouped.items())
        }
        return SemanticStateSnapshot(subject.strip(), predicate_states, moment)


def _predicate_status(assertions: tuple[SemanticAssertion, ...]) -> SemanticPredicateStatus:
    current = tuple(item for item in assertions if item.status is SemanticAssertionStatus.CURRENT)
    if not current:
        return SemanticPredicateStatus.EXPIRED_ONLY
    sourced = tuple(
        item
        for item in current
        if item.truth_status is CognitionTruthStatus.SOURCED
        and item.statement_kind
        in {
            CognitionStatementKind.OBSERVATION,
            CognitionStatementKind.KNOWLEDGE_ASSERTION,
            CognitionStatementKind.CONTEXT_ASSERTION,
        }
    )
    if len(_unique_values(item.value for item in sourced)) > 1:
        return SemanticPredicateStatus.CONFLICTED
    if sourced:
        return SemanticPredicateStatus.RESOLVED
    if any(item.statement_kind is CognitionStatementKind.MEMORY for item in current):
        return SemanticPredicateStatus.HISTORICAL_ONLY
    if any(item.truth_status is CognitionTruthStatus.UNTRUSTED for item in current):
        return SemanticPredicateStatus.UNTRUSTED_ONLY
    if any(item.truth_status is CognitionTruthStatus.DERIVED for item in current):
        return SemanticPredicateStatus.DERIVED_ONLY
    return SemanticPredicateStatus.PROPOSED_ONLY


def _unique_values(values: Iterable[SemanticScalar]) -> tuple[SemanticScalar, ...]:
    unique: list[SemanticScalar] = []
    for value in values:
        if not any(type(value) is type(existing) and value == existing for existing in unique):
            unique.append(value)
    return tuple(unique)


def _require_scalar(value: object) -> SemanticScalar:
    if not isinstance(value, (str, int, float, bool)):
        raise ValueError("Semantic state payloads currently support scalar values only.")
    if isinstance(value, str) and not value.strip():
        raise ValueError("Semantic state string values cannot be blank.")
    return value


def _validate_time(value: datetime, label: str) -> None:
    if value.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
