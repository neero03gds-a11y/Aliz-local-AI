from datetime import datetime, timedelta, timezone

from Core.developer_alpha_evidence_sources import DeveloperAlphaEvidenceSources
from Core.developer_alpha_product_journey import (
    DeveloperAlphaJourneyEvidenceBuilder,
    DeveloperAlphaProductJourneyService,
)


NOW = datetime(2026, 8, 20, 12, 0, tzinfo=timezone.utc)


def test_sources_build_one_complete_bounded_alpha_journey() -> None:
    sources = DeveloperAlphaEvidenceSources()
    snapshots = {
        "runtime": sources.runtime(
            {"schema": "developer_alpha_runtime_status.v1", "lifecycle": "ready", "build_identity": "0.1.0+sha.abc"},
            core_state="ready", dashboard_started=True, observed_at=NOW,
        ),
        "communication": sources.communication(
            write_route_available=True,
            dictation_catalog={"status": "ready_for_explicit_integration", "private": "ignored"},
            voice_status={"capture_available": True, "stores_transcript": False, "segments": ("secret",)},
            shared_context_available=True, observed_at=NOW,
        ),
        "operation": sources.operation(
            action_review_available=True, approval_contract_schema="approval_outcome.v1",
            execution_contract_schema="action_execution.v1", audit_payload_free=True,
            observed_at=NOW,
        ),
        "lifecycle": sources.lifecycle(
            graceful_shutdown_tested=True, explicit_restart_tested=True,
            failure_publication_tested=True, startup_rollback_tested=True,
            observed_at=NOW,
        ),
        "distribution": sources.distribution(
            candidate_preflight={
                "schema": "developer_alpha_candidate_preflight.v1",
                "release_integrity_difference_count": 0,
            },
            installation_verification={
                "schema": "all_is_one_linux_install_verification.v1", "status": "verified",
            },
            update_verified=True, rollback_verified=True, user_data_preserved=True,
            observed_at=NOW,
        ),
        "evaluated_at": NOW,
    }
    report = DeveloperAlphaProductJourneyService().evaluate(
        DeveloperAlphaJourneyEvidenceBuilder().build(**snapshots)
    ).describe()
    assert report["technical_ready"] is True
    assert report["release_ready"] is False
    assert "secret" not in str(report)


def test_runtime_source_rejects_wrong_schema_and_missing_dashboard() -> None:
    snapshot = DeveloperAlphaEvidenceSources().runtime(
        {"schema": "wrong", "lifecycle": "ready", "build_identity": "fake"},
        core_state="ready", dashboard_started=False, observed_at=NOW,
    )
    assert snapshot.facts["supervisor_state"] == "unknown"
    assert snapshot.facts["dashboard_state"] == "not_ready"
    assert snapshot.facts["build_identity"] is None


def test_communication_source_requires_real_capture_without_retaining_payload() -> None:
    snapshot = DeveloperAlphaEvidenceSources().communication(
        write_route_available=True, dictation_catalog={"status": "ready"},
        voice_status={"capture_available": False, "stores_transcript": False, "text": "private"},
        shared_context_available=True, observed_at=NOW,
    )
    assert snapshot.facts["conversation_ready"] is False
    assert "private" not in str(snapshot.facts)


def test_distribution_source_requires_exact_verifier_schemas() -> None:
    snapshot = DeveloperAlphaEvidenceSources().distribution(
        candidate_preflight={"schema": "wrong", "release_integrity_difference_count": 0},
        installation_verification={"schema": "wrong", "status": "verified"},
        update_verified=True, rollback_verified=True, user_data_preserved=True,
        observed_at=NOW,
    )
    assert snapshot.facts["integrity_verified"] is False
    assert snapshot.facts["package_verified"] is False


def test_distribution_source_accepts_verified_windows_package_schema() -> None:
    snapshot = DeveloperAlphaEvidenceSources().distribution(
        candidate_preflight={
            "schema": "developer_alpha_candidate_preflight.v1",
            "release_integrity_difference_count": 0,
        },
        installation_verification={
            "schema": "all_is_one_windows_install_verification.v1",
            "status": "verified",
        },
        update_verified=True,
        rollback_verified=True,
        user_data_preserved=True,
        observed_at=NOW,
    )
    assert snapshot.facts["package_verified"] is True


def test_sources_reject_excessive_validity_and_naive_time() -> None:
    try:
        DeveloperAlphaEvidenceSources(validity=timedelta(minutes=6))
    except ValueError as error:
        assert "five minutes" in str(error)
    else:
        raise AssertionError("Overlong readiness evidence must fail closed.")

    try:
        DeveloperAlphaEvidenceSources().lifecycle(
            graceful_shutdown_tested=True, explicit_restart_tested=True,
            failure_publication_tested=True, startup_rollback_tested=True,
            observed_at=datetime(2026, 8, 20, 12, 0),
        )
    except ValueError as error:
        assert "timezone-aware" in str(error)
    else:
        raise AssertionError("Naive evidence time must fail closed.")
