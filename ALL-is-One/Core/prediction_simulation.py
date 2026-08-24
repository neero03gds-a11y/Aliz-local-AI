"""Bounded scenario representation for COGNITION 20.37."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class ScenarioOutcome:
    outcome_id: str
    description_key: str
    likelihood: float
    consequence_weight: float
    evidence_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.outcome_id.strip() or not self.description_key.strip():
            raise ValueError("Scenario outcomes require identity and description key.")
        if not 0.0 <= self.likelihood <= 1.0:
            raise ValueError("Scenario likelihood must be between 0 and 1.")
        if not -1.0 <= self.consequence_weight <= 1.0:
            raise ValueError("Scenario consequence weight must be between -1 and 1.")
        if len(set(self.evidence_ids)) != len(self.evidence_ids) or any(
            not value.strip() for value in self.evidence_ids
        ):
            raise ValueError("Scenario evidence identifiers must be unique and non-blank.")


@dataclass(frozen=True, slots=True)
class ScenarioSnapshot:
    scenario_id: str
    world_model_reference: str
    assumption_references: tuple[str, ...]
    outcomes: tuple[ScenarioOutcome, ...]
    uncertainty: float
    created_at: datetime

    MAX_ASSUMPTIONS = 16
    MAX_OUTCOMES = 8

    def __post_init__(self) -> None:
        if not self.scenario_id.strip() or not self.world_model_reference.strip():
            raise ValueError("Scenario requires identity and World Model reference.")
        if self.created_at.tzinfo is None:
            raise ValueError("Scenario creation time must be timezone-aware.")
        if not 0.0 <= self.uncertainty <= 1.0:
            raise ValueError("Scenario uncertainty must be between 0 and 1.")
        if len(self.assumption_references) > self.MAX_ASSUMPTIONS:
            raise ValueError("Scenario assumption limit exceeded.")
        if not self.outcomes or len(self.outcomes) > self.MAX_OUTCOMES:
            raise ValueError("Scenario must contain 1 to 8 outcomes.")
        if len(set(self.assumption_references)) != len(self.assumption_references):
            raise ValueError("Scenario assumptions must be unique.")
        outcome_ids = tuple(item.outcome_id for item in self.outcomes)
        if len(set(outcome_ids)) != len(outcome_ids):
            raise ValueError("Scenario outcome identifiers must be unique.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "scenario_id": self.scenario_id,
                "world_model_reference": self.world_model_reference,
                "assumption_count": len(self.assumption_references),
                "outcome_count": len(self.outcomes),
                "outcome_ids": tuple(item.outcome_id for item in self.outcomes),
                "uncertainty": self.uncertainty,
                "created_at": self.created_at.isoformat(),
                "is_decision": False,
                "is_prediction_fact": False,
                "execution_enabled": False,
            }
        )


class PredictionSimulationService:
    """Sort supplied alternatives deterministically; does not invent outcomes."""

    def build(
        self,
        *,
        scenario_id: str,
        world_model_reference: str,
        assumption_references: Iterable[str],
        outcomes: Iterable[ScenarioOutcome],
        uncertainty: float,
        created_at: datetime,
    ) -> ScenarioSnapshot:
        ordered = tuple(sorted(outcomes, key=lambda item: item.outcome_id))
        return ScenarioSnapshot(
            scenario_id,
            world_model_reference,
            tuple(assumption_references),
            ordered,
            uncertainty,
            created_at,
        )
