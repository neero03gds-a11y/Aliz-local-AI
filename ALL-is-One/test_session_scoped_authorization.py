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
from Core.security_configuration import SecurityExperienceProfile, SecuritySettings
from Core.security_settings_review import SecuritySettingsReviewService
from Core.storage import StorageService
from Engine.runtime import EngineConfig, EngineRuntime
from test_core import FakePlatform, _constitution
from test_local_owner_identity import InMemoryBackend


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


def _core(
    directory: str,
    *,
    settings: SecuritySettings | None = None,
    storage_service: StorageService | None = None,
    identities: IdentityRegistry | None = None,
    security: SecurityFoundation | None = None,
) -> tuple[Core, AuthenticationContext]:
    identities = identities or IdentityRegistry.initialize_owner("Test owner")
    security = security or SecurityFoundation.initialize(identities.owner.id)
    device = security.devices[0] if security.devices else security.register_device("macos:test-device")
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, device.id)
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        local_platform_authentication_service=_ActiveOwnerAuthentication(authentication),
        security_settings=settings,
        storage_service=storage_service,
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
        request = core.prepare_fresh_authentication_request(decision.id, confirmation.request.id)
        now = datetime.now(timezone.utc)
        core.runtime.engine_runtime.platform.collect_fresh_authentication_evidence = lambda current: FreshPlatformAuthenticationEvidence(
            "macos",
            authentication.identity_id,
            "fresh-test-evidence",
            now,
            now + timedelta(seconds=90),
            decision.id,
            current.challenge_id,
        )
        evidence = core.collect_fresh_authentication_evidence(request)
        issued = core.approve_high_risk_action(
            decision.id,
            confirmation.request.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test"),
            evidence,
        )
        assert issued.status is ActionAuthorizationStatus.ISSUED
        core.stop()


def test_high_risk_evidence_cannot_be_reused_for_a_different_operation() -> None:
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
        confirmation = core.prepare_high_risk_confirmation(decision.id)
        assert confirmation.request is not None
        request = core.prepare_fresh_authentication_request(decision.id, confirmation.request.id)
        now = datetime.now(timezone.utc)

        result = core.approve_high_risk_action(
            decision.id,
            confirmation.request.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test"),
            FreshPlatformAuthenticationEvidence(
                "macos", authentication.identity_id, "other-operation-evidence", now,
                now + timedelta(seconds=90), "a-different-decision", request.challenge_id,
            ),
        )

        assert result.status is ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED
        core.stop()


def test_owner_can_choose_a_simple_custom_security_time_window() -> None:
    settings = SecuritySettings(
        SecurityExperienceProfile.CUSTOM,
        high_risk_confirmation_seconds=45,
        fresh_authentication_seconds=60,
        allow_active_owner_session_for_medium=False,
    )
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory, settings=settings)
        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test",
                requested_action="create_note",
                capability="filesystem",
                operation_kind="create",
                authentication=authentication,
            )
        )

        assert decision.approval_status is ApprovalStatus.REQUIRED
        assert core.describe_security_settings()["high_risk_confirmation_seconds"] == 45
        assert core.describe_security_settings()["manual_change_required"] is True
        core.stop()


def test_owner_can_choose_a_longer_custom_window_with_strong_warning() -> None:
    current = SecuritySettings()
    candidate = SecuritySettings(
        SecurityExperienceProfile.CUSTOM,
        high_risk_confirmation_seconds=3600,
        fresh_authentication_seconds=7200,
    )

    review = SecuritySettingsReviewService().prepare(current, candidate)

    assert candidate.high_risk_confirmation_seconds == 3600
    assert any("nem javasolt" in warning for warning in review.warnings)


def test_owner_must_explicitly_confirm_a_security_change_before_it_is_saved() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        candidate = SecuritySettings(
            SecurityExperienceProfile.CONVENIENT,
            high_risk_confirmation_seconds=180,
            fresh_authentication_seconds=180,
        )

        review = core.prepare_security_settings_review(candidate, authentication)

        assert review.candidate is candidate
        assert review.requires_explicit_owner_confirmation is True
        assert review.warnings
        try:
            core.apply_security_settings(candidate, authentication, explicitly_confirmed=False)
        except PermissionError as error:
            assert "explicit owner confirmation" in str(error)
        else:
            raise AssertionError("Security settings must not save without explicit owner confirmation.")
        assert core.security_settings.profile is SecurityExperienceProfile.RECOMMENDED
        core.stop()


def test_confirmed_security_settings_are_encrypted_and_restored_on_next_start() -> None:
    backend = InMemoryBackend()
    first_storage = StorageService(backend)
    assert first_storage.open(create=True).status.value == "ready"
    candidate = SecuritySettings(
        SecurityExperienceProfile.CUSTOM,
        high_risk_confirmation_seconds=3600,
        fresh_authentication_seconds=7200,
        allow_active_owner_session_for_medium=False,
    )
    with TemporaryDirectory() as directory:
        identities = IdentityRegistry.initialize_owner("Test owner")
        security = SecurityFoundation.initialize(identities.owner.id)
        first, authentication = _core(
            directory, storage_service=first_storage, identities=identities, security=security
        )
        assert first.apply_security_settings(candidate, authentication, explicitly_confirmed=True) is candidate
        assert first.describe_security_settings()["persistence_available"] is True
        first.stop()

        restored, _ = _core(
            directory,
            storage_service=StorageService(backend),
            identities=identities,
            security=security,
        )
        assert restored.security_settings == candidate
        assert restored.describe_security_settings()["persistence_available"] is True
        restored.stop()
