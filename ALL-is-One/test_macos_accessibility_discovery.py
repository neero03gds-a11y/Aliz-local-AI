from datetime import datetime, timezone

import pytest

from Platform.accessibility import AccessibilityCapabilitySnapshot
from Platform.macOS.accessibility_discovery import MacOSAccessibilityDiscovery


def _message(*, trusted: bool = False) -> dict[str, object]:
    return {
        "status": "success",
        "observed_at": "2026-08-03T16:00:00.000Z",
        "framework_available": True,
        "process_trusted": trusted,
        "prompt_started": False,
        "source": "macOS.ApplicationServices.AXIsProcessTrustedWithOptions",
    }


def test_accessibility_discovery_reports_permission_required_without_prompting() -> None:
    snapshot = MacOSAccessibilityDiscovery.from_message(_message())
    assert snapshot.status == "permission_required"
    assert snapshot.prompt_started is False


def test_accessibility_discovery_reports_existing_trust_without_claiming_authentication() -> None:
    snapshot = MacOSAccessibilityDiscovery.from_message(_message(trusted=True))
    assert snapshot.status == "trusted"
    assert snapshot.process_trusted is True
    assert "authenticated" not in str(snapshot.as_dict()).lower()


@pytest.mark.parametrize("message", [{}, {**_message(), "prompt_started": True}, {**_message(), "status": "failed"}])
def test_accessibility_discovery_rejects_prompting_or_failed_native_results(message: dict[str, object]) -> None:
    with pytest.raises((KeyError, ValueError)):
        MacOSAccessibilityDiscovery.from_message(message)


def test_accessibility_contract_rejects_naive_time_and_prompt_start() -> None:
    with pytest.raises(ValueError):
        AccessibilityCapabilitySnapshot("macos", datetime.now(), True, False, False, "test")
    with pytest.raises(ValueError):
        AccessibilityCapabilitySnapshot("macos", datetime.now(timezone.utc), True, False, True, "test")
