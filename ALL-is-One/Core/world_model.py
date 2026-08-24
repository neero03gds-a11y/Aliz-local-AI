"""Evidence-labelled bounded World Model for COGNITION 20.35."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType
from typing import TypeAlias


WorldScalar: TypeAlias = str | int | float | bool


class WorldTruthStatus(StrEnum):
    SOURCED = "sourced"
    DERIVED = "derived"
    CONFLICTED = "conflicted"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class WorldEntity:
    entity_id: str
    entity_type: str
    attributes: Mapping[str, WorldScalar]
    truth_status: WorldTruthStatus
    evidence_ids: tuple[str, ...]
    confidence: float

    def __post_init__(self) -> None:
        if not self.entity_id.strip() or not self.entity_type.strip():
            raise ValueError("World entities require identity and type.")
        _validate_confidence(self.confidence)
        _validate_payload(self.attributes)
        _validate_evidence(self.truth_status, self.evidence_ids)
        object.__setattr__(self, "attributes", MappingProxyType(dict(self.attributes)))


@dataclass(frozen=True, slots=True)
class WorldRelation:
    relation_id: str
    subject_id: str
    predicate: str
    object_id: str
    truth_status: WorldTruthStatus
    evidence_ids: tuple[str, ...]
    confidence: float

    def __post_init__(self) -> None:
        if not all(
            value.strip()
            for value in (self.relation_id, self.subject_id, self.predicate, self.object_id)
        ):
            raise ValueError("World relations require identity, subject, predicate and object.")
        _validate_confidence(self.confidence)
        _validate_evidence(self.truth_status, self.evidence_ids)


@dataclass(frozen=True, slots=True)
class WorldModelSnapshot:
    entities: tuple[WorldEntity, ...]
    relations: tuple[WorldRelation, ...]
    created_at: datetime

    MAX_ENTITIES = 64
    MAX_RELATIONS = 128

    def __post_init__(self) -> None:
        if self.created_at.tzinfo is None:
            raise ValueError("World Model snapshot time must be timezone-aware.")
        if len(self.entities) > self.MAX_ENTITIES or len(self.relations) > self.MAX_RELATIONS:
            raise ValueError("World Model bounds exceeded.")
        entity_ids = tuple(item.entity_id for item in self.entities)
        relation_ids = tuple(item.relation_id for item in self.relations)
        if len(set(entity_ids)) != len(entity_ids):
            raise ValueError("World Model entity identifiers must be unique.")
        if len(set(relation_ids)) != len(relation_ids):
            raise ValueError("World Model relation identifiers must be unique.")
        known = set(entity_ids)
        if any(item.subject_id not in known or item.object_id not in known for item in self.relations):
            raise ValueError("World Model relations must reference known entities.")

    def diagnostic(self) -> Mapping[str, object]:
        statuses = {
            status.value: sum(item.truth_status is status for item in (*self.entities, *self.relations))
            for status in WorldTruthStatus
        }
        return MappingProxyType(
            {
                "entity_count": len(self.entities),
                "relation_count": len(self.relations),
                "truth_status_counts": MappingProxyType(statuses),
                "created_at": self.created_at.isoformat(),
                "payload_included": False,
                "canonical": False,
                "execution_enabled": False,
            }
        )


class WorldModelService:
    def build(
        self,
        *,
        entities: Iterable[WorldEntity],
        relations: Iterable[WorldRelation],
        created_at: datetime,
    ) -> WorldModelSnapshot:
        return WorldModelSnapshot(tuple(entities), tuple(relations), created_at)


def _validate_confidence(value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ValueError("World Model confidence must be between 0 and 1.")


def _validate_evidence(status: WorldTruthStatus, evidence_ids: tuple[str, ...]) -> None:
    if len(set(evidence_ids)) != len(evidence_ids) or any(not item.strip() for item in evidence_ids):
        raise ValueError("World Model evidence identifiers must be non-blank and unique.")
    if status is not WorldTruthStatus.UNKNOWN and not evidence_ids:
        raise ValueError("Known World Model states require evidence.")
    if status is WorldTruthStatus.UNKNOWN and evidence_ids:
        raise ValueError("Unknown World Model states cannot claim supporting evidence.")


def _validate_payload(payload: Mapping[str, WorldScalar]) -> None:
    if len(payload) > 16:
        raise ValueError("World entity attribute limit exceeded.")
    for key, value in payload.items():
        if not isinstance(key, str) or not key.strip():
            raise ValueError("World entity attribute keys cannot be blank.")
        if not isinstance(value, (str, int, float, bool)):
            raise ValueError("World entity attributes must be scalar.")
        if isinstance(value, str) and not value.strip():
            raise ValueError("World entity string attributes cannot be blank.")
