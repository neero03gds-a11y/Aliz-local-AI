import platform

import pytest

if platform.system() != "Darwin":
    pytest.skip("MacOSAdapter requires native macOS monitors.", allow_module_level=True)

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
