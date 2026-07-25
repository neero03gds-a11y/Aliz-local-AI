from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import (
    ActionAuthorizationStatus,
    ApprovedActionService,
    ExplicitActionApproval,
)
from Core.core import Core
from Core.decision import ActionImpact, EvaluationRequest
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from test_core import FakePlatform, _constitution, _engine_runtime


def _ready_core(directory: str, *, action_service: ApprovedActionService | None = None):
    identities = IdentityRegistry.initialize_owner("Test owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        approved_action_service=action_service,
    )
    core.start(_engine_runtime(FakePlatform()))
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)
    return core, authentication


def _proposed_decision(core: Core, authentication: AuthenticationContext):
    return core.evaluate(
        EvaluationRequest.from_user_request(
            source="test.user",
            requested_action="reveal_path",
            capability="filesystem",
            impact=ActionImpact.LOCAL,
            action_parameters={"target_path": "/tmp/approved-target"},
            authentication=authentication,
        )
    )


def test_core_issues_and_consumes_one_explicitly_approved_action() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = _proposed_decision(core, authentication)

        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction"),
        )

        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None
        assert issued.approved_action.action == "reveal_path"
        assert issued.approved_action.capability == "filesystem"
        assert issued.approved_action.parameters == {"target_path": "/tmp/approved-target"}
        consumed = core.consume_approved_action(issued.approved_action.id)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert core.consume_approved_action(issued.approved_action.id).status is ActionAuthorizationStatus.ALREADY_CONSUMED
        core.stop()


def test_core_rejects_an_approval_for_the_wrong_decision_or_identity() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = _proposed_decision(core, authentication)

        wrong_decision = core.approve_action(
            decision.id,
            ExplicitActionApproval("other-decision", authentication.identity_id, "test.interaction"),
        )
        wrong_identity = core.approve_action(
            decision.id,
            ExplicitActionApproval(decision.id, "different-user", "test.interaction"),
        )

        assert wrong_decision.status is ActionAuthorizationStatus.APPROVAL_MISMATCH
        assert wrong_identity.status is ActionAuthorizationStatus.APPROVER_MISMATCH
        core.stop()


def test_core_never_issues_an_action_for_a_non_proposed_decision() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="unsupported_operation",
                capability="not_available",
                authentication=authentication,
            )
        )

        result = core.approve_action(
            decision.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction"),
        )

        assert result.status is ActionAuthorizationStatus.DECISION_NOT_EXECUTABLE
        core.stop()


def test_action_authorisation_expires_and_is_cleared_when_the_core_stops() -> None:
    with TemporaryDirectory() as directory:
        service = ApprovedActionService(ttl=timedelta(seconds=1))
        core, authentication = _ready_core(directory, action_service=service)
        decision = _proposed_decision(core, authentication)
        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction"),
        )
        assert issued.approved_action is not None

        expired = service.consume(issued.approved_action.id, now=issued.approved_action.expires_at)
        assert expired.status is ActionAuthorizationStatus.EXPIRED
        core.stop()
        assert service.consume(issued.approved_action.id).status is ActionAuthorizationStatus.NOT_FOUND
