"""Truthful technical readiness report for the expanded Cognitive Alpha."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class CognitiveAlphaGateStatus(StrEnum):
    READY = "ready"
    BLOCKED = "blocked"
    PERSONAL_TEST_REQUIRED = "personal_test_required"


@dataclass(frozen=True, slots=True)
class CognitiveAlphaEvidence:
    foundation_item_count: int
    foundation_integrity_verified: bool
    cognition_route_self_tested: bool
    skill_lifecycle_self_tested: bool
    dashboard_snapshot_self_tested: bool
    pending_personal_test_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class CognitiveAlphaReadinessReport:
    gates: Mapping[str, CognitiveAlphaGateStatus]
    technical_ready: bool
    release_ready: bool
    blockers: tuple[str, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "gates", MappingProxyType(dict(self.gates)))

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "schema": "cognitive_alpha_readiness.v1",
            "gates": {key: value.value for key, value in self.gates.items()},
            "technical_ready": self.technical_ready,
            "release_ready": self.release_ready,
            "blockers": self.blockers,
            "personal_acceptance_claimed": False,
        })


class CognitiveAlphaReadinessService:
    def evaluate(self, evidence: CognitiveAlphaEvidence) -> CognitiveAlphaReadinessReport:
        gates = {
            "foundation_knowledge": CognitiveAlphaGateStatus.READY if evidence.foundation_item_count >= 80 and evidence.foundation_integrity_verified else CognitiveAlphaGateStatus.BLOCKED,
            "local_first_cognition": CognitiveAlphaGateStatus.READY if evidence.cognition_route_self_tested else CognitiveAlphaGateStatus.BLOCKED,
            "skill_lifecycle": CognitiveAlphaGateStatus.READY if evidence.skill_lifecycle_self_tested else CognitiveAlphaGateStatus.BLOCKED,
            "dashboard_read_model": CognitiveAlphaGateStatus.READY if evidence.dashboard_snapshot_self_tested else CognitiveAlphaGateStatus.BLOCKED,
            "personal_acceptance": CognitiveAlphaGateStatus.PERSONAL_TEST_REQUIRED if evidence.pending_personal_test_ids else CognitiveAlphaGateStatus.READY,
        }
        blockers = tuple(key for key, status in gates.items() if status is CognitiveAlphaGateStatus.BLOCKED)
        technical_ready = not blockers
        release_ready = technical_ready and not evidence.pending_personal_test_ids
        return CognitiveAlphaReadinessReport(gates, technical_ready, release_ready, blockers)
