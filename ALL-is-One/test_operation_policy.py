"""Tests for the Core-owned operation policy ladder."""

from Core.Identity.identity import AssuranceLevel
from Core.decision import (
    ApprovalStatus,
    EvaluationRequest,
    OperationPolicyEvaluator,
    PolicyLevel,
)


def _request(kind: str) -> EvaluationRequest:
    return EvaluationRequest.from_user_request(
        source="test",
        requested_action="test.operation",
        capability="filesystem",
        operation_kind=kind,
    )


def test_reveal_and_open_are_low_policy_operations() -> None:
    evaluator = OperationPolicyEvaluator()

    for kind in ("reveal", "open"):
        result = evaluator.evaluate(_request(kind))
        assert result.allowed is True
        assert result.requirements is not None
        assert result.requirements.level is PolicyLevel.LOW
        assert result.requirements.approval_status is ApprovalStatus.NOT_REQUIRED
        assert result.requirements.requires_active_local_session is False


def test_medium_operations_require_an_active_session_and_approval() -> None:
    evaluator = OperationPolicyEvaluator()

    for kind in ("create", "modify", "trash", "restore"):
        result = evaluator.evaluate(_request(kind))
        assert result.requirements is not None
        assert result.requirements.level is PolicyLevel.MEDIUM
        assert result.requirements.approval_status is ApprovalStatus.REQUIRED
        assert result.requirements.requires_active_local_session is True
        assert result.requirements.allows_active_owner_session_authorization is True


def test_future_delete_is_high_policy_and_owner_high_assurance_only() -> None:
    result = OperationPolicyEvaluator().evaluate(_request("delete"))

    assert result.requirements is not None
    assert result.requirements.level is PolicyLevel.HIGH
    assert result.requirements.approval_status is ApprovalStatus.REQUIRED
    assert result.requirements.requires_active_local_session is True
    assert result.requirements.authorization_requirement.owner_only is True
    assert result.requirements.authorization_requirement.minimum_assurance is AssuranceLevel.HIGH
    assert result.requirements.requires_fresh_authentication is True
    assert result.requirements.requires_high_risk_confirmation is True


def test_automation_is_high_policy_and_owner_high_assurance_only() -> None:
    result = OperationPolicyEvaluator().evaluate(_request("automate"))

    assert result.requirements is not None
    assert result.requirements.level is PolicyLevel.HIGH
    assert result.requirements.approval_status is ApprovalStatus.REQUIRED
    assert result.requirements.requires_active_local_session is True
    assert result.requirements.authorization_requirement.owner_only is True
    assert result.requirements.authorization_requirement.minimum_assurance is AssuranceLevel.HIGH


def test_unregistered_operation_kind_has_no_implicit_policy() -> None:
    result = OperationPolicyEvaluator().evaluate(_request("shell"))

    assert result.allowed is True
    assert result.requirements is None
