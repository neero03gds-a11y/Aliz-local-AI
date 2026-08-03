import pytest

from Core.self_interface_control import (
    SelfInterfaceChannel,
    SelfInterfaceControlService,
    SelfInterfaceControlStatus,
)


def test_channels_share_one_non_authoritative_control_contract() -> None:
    service = SelfInterfaceControlService()
    for channel in ("write", "dictate", "conversation", "widget", "dashboard"):
        instruction = service.validate(
            "window.open", "system", source_channel=channel
        )
        assert instruction.source_channel is SelfInterfaceChannel(channel)
        assert instruction.status is SelfInterfaceControlStatus.READY
        assert instruction.describe()["grants_authority"] is False


def test_service_accepts_only_known_surfaces_windows_and_modes() -> None:
    service = SelfInterfaceControlService()
    assert service.validate(
        "navigation.surface.open", "orbital", source_channel="write"
    ).target == "orbital"
    assert service.validate(
        "communication.mode.dictate", "communication", source_channel="widget"
    ).intent_name == "communication.mode.dictate"

    with pytest.raises(ValueError, match="target"):
        service.validate("window.open", "../../secret", source_channel="write")


def test_layout_reset_is_reviewable_but_not_executable() -> None:
    instruction = SelfInterfaceControlService().validate(
        "layout.reset", "workspace", source_channel="dashboard"
    )
    described = instruction.describe()
    assert instruction.status is SelfInterfaceControlStatus.CONFIRMATION_REQUIRED
    assert described["presentation_only"] is True
    assert "path" not in described
    assert "command" not in described

    confirmed = SelfInterfaceControlService().confirm(instruction)
    assert confirmed.instruction_id == instruction.instruction_id
    assert confirmed.status is SelfInterfaceControlStatus.READY


def test_only_pending_confirmation_can_be_confirmed() -> None:
    service = SelfInterfaceControlService()
    instruction = service.validate("window.open", "tasks", source_channel="write")
    with pytest.raises(ValueError, match="pending"):
        service.confirm(instruction)


@pytest.mark.parametrize(
    "intent",
    ("window.move", "window.resize", "window.dock", "security.lock.toggle"),
)
def test_geometry_and_security_controls_are_outside_the_foundation(intent) -> None:
    with pytest.raises(ValueError, match="intent"):
        SelfInterfaceControlService().validate(
            intent, "system", source_channel="write"
        )
