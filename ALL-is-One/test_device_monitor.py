from Platform.event import EventCategory
from Platform.macOS.device_monitor import MacOSDeviceMonitor


def test_device_monitor_normalizes_available_device() -> None:
    received = []
    monitor = MacOSDeviceMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {
            "kind": "device_available",
            "device": {"id": "camera-1", "name": "Camera", "media_type": "vide"},
        }
    )

    unsubscribe()
    assert len(received) == 1
    assert received[0].category is EventCategory.DEVICE
    assert received[0].type == "device.available"
    assert received[0].payload["id"] == "camera-1"


def test_device_monitor_normalizes_access_status() -> None:
    received = []
    monitor = MacOSDeviceMonitor(swift_binary="swift")
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message(
        {"kind": "device_access_status", "access": {"camera": "not_determined", "microphone": "not_determined"}}
    )

    unsubscribe()
    assert received[0].type == "device.capture_access_status"
    assert received[0].payload["camera"] == "not_determined"
