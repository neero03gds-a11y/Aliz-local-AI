"""Versioned, declarative and side-effect-free local inference rules.

The first inference engine deliberately supports equality conditions only.
Rules consume resolved sourced semantic values and produce a labelled
``derived`` CognitionStatement.  They cannot call providers, persist results,
approve actions, execute integrations or create new rules.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.semantic_state import (
    SemanticAssertionStatus,
    SemanticPredicateStatus,
    SemanticScalar,
    SemanticStateSnapshot,
)


class InferenceOperator(StrEnum):
    EQUALS = "equals"


class InferenceStatus(StrEnum):
    PRODUCED = "produced"
    RULE_NOT_FOUND = "rule_not_found"
    INPUT_MISSING = "input_missing"
    INPUT_CONFLICTED = "input_conflicted"
    INPUT_NOT_SOURCED = "input_not_sourced"
    CONDITION_NOT_MET = "condition_not_met"


@dataclass(frozen=True, slots=True)
class InferenceCondition:
    subject_id: str
    predicate: str
    expected_value: SemanticScalar
    operator: InferenceOperator = InferenceOperator.EQUALS

    def __post_init__(self) -> None:
        if not self.subject_id.strip() or not self.predicate.strip():
            raise ValueError("Inference conditions require subject and predicate.")
        _validate_scalar(self.expected_value)


@dataclass(frozen=True, slots=True)
class InferenceConclusion:
    subject_id: str
    predicate: str
    value: SemanticScalar

    def __post_init__(self) -> None:
        if not self.subject_id.strip() or not self.predicate.strip():
            raise ValueError("Inference conclusions require subject and predicate.")
        _validate_scalar(self.value)


@dataclass(frozen=True, slots=True)
class LocalInferenceRule:
    rule_id: str
    version: str
    conditions: tuple[InferenceCondition, ...]
    conclusion: InferenceConclusion
    confidence_cap: float = 1.0

    def __post_init__(self) -> None:
        if not self.rule_id.strip() or not self.version.strip():
            raise ValueError("Inference rules require an id and version.")
        if not self.conditions:
            raise ValueError("Inference rules require at least one condition.")
        if len(set(self.conditions)) != len(self.conditions):
            raise ValueError("Inference rule conditions must be unique.")
        if not 0.0 <= self.confidence_cap <= 1.0:
            raise ValueError("Inference rule confidence cap must be between 0.0 and 1.0.")


class LocalInferenceRuleCatalog:
    """Explicit rule registry; runtime/provider output cannot mutate it implicitly."""

    def __init__(self, rules: tuple[LocalInferenceRule, ...] = ()) -> None:
        self._rules: dict[tuple[str, str], LocalInferenceRule] = {}
        for rule in rules:
            self.register(rule)

    def register(self, rule: LocalInferenceRule) -> None:
        if not isinstance(rule, LocalInferenceRule):
            raise TypeError("The inference catalog accepts LocalInferenceRule objects only.")
        key = (rule.rule_id, rule.version)
        if key in self._rules:
            raise ValueError(f"Inference rule already registered: {rule.rule_id}@{rule.version}")
        self._rules[key] = rule

    def get(self, rule_id: str, version: str) -> LocalInferenceRule | None:
        return self._rules.get((rule_id, version))

    def describe(self) -> tuple[Mapping[str, object], ...]:
        return tuple(
            MappingProxyType(
                {
                    "rule_id": rule.rule_id,
                    "version": rule.version,
                    "condition_count": len(rule.conditions),
                    "conclusion_predicate": rule.conclusion.predicate,
                    "confidence_cap": rule.confidence_cap,
                }
            )
            for rule in sorted(self._rules.values(), key=lambda item: (item.rule_id, item.version))
        )


@dataclass(frozen=True, slots=True)
class LocalInferenceResult:
    status: InferenceStatus
    reason: str
    rule_id: str
    rule_version: str
    statement: CognitionStatement | None = None

    @property
    def produced(self) -> bool:
        return self.status is InferenceStatus.PRODUCED and self.statement is not None

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "reason": self.reason,
                "rule_id": self.rule_id,
                "rule_version": self.rule_version,
                "produced": self.produced,
                "statement_id": self.statement.statement_id if self.statement else None,
            }
        )


class LocalInferenceEngine:
    def __init__(self, catalog: LocalInferenceRuleCatalog) -> None:
        self._catalog = catalog
        self._evidence = CognitionEvidenceService()

    def evaluate(
        self,
        *,
        rule_id: str,
        version: str,
        snapshots: Mapping[str, SemanticStateSnapshot],
    ) -> LocalInferenceResult:
        rule = self._catalog.get(rule_id, version)
        if rule is None:
            return self._result(InferenceStatus.RULE_NOT_FOUND, "No exact rule version is registered.", rule_id, version)

        matched_evidence: list[CognitionEvidenceReference] = []
        matched_confidences: list[float] = []
        for condition in rule.conditions:
            snapshot = snapshots.get(condition.subject_id)
            predicate = snapshot.predicates.get(condition.predicate) if snapshot else None
            if predicate is None:
                return self._result(InferenceStatus.INPUT_MISSING, "A required semantic input is missing.", rule_id, version)
            if predicate.status is SemanticPredicateStatus.CONFLICTED:
                return self._result(InferenceStatus.INPUT_CONFLICTED, "A required semantic input is conflicted.", rule_id, version)
            actual = predicate.sourced_value
            if actual is None:
                return self._result(InferenceStatus.INPUT_NOT_SOURCED, "A required semantic input is not a current sourced value.", rule_id, version)
            if not _same_scalar(actual, condition.expected_value):
                return self._result(InferenceStatus.CONDITION_NOT_MET, "A rule condition is not satisfied.", rule_id, version)
            assertions = tuple(
                item
                for item in predicate.assertions
                if item.status is SemanticAssertionStatus.CURRENT
                and item.truth_status is CognitionTruthStatus.SOURCED
                and _same_scalar(item.value, condition.expected_value)
            )
            for assertion in assertions:
                matched_confidences.append(assertion.confidence)
                for reference in assertion.evidence:
                    if all(reference.evidence_id != item.evidence_id for item in matched_evidence):
                        matched_evidence.append(reference)

        confidence = min(rule.confidence_cap, *matched_confidences)
        statement = self._evidence.derive(
            kind=CognitionStatementKind.INFERENCE,
            payload={
                rule.conclusion.predicate: rule.conclusion.value,
            },
            evidence=tuple(matched_evidence),
            confidence=confidence,
            metadata={
                "conclusion_subject_id": rule.conclusion.subject_id,
                "rule_id": rule.rule_id,
                "rule_version": rule.version,
            },
        )
        return LocalInferenceResult(
            InferenceStatus.PRODUCED,
            "All declared sourced conditions matched the exact rule version.",
            rule.rule_id,
            rule.version,
            statement,
        )

    @staticmethod
    def _result(status: InferenceStatus, reason: str, rule_id: str, version: str) -> LocalInferenceResult:
        return LocalInferenceResult(status, reason, rule_id, version)


def _same_scalar(left: SemanticScalar, right: SemanticScalar) -> bool:
    return type(left) is type(right) and left == right


def _validate_scalar(value: object) -> None:
    if not isinstance(value, (str, int, float, bool)):
        raise ValueError("Inference rules currently support scalar values only.")
    if isinstance(value, str) and not value.strip():
        raise ValueError("Inference rule string values cannot be blank.")
