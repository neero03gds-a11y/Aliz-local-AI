from datetime import datetime, timezone

import pytest

from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.macOS.clipboard_discovery import MacOSClipboardDiscovery
from Platform.macOS.notification_discovery import MacOSNotificationDiscovery
from Platform.notification import NotificationCapabilitySnapshot


def test_clipboard_metadata_normalizes_types_without_payload() -> None:
    snapshot = MacOSClipboardDiscovery.from_message(
        {
            "status": "success", "observed_at": "2026-08-03T18:00:00.000Z",
            "change_count": 12, "categories": ["text", "other"], "has_content": True,
            "reads_content": False, "source": "macOS.NSPasteboard.general.metadata",
        }
    )
    assert snapshot.categories == ("text", "other")
    assert snapshot.reads_content is False
    assert "payload" not in snapshot.as_dict()


def test_clipboard_metadata_rejects_raw_types_content_reading_and_bad_time() -> None:
    with pytest.raises(ValueError):
        ClipboardMetadataSnapshot("macos", datetime.now(timezone.utc), 1, ("com.secret.custom",), True, "test")
    with pytest.raises(ValueError):
        ClipboardMetadataSnapshot("macos", datetime.now(timezone.utc), 1, (), False, "test", True)
    with pytest.raises(ValueError):
        ClipboardMetadataSnapshot("macos", datetime.now(), 1, (), False, "test")


def test_notification_discovery_reports_readiness_without_prompt() -> None:
    snapshot = MacOSNotificationDiscovery.from_message(
        {
            "status": "success", "observed_at": "2026-08-03T18:00:00.000Z",
            "framework_available": True, "authorization_status": "authorized",
            "host_app_bundle_available": True,
            "prompt_started": False, "source": "macOS.UserNotifications.getNotificationSettings",
        }
    )
    assert snapshot.can_deliver is True
    assert snapshot.prompt_started is False


def test_notification_contract_rejects_unknown_status_and_prompt_start() -> None:
    with pytest.raises(ValueError):
        NotificationCapabilitySnapshot("macos", datetime.now(timezone.utc), True, True, "invalid", False, "test")
    with pytest.raises(ValueError):
        NotificationCapabilitySnapshot("macos", datetime.now(timezone.utc), True, True, "denied", True, "test")


def test_notification_delivery_is_blocked_without_a_real_host_app_bundle() -> None:
    snapshot = MacOSNotificationDiscovery.from_message(
        {
            "status": "success", "observed_at": "2026-08-03T18:00:00.000Z",
            "framework_available": True, "host_app_bundle_available": False,
            "authorization_status": "unknown", "prompt_started": False,
            "source": "macOS.UserNotifications.host_bundle_required",
        }
    )
    assert snapshot.can_deliver is False


@pytest.mark.parametrize(
    "message",
    [
        {},
        {"status": "failed", "reads_content": False},
        {"status": "success", "reads_content": True},
    ],
)
def test_clipboard_parser_rejects_failed_or_content_reading_messages(message: dict[str, object]) -> None:
    with pytest.raises((KeyError, ValueError)):
        MacOSClipboardDiscovery.from_message(message)
