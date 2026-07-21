from Platform.event import EventCategory
from Platform.macOS.process_monitor import MacOSProcessMonitor


def test_process_monitor_normalizes_application_launch() -> None:
    received = []
    monitor = MacOSProcessMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {
            "kind": "application_launched",
            "application": {"pid": 42, "name": "Example", "bundle_identifier": "example.app"},
        }
    )

    unsubscribe()
    assert len(received) == 1
    assert received[0].category is EventCategory.PROCESS
    assert received[0].type == "process.application_launched"
    assert received[0].payload["pid"] == 42
