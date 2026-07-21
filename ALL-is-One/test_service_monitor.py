from Platform.event import EventCategory
from Platform.macOS.service_monitor import MacOSServiceMonitor


def test_service_monitor_normalizes_ollama_application_launch() -> None:
    received = []
    monitor = MacOSServiceMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {
            "kind": "service_application_launched",
            "service": {"name": "Ollama", "pid": 42, "bundle_identifier": "com.ollama.Ollama"},
        }
    )

    unsubscribe()
    assert len(received) == 1
    assert received[0].category is EventCategory.SERVICE
    assert received[0].type == "service.application_launched"
    assert received[0].payload["bundle_identifier"] == "com.ollama.Ollama"
