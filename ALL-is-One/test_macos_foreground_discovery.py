from datetime import datetime, timezone

import pytest

from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact
from Platform.macOS.foreground_discovery import MacOSForegroundDiscovery


def _message(window: object = None) -> dict[str, object]:
    return {
        "status": "success",
        "observed_at": "2026-08-03T10:00:00.000Z",
        "application": {
            "pid": 42,
            "name": "Example",
            "bundle_identifier": "example.app",
            "activation_policy": "0",
        },
        "frontmost_window": window,
        "source": "macOS.NSWorkspace+CoreGraphics",
        "reads_window_content": False,
    }


def test_foreground_snapshot_exposes_identity_and_geometry_without_content() -> None:
    snapshot = MacOSForegroundDiscovery.from_message(
        _message({"window_id": 7, "owner_pid": 42, "x": 10, "y": 20, "width": 900, "height": 700, "onscreen": True})
    )
    assert snapshot.platform_id == "macos"
    assert snapshot.bundle_identifier == "example.app"
    assert snapshot.frontmost_window == ForegroundWindowFact(7, 42, 10.0, 20.0, 900.0, 700.0, True)
    payload = snapshot.as_dict()
    assert payload["reads_window_content"] is False
    assert "title" not in str(payload).lower()


def test_foreground_snapshot_allows_application_without_a_visible_window() -> None:
    snapshot = MacOSForegroundDiscovery.from_message(_message())
    assert snapshot.frontmost_window is None


@pytest.mark.parametrize("message", [{}, {**_message(), "reads_window_content": True}, {**_message(), "status": "failed"}])
def test_foreground_discovery_rejects_untrusted_or_content_reading_results(message: dict[str, object]) -> None:
    with pytest.raises((KeyError, ValueError)):
        MacOSForegroundDiscovery.from_message(message)


def test_platform_neutral_contract_rejects_naive_time_and_content_access() -> None:
    with pytest.raises(ValueError):
        ForegroundApplicationSnapshot("macos", datetime.now(), 42, "Example", None, "0", None, "test")
    with pytest.raises(ValueError):
        ForegroundApplicationSnapshot("macos", datetime.now(timezone.utc), 42, "Example", None, "0", None, "test", True)
