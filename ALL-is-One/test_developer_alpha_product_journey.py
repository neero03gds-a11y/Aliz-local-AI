from Core.developer_alpha_product_journey import (
    AlphaJourneyEvidence,
    AlphaJourneyStageEvidence,
    DeveloperAlphaProductJourneyService,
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
