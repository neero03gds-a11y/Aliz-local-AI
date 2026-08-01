"""Deterministic local explanation of current and potential capability state."""

from __future__ import annotations

from dataclasses import dataclass

from Core.capability_gap import CapabilityGap
from Core.potential_capability import PotentialCapabilityAssessment
from Core.response_composition import ResponseLanguage


@dataclass(frozen=True, slots=True)
class SelfCapabilityExplanation:
    text: str
    current_count: int
    gap_count: int
    potential_count: int
    vision_count: int
    used_provider: bool = False


class SelfExplanationService:
    def explain(
        self,
        *,
        current_capabilities: tuple[str, ...],
        gaps: tuple[CapabilityGap, ...],
        potentials: tuple[PotentialCapabilityAssessment, ...],
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> SelfCapabilityExplanation:
        potential = tuple(item for item in potentials if item.status.value == "potential")
        vision = tuple(item for item in potentials if item.status.value == "vision")
        if language is ResponseLanguage.HUNGARIAN:
            text = (
                f"Jelenleg {len(current_capabilities)} ellenőrzött képességem van. "
                f"{len(gaps)} hiányt ismerek. {len(potential)} képességhez ismert "
                f"fejlesztési út tartozik; {len(vision)} továbbra is jövőkép."
            )
        else:
            text = (
                f"I currently have {len(current_capabilities)} verified capabilities. "
                f"I know {len(gaps)} gaps. {len(potential)} capabilities have a known "
                f"development path; {len(vision)} remain vision."
            )
        return SelfCapabilityExplanation(
            text,
            len(current_capabilities),
            len(gaps),
            len(potential),
            len(vision),
        )
