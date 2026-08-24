"""Functional, non-emotional significance weighting for COGNITION 20.39."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class SignificanceSignal:
    reference_id: str
    urgency: float
    threat: float
    opportunity: float
    novelty: float
    history: float
    confidence: float

    def __post_init__(self) -> None:
        if not self.reference_id.strip():
            raise ValueError("Significance signals require a reference.")
        for value in (self.urgency, self.threat, self.opportunity, self.novelty, self.history, self.confidence):
            if not 0.0 <= value <= 1.0:
                raise ValueError("Significance weights must be between 0 and 1.")

    @property
    def score(self) -> float:
        raw = self.urgency * 0.25 + self.threat * 0.30 + self.opportunity * 0.15 + self.novelty * 0.10 + self.history * 0.20
        return round(raw * self.confidence, 6)


class SignificanceWeightingService:
    MAX_SIGNALS = 64

    def rank(self, signals: Iterable[SignificanceSignal]) -> tuple[SignificanceSignal, ...]:
        values = tuple(signals)
        if len(values) > self.MAX_SIGNALS:
            raise ValueError("Significance signal limit exceeded.")
        ids = tuple(item.reference_id for item in values)
        if len(set(ids)) != len(ids):
            raise ValueError("Significance signal references must be unique.")
        return tuple(sorted(values, key=lambda item: (-item.score, item.reference_id)))

    def diagnostic(self, signals: Iterable[SignificanceSignal]) -> Mapping[str, object]:
        ranked = self.rank(signals)
        return MappingProxyType(
            {
                "signal_count": len(ranked),
                "references": tuple(item.reference_id for item in ranked),
                "scores": tuple(item.score for item in ranked),
                "represents_emotion": False,
                "execution_enabled": False,
            }
        )
