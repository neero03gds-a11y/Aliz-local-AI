from Core.developer_alpha_product_journey import (
    AlphaJourneyEvidence,
    AlphaJourneyContractSnapshot,
    AlphaJourneyStageEvidence,
    DeveloperAlphaProductJourneyService,
    DeveloperAlphaJourneyEvidenceBuilder,
)
from Core.core import Core
from test_core import FakePlatform, _constitution, _engine_runtime
from tempfile import TemporaryDirectory
from pathlib import Path
from datetime import datetime, timedelta, timezone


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


def test_core_reads_fresh_journey_evidence_from_provider_each_time() -> None:
    current = {"evidence": _evidence(operation=False)}
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            developer_alpha_journey_evidence_provider=lambda: current["evidence"],
        )
        core.start(_engine_runtime(FakePlatform()))
        assert core.describe_developer_alpha_product_journey()["technical_ready"] is False

        current["evidence"] = _evidence()
        assert core.describe_developer_alpha_product_journey()["technical_ready"] is True
        core.stop()


def test_core_fails_closed_for_broken_or_invalid_journey_provider() -> None:
    with TemporaryDirectory() as directory:
        path = _constitution(Path(directory) / "constitution.md")
        broken = Core(
            constitution_path=path,
            developer_alpha_journey_evidence_provider=lambda: (_ for _ in ()).throw(RuntimeError("offline")),
        )
        broken.start(_engine_runtime(FakePlatform()))
        assert broken.describe_developer_alpha_product_journey()["blockers"] == (
            "evidence_provider_failed",
        )
        broken.stop()

        invalid = Core(
            constitution_path=path,
            developer_alpha_journey_evidence_provider=lambda: "ready",  # type: ignore[return-value]
        )
        invalid.start(_engine_runtime(FakePlatform()))
        assert invalid.describe_developer_alpha_product_journey()["blockers"] == (
            "evidence_provider_invalid",
        )
        invalid.stop()


def test_core_rejects_ambiguous_static_and_dynamic_journey_sources() -> None:
    with TemporaryDirectory() as directory:
        try:
            Core(
                constitution_path=_constitution(Path(directory) / "constitution.md"),
                developer_alpha_journey_evidence=_evidence(),
                developer_alpha_journey_evidence_provider=lambda: _evidence(),
            )
        except ValueError as error:
            assert "not both" in str(error)
        else:
            raise AssertionError("Ambiguous readiness evidence sources must fail closed.")


def _contract_snapshots():
    now = datetime(2026, 8, 20, 10, 0, tzinfo=timezone.utc)
    def snapshot(schema: str, facts: dict[str, object]):
        return AlphaJourneyContractSnapshot(
            schema, "automated_test", now, now + timedelta(minutes=5), facts
        )
    return {
        "runtime": snapshot("developer_alpha_runtime_evidence.v1", {
            "supervisor_state": "ready", "core_state": "ready",
            "dashboard_state": "ready", "build_identity": "0.1.0+sha.abc",
        }),
        "communication": snapshot("developer_alpha_communication_evidence.v1", {
            "write_ready": True, "dictation_ready": True,
            "conversation_ready": True, "shared_context_ready": True,
        }),
        "operation": snapshot("developer_alpha_operation_evidence.v1", {
            "proposal_visible": True, "approval_bound": True,
            "execution_outcome_bound": True, "audit_payload_free": True,
        }),
        "lifecycle": snapshot("developer_alpha_lifecycle_evidence.v1", {
            "graceful_shutdown": True, "explicit_restart": True,
            "failure_state_published": True, "startup_rollback": True,
        }),
        "distribution": snapshot("developer_alpha_distribution_evidence.v1", {
            "integrity_verified": True, "package_verified": True,
            "update_verified": True, "rollback_verified": True,
            "user_data_preserved": True,
        }),
        "evaluated_at": now,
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
    communication = snapshots["communication"]
    distribution = snapshots["distribution"]
    assert isinstance(communication, AlphaJourneyContractSnapshot)
    assert isinstance(distribution, AlphaJourneyContractSnapshot)
    snapshots["communication"] = AlphaJourneyContractSnapshot(
        communication.schema, communication.source, communication.observed_at,
        communication.valid_until, {**communication.facts, "dictation_ready": "yes"},
    )
    snapshots["distribution"] = AlphaJourneyContractSnapshot(
        distribution.schema, distribution.source, distribution.observed_at,
        distribution.valid_until, {
        key: value for key, value in distribution.facts.items()
        if key != "rollback_verified"
    })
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


def test_expired_or_wrong_schema_contract_snapshot_blocks_technical_readiness() -> None:
    snapshots = _contract_snapshots()
    runtime = snapshots["runtime"]
    assert isinstance(runtime, AlphaJourneyContractSnapshot)
    snapshots["runtime"] = AlphaJourneyContractSnapshot(
        "wrong.runtime.schema", runtime.source, runtime.observed_at,
        runtime.valid_until, runtime.facts,
    )
    snapshots["evaluated_at"] = runtime.valid_until + timedelta(seconds=1)

    report = DeveloperAlphaProductJourneyService().evaluate(
        DeveloperAlphaJourneyEvidenceBuilder().build(**snapshots)
    ).describe()
    assert report["technical_ready"] is False
    assert "startup" in report["blockers"]
    assert all(stage["status"] == "blocked" for stage in report["stages"])


def test_contract_snapshot_requires_timezone_aware_ordered_times() -> None:
    now = datetime(2026, 8, 20, 10, 0)
    try:
        AlphaJourneyContractSnapshot("schema", "source", now, now, {})
    except ValueError as error:
        assert "timezone-aware" in str(error)
    else:
        raise AssertionError("Naive evidence timestamps must fail closed.")
