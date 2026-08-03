from datetime import datetime, timedelta, timezone

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import EvaluationRequest, OperationPolicyEvaluator, PolicyLevel
from Core.integration_catalog import IntegrationCatalog
from Core.operation_contract import OperationContractCatalog, OperationRequest
from Integrations.macOS.application_lifecycle_integration import MacOSApplicationLifecycleIntegration


def _approved(
    *, action: str = "macos.application.quit", capability: str = "applications", pid: str = "42"
) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "quit-action", "decision", "request", action, capability, "approval",
        now, now + timedelta(minutes=5),
        {"owner_pid": pid, "bundle_identifier": "example.app"},
    )


def test_quit_contract_is_medium_risk_and_catalogued() -> None:
    request = OperationRequest(
        "macos.application.quit", "test",
        {"owner_pid": "42", "bundle_identifier": "example.app"},
    )
    contract, capability = OperationContractCatalog().resolve(request)
    result = OperationPolicyEvaluator().evaluate(
        EvaluationRequest.from_user_request(
            source="test", requested_action=contract.action, capability=capability,
            impact=contract.impact, action_parameters=request.parameters,
            operation_kind=contract.kind.value,
        )
    )
    assert result.requirements is not None
    assert result.requirements.level is PolicyLevel.MEDIUM
    assert IntegrationCatalog().supports("macos.application_lifecycle", "macos.application.quit")


def test_lifecycle_integration_uses_only_normal_quit_for_exact_identity() -> None:
    commands: list[tuple[str, ...]] = []
    result = MacOSApplicationLifecycleIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
    ).execute(_approved())
    assert result.status is ActionExecutionStatus.SUCCESS
    assert commands[0][2:] == ("42", "example.app")
    assert "force" not in " ".join(commands[0]).lower()


def test_lifecycle_integration_rejects_wrong_action_capability_platform_and_pid() -> None:
    commands: list[tuple[str, ...]] = []
    integration = MacOSApplicationLifecycleIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
    )
    assert integration.execute(_approved(action="macos.application.open")).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert integration.execute(_approved(capability="window_management")).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert integration.execute(_approved(pid="0")).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert MacOSApplicationLifecycleIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Windows"
    ).execute(_approved()).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert commands == []
