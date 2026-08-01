"""Side-effect-free response reflection for Cognition 20.6.

Reflection verifies traceability and labelling after local response
composition.  It cannot rewrite a response, alter evidence, learn, persist,
approve an action or execute anything.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from types import MappingProxyType
from uuid import uuid4

from Core.cognition_evidence import CognitionStatement, CognitionTruthStatus
from Core.response_composition import ComposedResponse, ResponseSegmentKind


class ReflectionIssueKind(StrEnum):
    STATEMENT_MISSING = "statement_missing"
    EVIDENCE_MISMATCH = "evidence_mismatch"
    LABEL_MISMATCH = "label_mismatch"
    CONFIDENCE_MISMATCH = "confidence_mismatch"


class ReflectionStatus(StrEnum):
    VERIFIED = "verified"
    REVIEW_REQUIRED = "review_required"


@dataclass(frozen=True, slots=True)
class ReflectionIssue:
    kind: ReflectionIssueKind
    segment_index: int
    statement_id: str

    def __post_init__(self) -> None:
        if self.segment_index < 0 or not self.statement_id.strip():
            raise ValueError("Reflection issues require a segment index and statement id.")


@dataclass(frozen=True, slots=True)
class ReflectionReport:
    response_id: str
    status: ReflectionStatus
    issues: tuple[ReflectionIssue, ...]
    checked_statement_ids: tuple[str, ...]
    report_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not self.response_id.strip() or not self.report_id.strip():
            raise ValueError("Reflection reports require response and report identifiers.")
        if len(set(self.checked_statement_ids)) != len(self.checked_statement_ids):
            raise ValueError("Checked statement identifiers must be unique.")
        expected = ReflectionStatus.REVIEW_REQUIRED if self.issues else ReflectionStatus.VERIFIED
        if self.status is not expected:
            raise ValueError("Reflection status must match the presence of issues.")

    @property
    def changed_response(self) -> bool:
        return False

    @property
    def created_learning(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "report_id": self.report_id,
                "response_id": self.response_id,
                "status": self.status.value,
                "issue_count": len(self.issues),
                "issue_kinds": tuple(issue.kind.value for issue in self.issues),
                "checked_statement_count": len(self.checked_statement_ids),
                "changed_response": False,
                "created_learning": False,
            }
        )


class ReflectionEngine:
    """Check response provenance without changing the inspected objects."""

    def inspect(
        self,
        response: ComposedResponse,
        *,
        statements: tuple[CognitionStatement, ...],
    ) -> ReflectionReport:
        if not isinstance(response, ComposedResponse):
            raise TypeError("Reflection accepts a ComposedResponse only.")
        if any(not isinstance(statement, CognitionStatement) for statement in statements):
            raise TypeError("Reflection accepts CognitionStatement evidence only.")
        by_id = {statement.statement_id: statement for statement in statements}
        if len(by_id) != len(statements):
            raise ValueError("Reflection statement identifiers must be unique.")

        issues: list[ReflectionIssue] = []
        checked: list[str] = []
        for index, segment in enumerate(response.segments):
            statement = by_id.get(segment.statement_id)
            if statement is None:
                issues.append(
                    ReflectionIssue(
                        ReflectionIssueKind.STATEMENT_MISSING, index, segment.statement_id
                    )
                )
                continue
            checked.append(statement.statement_id)
            expected_evidence = tuple(reference.evidence_id for reference in statement.evidence)
            if segment.evidence_ids != expected_evidence:
                issues.append(
                    ReflectionIssue(
                        ReflectionIssueKind.EVIDENCE_MISMATCH, index, statement.statement_id
                    )
                )
            if segment.kind is not _SEGMENT_KIND_BY_TRUTH_STATUS[statement.truth_status]:
                issues.append(
                    ReflectionIssue(
                        ReflectionIssueKind.LABEL_MISMATCH, index, statement.statement_id
                    )
                )
            if segment.confidence != statement.confidence:
                issues.append(
                    ReflectionIssue(
                        ReflectionIssueKind.CONFIDENCE_MISMATCH, index, statement.statement_id
                    )
                )

        status = ReflectionStatus.REVIEW_REQUIRED if issues else ReflectionStatus.VERIFIED
        return ReflectionReport(
            response.response_id,
            status,
            tuple(issues),
            tuple(dict.fromkeys(checked)),
        )


_SEGMENT_KIND_BY_TRUTH_STATUS = {
    CognitionTruthStatus.SOURCED: ResponseSegmentKind.FACT,
    CognitionTruthStatus.DERIVED: ResponseSegmentKind.INFERENCE,
    CognitionTruthStatus.UNTRUSTED: ResponseSegmentKind.UNCERTAINTY,
    CognitionTruthStatus.PROPOSED: ResponseSegmentKind.SUGGESTION,
}
