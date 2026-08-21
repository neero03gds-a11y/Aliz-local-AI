from datetime import datetime, timezone

import pytest

from Platform.macOS.screen_observation_discovery import MacOSScreenObservationDiscovery
from Platform.screen_observation import ScreenObservationCapabilitySnapshot
from Core.capability_registry import CapabilityRegistry


def _message(*, authorized: bool = False) -> dict[str, object]:
    return {
        "status": "success",
        "observed_at": "2026-08-14T09:00:00.000Z",
        "framework_available": True,
        "screen_recording_authorized": authorized,
        "reads_content": False,
        "prompt_started": False,
        "source": "macOS.CoreGraphics.CGPreflightScreenCaptureAccess",
    }


def test_screen_observation_discovery_reports_permission_required_without_content_or_prompt() -> None:
    snapshot = MacOSScreenObservationDiscovery.from_message(_message())
    assert snapshot.status == "permission_required"
    assert snapshot.reads_content is False
    assert snapshot.prompt_started is False


def test_screen_observation_discovery_reports_existing_authorization_without_capture() -> None:
    snapshot = MacOSScreenObservationDiscovery.from_message(_message(authorized=True))
    assert snapshot.status == "authorized"
    assert snapshot.as_dict()["reads_content"] is False


@pytest.mark.parametrize(
    "message",
    [{}, {**_message(), "reads_content": True}, {**_message(), "prompt_started": True}, {**_message(), "status": "failed"}],
)
def test_screen_observation_parser_rejects_content_prompt_or_failed_native_result(
    message: dict[str, object],
) -> None:
    with pytest.raises((KeyError, ValueError)):
        MacOSScreenObservationDiscovery.from_message(message)


def test_screen_observation_contract_rejects_naive_time_content_and_prompt() -> None:
    with pytest.raises(ValueError):
        ScreenObservationCapabilitySnapshot("macos", datetime.now(), True, False, False, False, "test")
    with pytest.raises(ValueError):
        ScreenObservationCapabilitySnapshot(
            "macos", datetime.now(timezone.utc), True, False, True, False, "test"
        )
    with pytest.raises(ValueError):
        ScreenObservationCapabilitySnapshot(
            "macos", datetime.now(timezone.utc), True, False, False, True, "test"
        )


def test_capability_registry_exposes_authorized_screen_observation_only() -> None:
    base = {
        "screen_observation": {
            "framework_available": True,
            "screen_recording_authorized": False,
            "reads_content": False,
            "prompt_started": False,
        }
    }
    blocked = CapabilityRegistry.from_discovery(base).get("screen_observation")
    assert blocked is not None and blocked.available is False

    base["screen_observation"]["screen_recording_authorized"] = True
    available = CapabilityRegistry.from_discovery(base).get("screen_observation")
    assert available is not None and available.available is True
