"""Bounded adapters from existing Alpha component reports to journey evidence."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Mapping

from Core.developer_alpha_product_journey import AlphaJourneyContractSnapshot


class DeveloperAlphaEvidenceSources:
    """Create payload-free evidence; never probe, start or mutate a component."""

    def __init__(self, *, validity: timedelta = timedelta(seconds=30)) -> None:
        if validity <= timedelta(0) or validity > timedelta(minutes=5):
            raise ValueError("Alpha evidence validity must be between zero and five minutes.")
        self._validity = validity

    def runtime(
        self,
        report: Mapping[str, object],
        *,
        core_state: str,
        dashboard_started: bool,
        observed_at: datetime,
    ) -> AlphaJourneyContractSnapshot:
        valid_report = report.get("schema") == "developer_alpha_runtime_status.v1"
        return self._snapshot(
            "developer_alpha_runtime_evidence.v1",
            "alpha_supervisor+core+dashboard_gateway",
            observed_at,
            {
                "supervisor_state": report.get("lifecycle") if valid_report else "unknown",
                "core_state": core_state,
                "dashboard_state": "ready" if dashboard_started else "not_ready",
                "build_identity": report.get("build_identity") if valid_report else None,
            },
        )

    def communication(
        self,
        *,
        write_route_available: bool,
        dictation_catalog: Mapping[str, object] | None,
        voice_status: Mapping[str, object] | None,
        shared_context_available: bool,
        observed_at: datetime,
    ) -> AlphaJourneyContractSnapshot:
        dictation_status = (dictation_catalog or {}).get("status")
        voice = voice_status or {}
        return self._snapshot(
            "developer_alpha_communication_evidence.v1",
            "dashboard_alpha_gateway+dictation_review+voice_session_gateway",
            observed_at,
            {
                "write_ready": write_route_available is True,
                "dictation_ready": dictation_status in {
                    "ready", "ready_for_explicit_integration",
                },
                "conversation_ready": (
                    voice.get("capture_available") is True
                    and voice.get("stores_transcript") is False
                ),
                "shared_context_ready": shared_context_available is True,
            },
        )

    def operation(
        self,
        *,
        action_review_available: bool,
        approval_contract_schema: str,
        execution_contract_schema: str,
        audit_payload_free: bool,
        observed_at: datetime,
    ) -> AlphaJourneyContractSnapshot:
        return self._snapshot(
            "developer_alpha_operation_evidence.v1",
            "core_action_review+authorization+execution+audit",
            observed_at,
            {
                "proposal_visible": action_review_available is True,
                "approval_bound": approval_contract_schema == "approval_outcome.v1",
                "execution_outcome_bound": execution_contract_schema == "action_execution.v1",
                "audit_payload_free": audit_payload_free is True,
            },
        )

    def lifecycle(
        self,
        *,
        graceful_shutdown_tested: bool,
        explicit_restart_tested: bool,
        failure_publication_tested: bool,
        startup_rollback_tested: bool,
        observed_at: datetime,
    ) -> AlphaJourneyContractSnapshot:
        return self._snapshot(
            "developer_alpha_lifecycle_evidence.v1",
            "engine+alpha_supervisor_regression",
            observed_at,
            {
                "graceful_shutdown": graceful_shutdown_tested is True,
                "explicit_restart": explicit_restart_tested is True,
                "failure_state_published": failure_publication_tested is True,
                "startup_rollback": startup_rollback_tested is True,
            },
        )

    def distribution(
        self,
        *,
        candidate_preflight: Mapping[str, object],
        installation_verification: Mapping[str, object],
        update_verified: bool,
        rollback_verified: bool,
        user_data_preserved: bool,
        observed_at: datetime,
    ) -> AlphaJourneyContractSnapshot:
        preflight_valid = (
            candidate_preflight.get("schema") == "developer_alpha_candidate_preflight.v1"
        )
        installation_schema = installation_verification.get("schema")
        installation_valid = installation_schema in {
            "all_is_one_linux_install_verification.v1",
            "all_is_one_macos_install_verification.v1",
            "all_is_one_windows_install_verification.v1",
        }
        return self._snapshot(
            "developer_alpha_distribution_evidence.v1",
            "developer_alpha_candidate+platform_distribution_verifier",
            observed_at,
            {
                "integrity_verified": (
                    preflight_valid
                    and candidate_preflight.get("release_integrity_difference_count") == 0
                ),
                "package_verified": (
                    installation_valid
                    and installation_verification.get("status") == "verified"
                ),
                "update_verified": update_verified is True,
                "rollback_verified": rollback_verified is True,
                "user_data_preserved": user_data_preserved is True,
            },
        )

    def _snapshot(
        self,
        schema: str,
        source: str,
        observed_at: datetime,
        facts: Mapping[str, object],
    ) -> AlphaJourneyContractSnapshot:
        if observed_at.tzinfo is None:
            raise ValueError("Alpha evidence observation time must be timezone-aware.")
        return AlphaJourneyContractSnapshot(
            schema, source, observed_at, observed_at + self._validity, facts
        )
