"""Tests for the active-owner medium exemption and high-risk prompt boundary."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.core import Core
from Core.decision import ApprovalStatus, EvaluationRequest
from Core.Identity.fresh_authentication import FreshPlatformAuthenticationEvidence
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.local_platform_authentication import (
    LocalPlatformAuthenticationSnapshot,
    LocalPlatformAuthenticationStatus,
)
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from test_core import FakePlatform, _constitution


class _ActiveOwnerAuthentication:
    def __init__(self, authentication: AuthenticationContext) -> None:
        self._authentication = authentication

    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        return LocalPlatformAuthenticationSnapshot(
            LocalPlatformAuthenticationStatus.ACTIVE,
            "The bound local owner session is active and unlocked.",
            datetime.now(timezone.utc),
            self._authentication,
        )


def _core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    device = security.register_device("macos:test-device")
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, device.id)
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        local_platform_authentication_service=_ActiveOwnerAuthentication(authentication),
    )
    core.start(EngineRuntime(EngineConfig("INFO", None), FakePlatform(), {"filesystem": {"home_exists": True}}))
    core.resume_local_session("test")
    return core, authentication


def test_active_owner_session_can_issue_one_medium_action_without_a_second_prompt() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test",
                requested_action="create_note",
                capability="filesystem",
                operation_kind="create",
                authentication=authentication,
            )
        )

        assert decision.approval_status is ApprovalStatus.NOT_REQUIRED
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None
        core.stop()


def test_high_risk_action_requires_a_short_lived_confirmation_and_fresh_evidence() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test",
                requested_action="delete_note",
                capability="filesystem",
                operation_kind="delete",
                authentication=authentication,
            )
        )

        ordinary = core.approve_action(
            decision.id, ExplicitActionApproval(decision.id, authentication.identity_id, "test")
        )
        assert ordinary.status is ActionAuthorizationStatus.HIGH_RISK_CONFIRMATION_REQUIRED
        confirmation = core.prepare_high_risk_confirmation(decision.id)
        assert confirmation.request is not None
        now = datetime.now(timezone.utc)
        issued = core.approve_high_risk_action(
            decision.id,
            confirmation.request.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test"),
            FreshPlatformAuthenticationEvidence(
                "macos", authentication.identity_id, "fresh-test-evidence", now, now + timedelta(seconds=90)
            ),
        )
        assert issued.status is ActionAuthorizationStatus.ISSUED
        core.stop()
