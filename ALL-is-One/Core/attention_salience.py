"""Deterministic, payload-free Attention/Salience for COGNITION 20.33."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class AttentionCandidate:
    reference_id: str
    source_kind: str
    relevance: float
    urgency: float
    novelty: float
    goal_relation: float
    risk: float
    confidence: float

    def __post_init__(self) -> None:
        if not self.reference_id.strip() or not self.source_kind.strip():
            raise ValueError("Attention candidates require stable source identity.")
        for label, value in (
            ("relevance", self.relevance),
            ("urgency", self.urgency),
            ("novelty", self.novelty),
            ("goal_relation", self.goal_relation),
            ("risk", self.risk),
            ("confidence", self.confidence),
        ):
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Attention {label} must be between 0 and 1.")

    @property
    def score(self) -> float:
        raw = (
            self.relevance * 0.25
            + self.urgency * 0.20
            + self.novelty * 0.10
            + self.goal_relation * 0.20
            + self.risk * 0.25
        )
        return round(raw * self.confidence, 6)


@dataclass(frozen=True, slots=True)
class AttentionSnapshot:
    selected: tuple[AttentionCandidate, ...]
    considered_count: int
    limit: int

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "considered_count": self.considered_count,
                "selected_count": len(self.selected),
                "limit": self.limit,
                "references": tuple(item.reference_id for item in self.selected),
                "scores": tuple(item.score for item in self.selected),
                "deterministic": True,
                "payload_included": False,
                "execution_enabled": False,
            }
        )


class AttentionService:
    MAX_SELECTED = 8
    MAX_CONSIDERED = 64

    def prioritize(
        self,
        candidates: Iterable[AttentionCandidate],
        *,
        limit: int = MAX_SELECTED,
    ) -> AttentionSnapshot:
        values = tuple(candidates)
        if len(values) > self.MAX_CONSIDERED:
            raise ValueError("Attention candidate limit exceeded.")
        if not 1 <= limit <= self.MAX_SELECTED:
            raise ValueError("Attention selection limit must be between 1 and 8.")
        ids = tuple(item.reference_id for item in values)
        if len(set(ids)) != len(ids):
            raise ValueError("Attention candidate references must be unique.")
        selected = tuple(
            sorted(values, key=lambda item: (-item.score, item.reference_id))[:limit]
        )
        return AttentionSnapshot(selected, len(values), limit)
