from Platform.event import EventCategory
from Platform.macOS.network_monitor import MacOSNetworkMonitor


def test_network_monitor_normalizes_path_change() -> None:
    received = []
    monitor = MacOSNetworkMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {
            "kind": "path_changed",
            "path": {"status": "satisfied", "interfaces": ["wifi"], "supports_dns": True},
        }
    )

    unsubscribe()
    assert len(received) == 1
    assert received[0].category is EventCategory.NETWORK
    assert received[0].type == "network.path_changed"
    assert received[0].payload["status"] == "satisfied"
