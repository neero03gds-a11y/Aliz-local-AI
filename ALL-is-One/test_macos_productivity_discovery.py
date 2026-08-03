from datetime import datetime, timezone

import pytest

from Platform.macOS.productivity_discovery import MacOSProductivityDiscovery
from Platform.productivity import ProductivityCapabilitySnapshot, ProductivityServiceCapability


def valid_message() -> dict[str, object]:
    return {
        "status": "success", "observed_at": "2026-08-03T20:00:00.000Z",
        "reads_content": False, "prompt_started": False,
        "source": "macOS.EventKit.Contacts.NSWorkspace.authorizationStatus",
        "services": [
            {"service_id": "calendar", "framework_available": True, "application_available": True, "authorization_status": "full_access"},
            {"service_id": "reminders", "framework_available": True, "application_available": True, "authorization_status": "not_determined"},
            {"service_id": "contacts", "framework_available": True, "application_available": True, "authorization_status": "denied"},
            {"service_id": "mail", "framework_available": False, "application_available": True, "authorization_status": "not_applicable"},
        ],
    }


def test_productivity_discovery_is_complete_content_free_and_deterministic() -> None:
    snapshot = MacOSProductivityDiscovery.from_message(valid_message())
    assert tuple(service.service_id for service in snapshot.services) == ("calendar", "reminders", "contacts", "mail")
    assert snapshot.reads_content is False
    assert snapshot.prompt_started is False
    assert "content" not in snapshot.as_dict()


@pytest.mark.parametrize("field,value", [("reads_content", True), ("prompt_started", True), ("status", "failed")])
def test_productivity_parser_rejects_unsafe_native_results(field: str, value: object) -> None:
    message = valid_message()
    message[field] = value
    with pytest.raises(ValueError):
        MacOSProductivityDiscovery.from_message(message)


def test_productivity_contract_rejects_incomplete_or_unknown_services() -> None:
    service = ProductivityServiceCapability("calendar", True, True, "authorized")
    with pytest.raises(ValueError):
        ProductivityCapabilitySnapshot("macos", datetime.now(timezone.utc), (service,), False, False, "test")
    with pytest.raises(ValueError):
        ProductivityServiceCapability("notes", True, True, "authorized")
