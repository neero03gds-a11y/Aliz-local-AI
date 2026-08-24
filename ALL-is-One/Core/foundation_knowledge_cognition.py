"""Evidence-preserving Foundation Knowledge input for Cognition."""

from __future__ import annotations

from datetime import datetime, timezone

from Core.cognition_evidence import (
    CognitionEvidenceReference, CognitionSourceKind, CognitionStatement,
    CognitionStatementKind, CognitionTruthStatus,
)
from Core.foundation_knowledge import FoundationKnowledgeItem


class FoundationKnowledgeCognitionBridge:
    def statement(self, item: FoundationKnowledgeItem, *, locale: str = "hu") -> CognitionStatement:
        if locale not in {"hu", "en"}:
            raise ValueError("Foundation Knowledge cognition locale must be hu or en.")
        evidence = CognitionEvidenceReference(
            CognitionSourceKind.KNOWLEDGE_RECORD, item.knowledge_id,
            "foundation_knowledge", item.confidence, datetime.now(timezone.utc),
            source_reference=item.source_reference,
        )
        return CognitionStatement(
            CognitionStatementKind.KNOWLEDGE_ASSERTION, CognitionTruthStatus.SOURCED,
            {item.concept: item.statement[locale]}, (evidence,), item.confidence,
            {"subject_id": item.knowledge_id, "domain": item.domain.value, "locale": locale},
        )
