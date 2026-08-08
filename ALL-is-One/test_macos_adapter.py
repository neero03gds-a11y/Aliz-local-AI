import platform
import unittest

if platform.system() != "Darwin":
    raise unittest.SkipTest("MacOSAdapter requires native macOS monitors.")

from pathlib import Path
from tempfile import TemporaryDirectory

from Platform.event import EventCategory
from Platform.macOS.adapter import MacOSAdapter


def test_adapter_forwards_monitor_events_to_one_platform_neutral_subscription() -> None:
    with TemporaryDirectory() as directory:
        adapter = MacOSAdapter(filesystem_watch_paths=[Path(directory)])
        received = []
        unsubscribe = adapter.subscribe_events(received.append)

        adapter._process_monitor._publish_message(
            {
                "kind": "application_launched",
                "application": {"pid": 42, "name": "Example", "bundle_identifier": "example.app"},
            }
        )

        unsubscribe()
        assert len(received) == 1
        assert received[0].category is EventCategory.PROCESS
        assert received[0].type == "process.application_launched"


def test_adapter_accepts_only_explicit_filesystem_watch_paths() -> None:
    with TemporaryDirectory() as directory:
        adapter = MacOSAdapter(filesystem_watch_paths=[Path(directory)])

        assert adapter._filesystem_monitor._watch_paths == (Path(directory).resolve(),)


def test_adapter_forwards_session_lock_event_on_the_shared_bus() -> None:
    adapter = MacOSAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)
    adapter._session_monitor._publish_message({"kind": "locked"})
    unsubscribe()
    assert received[0].category is EventCategory.SESSION
    assert received[0].type == "session.locked"


def test_adapter_replays_latest_session_boundary_to_late_subscriber() -> None:
    adapter = MacOSAdapter()
    adapter._session_monitor._publish_message({"kind": "unlocked"})

    received = []
    unsubscribe = adapter.subscribe_events(received.append)
    unsubscribe()

    assert [event.type for event in received] == ["session.unlocked"]
    assert received[0].metadata == {"scope": "read_only", "monitor": "session"}


def test_adapter_exposes_only_structured_local_resource_facts() -> None:
    adapter = MacOSAdapter()
    results = adapter.search_local_resources("ALL-is-One_Project", maximum_results=10)

    assert results
    assert all(item.kind.value == "directory" for item in results)
    assert all("ALL-is-One_Project" in item.display_name for item in results)


def test_adapter_reports_fresh_authentication_as_read_only_capability() -> None:
    adapter = MacOSAdapter()

    result = adapter.discover_fresh_authentication_capability()

    assert result["status"] == "discovered_only"
    assert result["native_ui_started"] is False
    assert result["biometric_data_read"] is False
    assert result["password_read"] is False
