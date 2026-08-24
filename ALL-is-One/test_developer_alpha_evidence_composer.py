from datetime import datetime, timezone

from Core.developer_alpha_evidence_composer import DeveloperAlphaEvidenceComposer
from Core.core import Core
from pathlib import Path
from tempfile import TemporaryDirectory
from test_core import FakePlatform, _constitution, _engine_runtime


NOW = datetime(2026, 8, 20, 14, 0, tzinfo=timezone.utc)


def _composer(state: dict[str, object]) -> DeveloperAlphaEvidenceComposer:
    return DeveloperAlphaEvidenceComposer(
        runtime_report=lambda: state["runtime"],  # type: ignore[return-value]
        core_state=lambda: str(state["core_state"]),
        dashboard_started=lambda: bool(state["dashboard_started"]),
        dictation_catalog=lambda: state["dictation"],  # type: ignore[return-value]
        voice_status=lambda: state["voice"],  # type: ignore[return-value]
        write_route_available=lambda: bool(state["write"]),
        shared_context_available=lambda: bool(state["context"]),
        action_review_available=lambda: bool(state["review"]),
        lifecycle_verification=lambda: state["lifecycle"],  # type: ignore[return-value]
        distribution_verification=lambda: state["distribution"],  # type: ignore[return-value]
        clock=lambda: NOW,
    )


def _state() -> dict[str, object]:
    return {
        "runtime": {
            "schema": "developer_alpha_runtime_status.v1",
            "lifecycle": "ready",
            "build_identity": "alpha+sha.123",
        },
        "core_state": "ready",
        "dashboard_started": True,
        "dictation": {"status": "ready"},
        "voice": {"capture_available": True, "stores_transcript": False},
        "write": True,
        "context": True,
        "review": True,
        "lifecycle": {
            "graceful_shutdown": True,
            "explicit_restart": True,
            "failure_state_published": True,
            "startup_rollback": True,
        },
        "distribution": {
            "candidate_preflight": {
                "schema": "developer_alpha_candidate_preflight.v1",
                "release_integrity_difference_count": 0,
            },
            "installation_verification": {
                "schema": "all_is_one_macos_install_verification.v1",
                "status": "verified",
            },
            "update_verified": True,
            "rollback_verified": True,
            "user_data_preserved": True,
        },
    }


def test_composer_reads_all_sources_fresh_on_every_call() -> None:
    state = _state()
    composer = _composer(state)
    assert all(all(stage.required_checks.values()) for stage in composer().stages())

    state["dashboard_started"] = False
    second = composer()
    assert second.startup.required_checks["dashboard_ready"] is False


def test_composer_fails_closed_for_missing_release_evidence() -> None:
    state = _state()
    state["lifecycle"] = {}
    state["distribution"] = {}
    evidence = _composer(state)()
    assert evidence.shutdown_recovery.required_checks["graceful_shutdown"] is False
    assert evidence.package_update.required_checks["package_verified"] is False
    assert evidence.package_update.required_checks["update_verified"] is False


def test_composer_never_copies_voice_or_dictation_payloads() -> None:
    state = _state()
    state["dictation"] = {"status": "ready", "transcript": "private"}
    state["voice"] = {
        "capture_available": True,
        "stores_transcript": False,
        "segments": ("private",),
    }
    evidence = _composer(state)()
    assert "private" not in str(evidence)


def test_live_composer_flows_through_core_to_dashboard_without_authority() -> None:
    state = _state()
    state["lifecycle"] = {}
    state["distribution"] = {}
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            developer_alpha_journey_evidence_provider=_composer(state),
        )
        core.start(_engine_runtime(FakePlatform()))
        domains = {item["id"]: item for item in core.describe_dashboard()["domains"]}
        journey = domains["developer_alpha_journey"]

        assert journey["status"] == "blocked"
        assert journey["details"]["blockers"] == (
            "shutdown_recovery",
            "package_update",
        )
        assert journey["details"]["authority"] == "read_only_no_execution_authority"

        state["dashboard_started"] = False
        refreshed = {
            item["id"]: item for item in core.describe_dashboard()["domains"]
        }["developer_alpha_journey"]
        assert "startup" in refreshed["details"]["blockers"]
        core.stop()
