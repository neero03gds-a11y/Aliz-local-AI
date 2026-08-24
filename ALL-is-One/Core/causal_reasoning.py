"""Explicit causal-claim lifecycle for COGNITION 20.36.

The contract never upgrades correlation or hypothesis into causality.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class CausalClaimStatus(StrEnum):
    OBSERVED_RELATIONSHIP = "observed_relationship"
    CORRELATED = "correlated"
    HYPOTHESIS = "hypothesis"
    SUPPORTED = "supported"
    CONFIRMED = "confirmed"
    CONTRADICTED = "contradicted"


@dataclass(frozen=True, slots=True)
class CausalClaim:
    claim_id: str
    cause_reference: str
    effect_reference: str
    status: CausalClaimStatus
    evidence_ids: tuple[str, ...]
    confidence: float
    verification_reference: str | None = None

    def __post_init__(self) -> None:
        if not all(
            value.strip()
            for value in (self.claim_id, self.cause_reference, self.effect_reference)
        ):
            raise ValueError("Causal claims require stable identity and endpoints.")
        if self.cause_reference == self.effect_reference:
            raise ValueError("A causal claim requires distinct cause and effect references.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Causal confidence must be between 0 and 1.")
        if not self.evidence_ids or len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Causal claims require unique evidence references.")
        if any(not value.strip() for value in self.evidence_ids):
            raise ValueError("Causal evidence references cannot be blank.")
        if self.status is CausalClaimStatus.CONFIRMED:
            if len(self.evidence_ids) < 2 or not self.verification_reference or not self.verification_reference.strip():
                raise ValueError("Confirmed causality requires multiple evidence items and verification.")
        elif self.verification_reference is not None and not self.verification_reference.strip():
            raise ValueError("Causal verification reference cannot be blank.")

    @property
    def causality_confirmed(self) -> bool:
        return self.status is CausalClaimStatus.CONFIRMED

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "claim_id": self.claim_id,
                "cause_reference": self.cause_reference,
                "effect_reference": self.effect_reference,
                "status": self.status.value,
                "evidence_count": len(self.evidence_ids),
                "confidence": self.confidence,
                "has_verification": self.verification_reference is not None,
                "causality_confirmed": self.causality_confirmed,
                "canonical": False,
                "execution_enabled": False,
            }
        )
