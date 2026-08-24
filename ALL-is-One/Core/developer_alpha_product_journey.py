"""Truthful readiness contract for the complete Developer Alpha product journey."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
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
class AlphaJourneyContractSnapshot:
    schema: str
    source: str
    observed_at: datetime
    valid_until: datetime
    facts: Mapping[str, object]

    def __post_init__(self) -> None:
        if not self.schema.strip() or not self.source.strip():
            raise ValueError("Alpha contract snapshots require schema and source.")
        if self.observed_at.tzinfo is None or self.valid_until.tzinfo is None:
            raise ValueError("Alpha contract snapshot times must be timezone-aware.")
        if self.valid_until < self.observed_at:
            raise ValueError("Alpha contract snapshot validity cannot predate observation.")
        object.__setattr__(self, "facts", MappingProxyType(dict(self.facts)))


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


class DeveloperAlphaJourneyEvidenceBuilder:
    """Translate existing bounded contract snapshots into exact readiness checks."""

    def build(
        self,
        *,
        runtime: AlphaJourneyContractSnapshot,
        communication: AlphaJourneyContractSnapshot,
        operation: AlphaJourneyContractSnapshot,
        lifecycle: AlphaJourneyContractSnapshot,
        distribution: AlphaJourneyContractSnapshot,
        evaluated_at: datetime,
        personal_test_ids: tuple[str, ...] = ("UT-035",),
        personally_accepted: bool = False,
    ) -> AlphaJourneyEvidence:
        if evaluated_at.tzinfo is None:
            raise ValueError("Alpha journey evaluation time must be timezone-aware.")
        tests = personal_test_ids
        return AlphaJourneyEvidence(
            AlphaJourneyStageEvidence("startup", {
                **self._snapshot_checks(runtime, "developer_alpha_runtime_evidence.v1", evaluated_at),
                "supervisor_ready": self._equals(runtime.facts, "supervisor_state", "ready"),
                "core_ready": self._equals(runtime.facts, "core_state", "ready"),
                "dashboard_ready": self._equals(runtime.facts, "dashboard_state", "ready"),
                "build_identity_present": self._non_empty(runtime.facts, "build_identity"),
            }, tests),
            AlphaJourneyStageEvidence("communication", {
                **self._snapshot_checks(communication, "developer_alpha_communication_evidence.v1", evaluated_at),
                "write_route_ready": self._is_true(communication.facts, "write_ready"),
                "dictation_route_ready": self._is_true(communication.facts, "dictation_ready"),
                "conversation_route_ready": self._is_true(communication.facts, "conversation_ready"),
                "shared_context_ready": self._is_true(communication.facts, "shared_context_ready"),
            }, tests),
            AlphaJourneyStageEvidence("approved_operation", {
                **self._snapshot_checks(operation, "developer_alpha_operation_evidence.v1", evaluated_at),
                "proposal_visible": self._is_true(operation.facts, "proposal_visible"),
                "approval_bound": self._is_true(operation.facts, "approval_bound"),
                "execution_outcome_bound": self._is_true(operation.facts, "execution_outcome_bound"),
                "audit_payload_free": self._is_true(operation.facts, "audit_payload_free"),
            }, tests),
            AlphaJourneyStageEvidence("shutdown_recovery", {
                **self._snapshot_checks(lifecycle, "developer_alpha_lifecycle_evidence.v1", evaluated_at),
                "graceful_shutdown": self._is_true(lifecycle.facts, "graceful_shutdown"),
                "explicit_restart": self._is_true(lifecycle.facts, "explicit_restart"),
                "failure_state_published": self._is_true(lifecycle.facts, "failure_state_published"),
                "startup_rollback": self._is_true(lifecycle.facts, "startup_rollback"),
            }, tests),
            AlphaJourneyStageEvidence("package_update", {
                **self._snapshot_checks(distribution, "developer_alpha_distribution_evidence.v1", evaluated_at),
                "integrity_verified": self._is_true(distribution.facts, "integrity_verified"),
                "package_verified": self._is_true(distribution.facts, "package_verified"),
                "update_verified": self._is_true(distribution.facts, "update_verified"),
                "rollback_verified": self._is_true(distribution.facts, "rollback_verified"),
                "user_data_preserved": self._is_true(distribution.facts, "user_data_preserved"),
            }, tests),
            personally_accepted,
        )

    @staticmethod
    def _is_true(source: Mapping[str, object], key: str) -> bool:
        return source.get(key) is True

    @staticmethod
    def _equals(source: Mapping[str, object], key: str, expected: str) -> bool:
        return source.get(key) == expected

    @staticmethod
    def _non_empty(source: Mapping[str, object], key: str) -> bool:
        value = source.get(key)
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def _snapshot_checks(
        snapshot: AlphaJourneyContractSnapshot,
        expected_schema: str,
        evaluated_at: datetime,
    ) -> Mapping[str, bool]:
        return {
            "schema_valid": snapshot.schema == expected_schema,
            "source_present": bool(snapshot.source.strip()),
            "observation_not_future": snapshot.observed_at <= evaluated_at,
            "evidence_fresh": snapshot.observed_at <= evaluated_at <= snapshot.valid_until,
        }
