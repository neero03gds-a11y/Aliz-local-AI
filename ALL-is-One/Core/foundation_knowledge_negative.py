"""Negative epistemic assertions for KNOWLEDGE 21.4."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class NegativeKnowledgeReason(StrEnum):
    NO_FRESH_EVIDENCE = "no_fresh_evidence"
    SOURCE_CONFLICT = "source_conflict"
    PROVIDER_ONLY = "provider_only"
    PERSONAL_ACCEPTANCE_MISSING = "personal_acceptance_missing"
    CAPABILITY_NOT_OPERATIONAL = "capability_not_operational"


@dataclass(frozen=True, slots=True)
class NegativeKnowledgeAssertion:
    subject_key: str
    reason: NegativeKnowledgeReason
    evidence_ids: tuple[str, ...]
    statement_key: str

    def __post_init__(self) -> None:
        if not self.subject_key.strip() or not self.statement_key.strip():
            raise ValueError("Negative knowledge requires symbolic subject and statement.")
        if len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Negative knowledge evidence must be unique.")


class FoundationKnowledgeNegativeService:
    def matrix(self, assertions: Iterable[NegativeKnowledgeAssertion]) -> Mapping[str, object]:
        values = tuple(assertions)
        if not values or len(values) > 128:
            raise ValueError("Negative knowledge matrix requires 1 to 128 assertions.")
        keys = tuple((item.subject_key, item.reason) for item in values)
        if len(set(keys)) != len(keys):
            raise ValueError("Negative knowledge assertions must be unique per subject and reason.")
        return MappingProxyType({
            "assertion_count": len(values),
            "reasons": tuple(sorted({item.reason.value for item in values})),
            "grants_authority": False,
            "changes_truth_status": False,
            "execution_enabled": False,
        })
