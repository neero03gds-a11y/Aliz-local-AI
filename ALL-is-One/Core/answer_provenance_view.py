"""User-facing, payload-free provenance summary for a local answer decision."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from Core.cognition_evidence import CognitionSourceKind, CognitionStatement
from Core.local_answer_pipeline import LocalAnswerPipelineResult


@dataclass(frozen=True, slots=True)
class AnswerProvenanceView:
    route: str
    source_count: int
    memory_source_count: int
    knowledge_source_count: int
    minimum_confidence: float | None
    had_conflict: bool
    source_ids: tuple[str, ...]

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": "answer_provenance.v1",
                "route": self.route,
                "source_count": self.source_count,
                "memory_source_count": self.memory_source_count,
                "knowledge_source_count": self.knowledge_source_count,
                "minimum_confidence": self.minimum_confidence,
                "had_conflict": self.had_conflict,
                "source_ids": self.source_ids,
                "contains_payload": False,
            }
        )


class AnswerProvenanceViewService:
    def build(
        self,
        result: LocalAnswerPipelineResult,
        *,
        statements: tuple[CognitionStatement, ...],
    ) -> AnswerProvenanceView:
        evidence = tuple(reference for statement in statements for reference in statement.evidence)
        unique = {reference.source_id: reference for reference in evidence}
        route = {
            "local_response": "local",
            "clarification_required": "clarification",
            "provider_assistance_eligible": "provider_assistance_eligible",
        }[result.status.value]
        return AnswerProvenanceView(
            route,
            len(unique),
            sum(item.source_kind is CognitionSourceKind.MEMORY_RECORD for item in unique.values()),
            sum(item.source_kind is CognitionSourceKind.KNOWLEDGE_RECORD for item in unique.values()),
            min((item.confidence for item in unique.values()), default=None),
            result.status.value == "clarification_required",
            tuple(sorted(unique)),
        )
