from __future__ import annotations

from datetime import datetime, timezone

from Core.Identity.security import (
    DeviceTrustState,
    KeyLifecycleState,
    KeyRole,
    RecoveryPlanStatus,
    SecurityFoundation,
    SecurityStatus,
)


def test_security_foundation_uses_references_not_secret_key_material() -> None:
    foundation = SecurityFoundation.initialize("owner-test")

    assert foundation.is_configured
    assert foundation.owner_ids == ("owner-test",)
    assert foundation.key_references[0].role is KeyRole.OWNER_ROOT
    assert foundation.key_references[0].state is KeyLifecycleState.ACTIVE
    assert not hasattr(foundation.key_references[0], "private_key")
    assert foundation.evidence[0].previous_evidence_id is None


def test_device_trust_transitions_are_explicit_and_revocation_is_final() -> None:
    foundation = SecurityFoundation.initialize("owner-test")
    device = foundation.register_device("device-test")

    assert device.state is DeviceTrustState.TRUSTED
    assert foundation.evaluate_sensitive_device(device.id).status is SecurityStatus.PERMITTED

    protected = foundation.protect_device(device.id, "Trust evidence requires review.")
    assert protected.state is DeviceTrustState.PROTECTED
    assert foundation.evaluate_sensitive_device(device.id).status is SecurityStatus.DEVICE_NOT_TRUSTED

    restored = foundation.restore_protected_device(device.id, "Review completed.")
    assert restored.state is DeviceTrustState.TRUSTED

    lost = foundation.report_lost(device.id, "Owner reported the device lost.")
    assert lost.state is DeviceTrustState.LOST
    revoked = foundation.revoke_device(device.id, "Owner revoked the lost device.")
    assert revoked.state is DeviceTrustState.REVOKED

    try:
        foundation.restore_protected_device(device.id, "Attempt to restore revoked device.")
    except ValueError:
        pass
    else:
        raise AssertionError("A revoked device must not return directly to trusted state.")


def test_lost_is_only_an_explicit_owner_driven_transition() -> None:
    foundation = SecurityFoundation.initialize("owner-test")
    device = foundation.register_device("device-test")

    assert foundation.evaluate_sensitive_device(device.id).status is SecurityStatus.PERMITTED
    assert foundation.devices[0].state is DeviceTrustState.TRUSTED


def test_sensitive_evaluation_requires_setup_and_registered_device() -> None:
    assert (
        SecurityFoundation.unconfigured().evaluate_sensitive_device(None).status
        is SecurityStatus.SECURITY_SETUP_REQUIRED
    )

    foundation = SecurityFoundation.initialize("owner-test")
    assert foundation.evaluate_sensitive_device(None).status is SecurityStatus.DEVICE_TRUST_REQUIRED
    assert (
        foundation.evaluate_sensitive_device("unknown-device").status
        is SecurityStatus.DEVICE_TRUST_REQUIRED
    )


def test_key_rotation_preserves_non_secret_lifecycle_chain() -> None:
    foundation = SecurityFoundation.initialize("owner-test")
    original = foundation.key_references[0]

    replacement = foundation.rotate_key(original.id, "Routine lifecycle rotation.")

    retired = next(key for key in foundation.key_references if key.id == original.id)
    assert retired.state is KeyLifecycleState.ROTATED
    assert replacement.replaces_key_id == original.id
    assert replacement.role is KeyRole.OWNER_ROOT
    assert foundation.evidence[-1].subject_id == replacement.id
    assert foundation.evidence[-1].previous_evidence_id == foundation.evidence[-2].id


def test_recovery_plan_records_readiness_not_recovery_material() -> None:
    foundation = SecurityFoundation.initialize("owner-test")
    assert foundation.recovery_plan.status is RecoveryPlanStatus.NOT_CONFIGURED

    try:
        foundation.verify_recovery_plan()
    except RuntimeError:
        pass
    else:
        raise AssertionError("An unconfigured recovery plan cannot be verified.")

    foundation.configure_recovery_plan()
    verification_time = datetime(2030, 1, 1, tzinfo=timezone.utc)
    verified = foundation.verify_recovery_plan(verification_time)
    assert verified.status is RecoveryPlanStatus.VERIFIED
    assert verified.last_verified_at == verification_time

    review_required = foundation.require_recovery_review()
    assert review_required.status is RecoveryPlanStatus.REVIEW_REQUIRED
    assert review_required.last_verified_at == verification_time
