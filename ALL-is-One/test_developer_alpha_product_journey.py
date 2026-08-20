from Core.developer_alpha_product_journey import (
    AlphaJourneyEvidence,
    AlphaJourneyStageEvidence,
    DeveloperAlphaProductJourneyService,
    DeveloperAlphaJourneyEvidenceBuilder,
)
from Core.core import Core
from test_core import FakePlatform, _constitution, _engine_runtime
from tempfile import TemporaryDirectory
from pathlib import Path


def _stage(stage_id: str, passed: bool = True, tests: tuple[str, ...] = ()):
    return AlphaJourneyStageEvidence(stage_id, {f"{stage_id}_contract": passed}, tests)


def _evidence(
    *, operation: bool = True, personal: bool = True, accepted: bool = False
):
    tests = ("UT-035",) if personal else ()
    return AlphaJourneyEvidence(
        _stage("startup", tests=tests),
        _stage("communication", tests=tests),
        _stage("approved_operation", operation, tests),
        _stage("shutdown_recovery", tests=tests),
        _stage("package_update", tests=tests),
        accepted,
    )


def test_product_journey_separates_technical_readiness_from_personal_acceptance() -> None:
    report = DeveloperAlphaProductJourneyService().evaluate(_evidence())
    described = report.describe()

    assert described["technical_ready"] is True
    assert described["personally_accepted"] is False
    assert described["release_ready"] is False
    assert described["pending_personal_tests"] == ("UT-035",)
    assert {stage["status"] for stage in described["stages"]} == {"personal_test_required"}
    assert described["authority"] == "read_only_no_execution_authority"


def test_product_journey_reports_exact_failed_stage_and_check() -> None:
    report = DeveloperAlphaProductJourneyService().evaluate(_evidence(operation=False))
    described = report.describe()

    assert described["technical_ready"] is False
    assert described["blockers"] == ("approved_operation",)
    operation = next(stage for stage in described["stages"] if stage["stage_id"] == "approved_operation")
    assert operation["status"] == "blocked"
    assert operation["failed_checks"] == ("approved_operation_contract",)


def test_product_journey_can_be_release_ready_only_without_pending_personal_tests() -> None:
    described = DeveloperAlphaProductJourneyService().evaluate(
        _evidence(personal=False, accepted=True)
    ).describe()
    assert described["technical_ready"] is True
    assert described["personally_accepted"] is True
    assert described["release_ready"] is True


def test_absent_personal_test_ids_do_not_infer_personal_acceptance() -> None:
    described = DeveloperAlphaProductJourneyService().evaluate(
        _evidence(personal=False)
    ).describe()
    assert described["technical_ready"] is True
    assert described["personally_accepted"] is False
    assert described["release_ready"] is False


def test_product_journey_rejects_misordered_evidence() -> None:
    evidence = _evidence(personal=False)
    invalid = AlphaJourneyEvidence(
        _stage("communication"), evidence.communication, evidence.approved_operation,
        evidence.shutdown_recovery, evidence.package_update, evidence.personally_accepted,
    )
    try:
        DeveloperAlphaProductJourneyService().evaluate(invalid)
    except ValueError as error:
        assert "startup" in str(error)
    else:
        raise AssertionError("Misordered product journey evidence must fail closed.")


def test_ready_core_exposes_same_product_journey_to_dashboard_without_authority() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            developer_alpha_journey_evidence=_evidence(),
        )
        core.start(_engine_runtime(FakePlatform()))

        described = core.describe_developer_alpha_product_journey()
        domains = {item["id"]: item for item in core.describe_dashboard()["domains"]}
        dashboard = domains["developer_alpha_journey"]

        assert described["technical_ready"] is True
        assert dashboard["status"] == "technical_ready"
        assert dashboard["details"]["pending_personal_tests"] == ("UT-035",)
        assert dashboard["details"]["authority"] == "read_only_no_execution_authority"
        assert "path" not in str(dashboard).casefold()
        core.stop()


def _contract_snapshots():
    return {
        "runtime": {
            "supervisor_state": "ready", "core_state": "ready",
            "dashboard_state": "ready", "build_identity": "0.1.0+sha.abc",
        },
        "communication": {
            "write_ready": True, "dictation_ready": True,
            "conversation_ready": True, "shared_context_ready": True,
        },
        "operation": {
            "proposal_visible": True, "approval_bound": True,
            "execution_outcome_bound": True, "audit_payload_free": True,
        },
        "lifecycle": {
            "graceful_shutdown": True, "explicit_restart": True,
            "failure_state_published": True, "startup_rollback": True,
        },
        "distribution": {
            "integrity_verified": True, "package_verified": True,
            "update_verified": True, "rollback_verified": True,
            "user_data_preserved": True,
        },
    }


def test_evidence_builder_maps_five_existing_contracts_to_ready_checks() -> None:
    evidence = DeveloperAlphaJourneyEvidenceBuilder().build(**_contract_snapshots())
    report = DeveloperAlphaProductJourneyService().evaluate(evidence).describe()

    assert report["technical_ready"] is True
    assert report["release_ready"] is False
    assert report["pending_personal_tests"] == ("UT-035",)
    assert all(all(stage["checks"].values()) for stage in report["stages"])


def test_evidence_builder_fails_closed_for_missing_or_truthy_non_boolean_values() -> None:
    snapshots = _contract_snapshots()
    snapshots["communication"] = {
        **snapshots["communication"], "dictation_ready": "yes",
    }
    snapshots["distribution"] = {
        key: value for key, value in snapshots["distribution"].items()
        if key != "rollback_verified"
    }
    report = DeveloperAlphaProductJourneyService().evaluate(
        DeveloperAlphaJourneyEvidenceBuilder().build(**snapshots)
    ).describe()

    assert report["technical_ready"] is False
    assert report["blockers"] == ("communication", "package_update")


def test_evidence_builder_requires_explicit_personal_acceptance() -> None:
    evidence = DeveloperAlphaJourneyEvidenceBuilder().build(
        **_contract_snapshots(), personal_test_ids=(), personally_accepted=True
    )
    report = DeveloperAlphaProductJourneyService().evaluate(evidence).describe()
    assert report["release_ready"] is True
