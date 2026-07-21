from Platform.event import EventCategory
from Platform.macOS.hardware_monitor import MacOSHardwareMonitor


def test_hardware_monitor_normalizes_power_change() -> None:
    received = []
    monitor = MacOSHardwareMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {
            "kind": "power_state_changed",
            "power": {"providing_power_source": "AC Power", "low_power_mode": False, "sources": []},
        }
    )

    unsubscribe()
    assert len(received) == 1
    assert received[0].category is EventCategory.HARDWARE
    assert received[0].type == "hardware.power_state_changed"
    assert received[0].payload["providing_power_source"] == "AC Power"
