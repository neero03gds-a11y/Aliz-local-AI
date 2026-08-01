from Core.file_disposition_policy import (
    FileDispositionPolicy,
    FileRemovalMode,
    FileRemovalRisk,
    FileRemovalSettings,
)
from Core.potential_capability import CapabilityRequirementKind, macos_full_use_definition


def test_unspecified_removal_uses_recoverable_trash_default() -> None:
    result = FileDispositionPolicy().requirements()

    assert result.mode is FileRemovalMode.TRASH
    assert result.risk is FileRemovalRisk.MEDIUM
    assert result.recoverable is True
    assert result.requires_fresh_authentication is False
    assert result.warning_code is None


def test_permanent_removal_is_explicit_high_risk_and_warned() -> None:
    result = FileDispositionPolicy().requirements(requested_mode=FileRemovalMode.PERMANENT)

    assert result.mode is FileRemovalMode.PERMANENT
    assert result.risk is FileRemovalRisk.HIGH
    assert result.recoverable is False
    assert result.requires_explicit_confirmation is True
    assert result.requires_fresh_authentication is True
    assert result.warning_code == "permanent_deletion_not_recommended"


def test_user_setting_can_change_default_without_hiding_risk() -> None:
    settings = FileRemovalSettings(default_mode=FileRemovalMode.PERMANENT)

    result = FileDispositionPolicy().requirements(settings=settings)

    assert result.mode is FileRemovalMode.PERMANENT
    assert result.risk is FileRemovalRisk.HIGH
    assert result.requires_explicit_confirmation is True


def test_macos_full_use_requires_trash_and_restore_not_permanent_delete() -> None:
    requirements = {
        (item.kind, item.identifier) for item in macos_full_use_definition().requirements
    }

    assert (CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.trash") in requirements
    assert (
        CapabilityRequirementKind.OPERATION_CONTRACT,
        "macos.files.restore_from_trash",
    ) in requirements
    assert (CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.delete") not in requirements
