"""Truthful readiness contract for the complete Developer Alpha product journey."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class AlphaJourneyGateStatus(StrEnum):
    READY = "ready"
    BLOCKED = "blocked"
    PERSONAL_TEST_REQUIRED = "personal_test_required"


@dataclass(frozen=True, slots=True)
class AlphaJourneyStageEvidence:
    stage_id: str
    required_checks: Mapping[str, bool]
    personal_test_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.stage_id.strip() or not self.required_checks:
            raise ValueError("Alpha journey stages require an identity and checks.")
        if any(not key.strip() for key in self.required_checks):
            raise ValueError("Alpha journey check identifiers cannot be empty.")
        object.__setattr__(self, "required_checks", MappingProxyType(dict(self.required_checks)))


@dataclass(frozen=True, slots=True)
class AlphaJourneyEvidence:
    startup: AlphaJourneyStageEvidence
    communication: AlphaJourneyStageEvidence
    approved_operation: AlphaJourneyStageEvidence
    shutdown_recovery: AlphaJourneyStageEvidence
    package_update: AlphaJourneyStageEvidence
    personally_accepted: bool = False

    def stages(self) -> tuple[AlphaJourneyStageEvidence, ...]:
        return (
            self.startup,
            self.communication,
            self.approved_operation,
            self.shutdown_recovery,
            self.package_update,
        )


@dataclass(frozen=True, slots=True)
class AlphaJourneyReport:
    stages: tuple[Mapping[str, object], ...]
    technical_ready: bool
    personally_accepted: bool
    release_ready: bool
    blockers: tuple[str, ...]
    pending_personal_tests: tuple[str, ...]

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType({
            "schema": "developer_alpha_product_journey.v1",
            "stages": tuple(dict(stage) for stage in self.stages),
            "technical_ready": self.technical_ready,
            "personally_accepted": self.personally_accepted,
            "release_ready": self.release_ready,
            "blockers": self.blockers,
            "pending_personal_tests": self.pending_personal_tests,
            "authority": "read_only_no_execution_authority",
        })


class DeveloperAlphaProductJourneyService:
    """Evaluate evidence without starting a runtime or granting an action."""

    EXPECTED_STAGE_IDS = (
        "startup",
        "communication",
        "approved_operation",
        "shutdown_recovery",
        "package_update",
    )

    def evaluate(self, evidence: AlphaJourneyEvidence) -> AlphaJourneyReport:
        stages: list[Mapping[str, object]] = []
        blockers: list[str] = []
        personal_tests: list[str] = []
        for expected_id, stage in zip(self.EXPECTED_STAGE_IDS, evidence.stages(), strict=True):
            if stage.stage_id != expected_id:
                raise ValueError(f"Expected Alpha journey stage: {expected_id}.")
            failed = tuple(key for key, passed in stage.required_checks.items() if not passed)
            if failed:
                status = AlphaJourneyGateStatus.BLOCKED
                blockers.append(stage.stage_id)
            elif stage.personal_test_ids:
                status = AlphaJourneyGateStatus.PERSONAL_TEST_REQUIRED
            else:
                status = AlphaJourneyGateStatus.READY
            personal_tests.extend(stage.personal_test_ids)
            stages.append(MappingProxyType({
                "stage_id": stage.stage_id,
                "status": status.value,
                "checks": dict(stage.required_checks),
                "failed_checks": failed,
                "personal_test_ids": stage.personal_test_ids,
            }))
        unique_tests = tuple(dict.fromkeys(personal_tests))
        technical_ready = not blockers
        personally_accepted = (
            technical_ready and evidence.personally_accepted and not unique_tests
        )
        return AlphaJourneyReport(
            tuple(stages), technical_ready, personally_accepted,
            technical_ready and personally_accepted, tuple(blockers), unique_tests,
        )
