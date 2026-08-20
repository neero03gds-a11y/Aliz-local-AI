"""Evidence-preserving Cognitive Integration for COGNITION 20.41."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType


class IntegrationReferenceKind(StrEnum):
    PERCEPT = "percept"
    ATTENTION = "attention"
    CHANNEL = "channel"
    WORLD_MODEL = "world_model"
    CAUSAL_CLAIM = "causal_claim"
    SCENARIO = "scenario"
    GOAL = "goal"
    SIGNIFICANCE = "significance"
    VALUE = "value"


@dataclass(frozen=True, slots=True)
class IntegrationReference:
    kind: IntegrationReferenceKind
    reference_id: str
    evidence_ids: tuple[str, ...]
    confidence: float
    relevance: float
    contradicted_by: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.reference_id.strip():
            raise ValueError("Integration references require identity.")
        if not 0.0 <= self.confidence <= 1.0 or not 0.0 <= self.relevance <= 1.0:
            raise ValueError("Integration confidence/relevance must be between 0 and 1.")
        if len(set(self.evidence_ids)) != len(self.evidence_ids) or len(set(self.contradicted_by)) != len(self.contradicted_by):
            raise ValueError("Integration evidence and contradiction references must be unique.")


@dataclass(frozen=True, slots=True)
class CognitiveIntegrationSnapshot:
    integration_id: str
    references: tuple[IntegrationReference, ...]
    created_at: datetime

    MAX_REFERENCES = 128

    def __post_init__(self) -> None:
        if not self.integration_id.strip():
            raise ValueError("Cognitive Integration requires identity.")
        if self.created_at.tzinfo is None:
            raise ValueError("Cognitive Integration time must be timezone-aware.")
        if not self.references or len(self.references) > self.MAX_REFERENCES:
            raise ValueError("Cognitive Integration requires 1 to 128 references.")
        keys = tuple((item.kind, item.reference_id) for item in self.references)
        if len(set(keys)) != len(keys):
            raise ValueError("Cognitive Integration references must be unique per kind.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "integration_id": self.integration_id,
                "reference_count": len(self.references),
                "kinds": tuple(sorted({item.kind.value for item in self.references})),
                "contradiction_count": sum(bool(item.contradicted_by) for item in self.references),
                "payload_included": False,
                "is_decision": False,
                "execution_enabled": False,
            }
        )


class CognitiveIntegrationService:
    def integrate(self, integration_id: str, references: Iterable[IntegrationReference], *, created_at: datetime) -> CognitiveIntegrationSnapshot:
        return CognitiveIntegrationSnapshot(integration_id, tuple(references), created_at)
