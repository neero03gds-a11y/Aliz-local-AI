import json
import os
import platform
import struct
import time
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from Engine.config import EngineConfig
from Engine.engine import Engine
from Platform.event import EventCategory, PlatformEvent
from Platform.Linux.adapter import LinuxAdapter
from Platform.Linux.discovery import LinuxDiscovery
from Platform.Linux.network_monitor import LinuxNetworkMonitor
from Platform.Linux.process_monitor import LinuxProcessMonitor
from Platform.Linux.inotify_monitor import ollama_model_monitor, ollama_service_monitor
from Platform.Linux.sleep_monitor import LinuxSleepMonitor
from Platform.Linux.snapshot_monitor import LinuxSnapshotMonitor, thermal_event
from Platform.Linux.uevent_monitor import LinuxUEventMonitor


def test_linux_adapter_uses_the_shared_platform_neutral_event_bus() -> None:
    adapter = LinuxAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    adapter._events.publish(
        PlatformEvent(source="linux.test", category=EventCategory.CUSTOM, type="test.event")
    )
    unsubscribe()

    assert [event.type for event in received] == ["test.event"]


def test_linux_adapter_support_depends_on_the_running_platform() -> None:
    adapter = LinuxAdapter()

    with patch("Platform.Linux.adapter.platform.system", return_value="Linux"):
        assert adapter.is_supported() is True
    with patch("Platform.Linux.adapter.platform.system", return_value="Darwin"):
        assert adapter.is_supported() is False


def test_linux_adapter_lifecycle_is_idempotent_without_native_monitors() -> None:
    adapter = LinuxAdapter(monitors=())

    adapter.start_monitor()
    adapter.start_monitor()
    adapter.stop_monitor()
    adapter.stop_monitor()


def test_linux_adapter_rolls_back_monitors_started_by_a_failed_start() -> None:
    class FakeMonitor:
        def __init__(self, *, fail: bool = False) -> None:
            self.running = False
            self.fail = fail
            self.stop_calls = 0

        def subscribe(self, handler):
            return lambda: None

        def is_running(self) -> bool:
            return self.running

        def start(self) -> None:
            if self.fail:
                raise RuntimeError("planned failure")
            self.running = True

        def stop(self) -> None:
            self.stop_calls += 1
            self.running = False

    first = FakeMonitor()
    failing = FakeMonitor(fail=True)
    adapter = LinuxAdapter(monitors=(first, failing))

    try:
        adapter.start_monitor()
    except RuntimeError as error:
        assert str(error) == "planned failure"
    else:
        raise AssertionError("A failed monitor must abort adapter startup.")

    assert first.stop_calls == 1
    assert first.running is False


def test_engine_selects_linux_adapter_lazily() -> None:
    engine = Engine(EngineConfig(log_level="INFO", log_file=None))

    with patch("Engine.engine.platform.system", return_value="Linux"):
        assert isinstance(engine._create_platform(), LinuxAdapter)


def test_linux_discovery_returns_the_platform_neutral_snapshot() -> None:
    # The contract must remain testable by the canonical cross-platform CI.
    # Native Linux behavior is covered again on the Linux acceptance host.
    with patch("Platform.Linux.discovery.platform.system", return_value="Linux"):
        snapshot = LinuxDiscovery().run()

    assert set(snapshot) == {
        "identity", "platform", "hardware", "software", "runtime",
        "filesystem", "network", "ai", "devices",
    }
    assert snapshot["identity"]["adapter"] == "Linux"
    assert snapshot["platform"]["system"] == "Linux"
    assert "git" in snapshot["software"]["tool_catalog"]
    assert isinstance(snapshot["software"]["application_catalog"], list)
    assert isinstance(snapshot["network"]["interfaces"], dict)
    assert isinstance(snapshot["filesystem"]["mounts"], list)
    assert "session" in snapshot["runtime"]
    json.dumps(snapshot)


def test_linux_discovery_reads_os_release_without_executing_a_command() -> None:
    with TemporaryDirectory() as directory:
        os_release = Path(directory) / "os-release"
        os_release.write_text(
            'ID=lubuntu\nNAME="Lubuntu"\nPRETTY_NAME="Lubuntu Test"\nVERSION_ID="26.04"\n',
            encoding="utf-8",
        )

        result = LinuxDiscovery._distribution_info(os_release)

    assert result == {
        "id": "lubuntu",
        "name": "Lubuntu",
        "pretty_name": "Lubuntu Test",
        "version_id": "26.04",
    }


def test_linux_application_catalog_reads_visible_desktop_metadata_only() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "example.desktop").write_text(
            "[Desktop Entry]\nType=Application\nName=Example\nExec=example --unsafe\n",
            encoding="utf-8",
        )
        (root / "hidden.desktop").write_text(
            "[Desktop Entry]\nType=Application\nName=Hidden\nNoDisplay=true\n",
            encoding="utf-8",
        )
        (root / "malformed.desktop").write_text(
            "[Desktop Entry]\nType=Application\nName=Malformed\nHidden=maybe\n",
            encoding="utf-8",
        )

        catalog = LinuxDiscovery._application_catalog((root,))

    assert catalog == [{
        "name": "Example",
        "bundle_id": "example.desktop",
        "version": None,
        "path": str((root / "example.desktop").resolve()),
        "launch_path": None,
    }]


def test_linux_tool_catalog_checks_presence_without_running_tools() -> None:
    catalog = LinuxDiscovery._tool_catalog(
        lambda command: "/usr/bin/git" if command == "git" else None
    )

    assert catalog["git"]["available"] is True
    assert catalog["vscode"]["available"] is False


def test_linux_process_monitor_normalizes_application_lifecycle() -> None:
    monitor = LinuxProcessMonitor()
    monitor._applications = {7: {"pid": 7, "name": "Old"}}
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._reconcile_applications({9: {"pid": 9, "name": "New"}})
    unsubscribe()

    assert [event.type for event in received] == [
        "process.application_launched", "process.application_terminated",
    ]
    assert [event.payload["pid"] for event in received] == [9, 7]
    assert all(event.category is EventCategory.PROCESS for event in received)
    assert all(event.metadata["origin"] == "X11_EWMH" for event in received)


def test_linux_process_monitor_does_not_publish_unchanged_applications() -> None:
    monitor = LinuxProcessMonitor()
    monitor._applications = {7: {"pid": 7, "name": "Example"}}
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._reconcile_applications({7: {"pid": 7, "name": "Example"}})
    unsubscribe()

    assert received == []


@unittest.skipUnless(platform.system() == "Linux", "Requires a native Linux X11 runtime.")
def test_linux_process_monitor_cleans_up_when_x11_session_is_unavailable() -> None:
    monitor = LinuxProcessMonitor()

    with patch.dict(os.environ, {}, clear=True):
        try:
            monitor.start()
        except RuntimeError as error:
            assert "could not start" in str(error)
        else:
            raise AssertionError("A missing X11 session must fail monitor startup.")

    assert monitor.is_running() is False
    assert monitor._thread is None
    assert monitor._stop_reader is None
    assert monitor._stop_writer is None


def _netlink_message(message_type: int, payload: bytes) -> bytes:
    length = LinuxNetworkMonitor._HEADER.size + len(payload)
    message = LinuxNetworkMonitor._HEADER.pack(length, message_type, 0, 1, 0) + payload
    return message + b"\0" * (((length + 3) & ~3) - length)


def test_linux_network_monitor_normalizes_link_and_route_messages() -> None:
    monitor = LinuxNetworkMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)
    link_payload = struct.pack("=BBHiII", 0, 0, 0, 4, 0, 0)

    monitor._publish_datagram(
        _netlink_message(16, link_payload) + _netlink_message(25, b"\0" * 12)
    )
    unsubscribe()

    assert [event.type for event in received] == [
        "network.path_changed", "network.path_changed",
    ]
    assert received[0].payload == {
        "change": "interface_added_or_changed", "interface_index": 4,
    }
    assert received[1].payload == {"change": "route_removed"}
    assert all(event.category is EventCategory.NETWORK for event in received)
    assert all(event.metadata["origin"] == "route_netlink" for event in received)


def test_linux_network_monitor_rejects_truncated_netlink_messages() -> None:
    monitor = LinuxNetworkMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_datagram(LinuxNetworkMonitor._HEADER.pack(999, 16, 0, 0, 0))
    unsubscribe()

    assert received == []


def test_linux_adapter_forwards_process_and_network_events_on_one_bus() -> None:
    process_monitor = LinuxProcessMonitor()
    network_monitor = LinuxNetworkMonitor()
    adapter = LinuxAdapter(monitors=(process_monitor, network_monitor))
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    process_monitor._publish_application("application_launched", {"pid": 42})
    network_monitor._publish_datagram(_netlink_message(24, b"\0" * 12))
    unsubscribe()

    assert [event.type for event in received] == [
        "process.application_launched", "network.path_changed",
    ]


@unittest.skipUnless(platform.system() == "Linux", "Requires native Linux route netlink.")
def test_linux_network_monitor_native_lifecycle_is_restartable() -> None:
    monitor = LinuxNetworkMonitor()

    monitor.start()
    assert monitor.is_running() is True
    monitor.stop()
    monitor.start()
    assert monitor.is_running() is True
    monitor.stop()

    assert monitor.is_running() is False


def _uevent(**fields: str) -> bytes:
    return "\0".join(f"{key}={value}" for key, value in fields.items()).encode() + b"\0"


def test_linux_uevent_monitor_normalizes_device_and_power_changes() -> None:
    monitor = LinuxUEventMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_datagram(_uevent(ACTION="add", SUBSYSTEM="usb", DEVTYPE="usb_device"))
    monitor._publish_datagram(_uevent(ACTION="change", SUBSYSTEM="power_supply", POWER_SUPPLY_NAME="AC"))
    unsubscribe()

    assert [event.type for event in received] == ["device.connected", "hardware.power_state_changed"]
    assert received[0].payload == {"subsystem": "usb", "device_type": "usb_device"}
    assert received[1].payload == {"change": "change", "power_supply": "AC"}


def test_linux_uevent_monitor_excludes_device_paths_and_content() -> None:
    monitor = LinuxUEventMonitor()
    received = []
    monitor.subscribe(received.append)
    monitor._publish_datagram(_uevent(ACTION="add", SUBSYSTEM="block", DEVNAME="sda", DEVPATH="/secret/path"))

    assert received[0].payload == {"subsystem": "block"}


def test_linux_thermal_event_contains_only_bounded_sensor_metadata() -> None:
    event = thermal_event((("cpu", 42000),))
    assert event.type == "hardware.thermal_state_changed"
    assert event.payload == {"sensors_millidegrees_c": {"cpu": 42000}}
    assert event.metadata["origin"] == "bounded_sysfs_sampling"


@unittest.skipUnless(platform.system() == "Linux", "Requires native Linux inotify.")
def test_linux_ollama_model_monitor_uses_native_inotify_inventory_events() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory) / "manifests"
        root.mkdir()
        monitor = ollama_model_monitor(root)
        received = []
        monitor.subscribe(received.append)
        monitor.start()
        model = root / "registry.ollama.ai" / "library" / "llama3"
        model.mkdir(parents=True)
        (model / "latest").write_text("manifest content is never read", encoding="utf-8")
        deadline = time.monotonic() + 3
        while not received and time.monotonic() < deadline:
            time.sleep(0.02)
        monitor.stop()

    assert received[-1].type == "ai.models_changed"
    assert received[-1].payload["models"] == ["llama3:latest"]
    assert received[-1].metadata["origin"] == "inotify"


@unittest.skipUnless(platform.system() == "Linux", "Requires native Linux inotify.")
def test_linux_ollama_service_monitor_normalizes_supported_service_lifecycle() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        monitor = ollama_service_monitor((root,))
        received = []
        monitor.subscribe(received.append)
        monitor.start()
        marker = root / "invocation:ollama.service"
        marker.touch()
        deadline = time.monotonic() + 3
        while not received and time.monotonic() < deadline:
            time.sleep(0.02)
        marker.unlink()
        while len(received) < 2 and time.monotonic() < deadline + 3:
            time.sleep(0.02)
        monitor.stop()

    assert [event.type for event in received] == ["service.application_launched", "service.application_terminated"]
    assert all(event.payload == {"name": "Ollama"} for event in received)


@unittest.skipUnless(platform.system() == "Linux", "Requires native Linux facilities.")
def test_linux_l2b_native_monitors_have_restartable_lifecycles() -> None:
    monitors = [LinuxUEventMonitor(), LinuxSleepMonitor(), LinuxSnapshotMonitor(lambda: (), thermal_event, interval=0.05)]
    for monitor in monitors:
        monitor.start()
        assert monitor.is_running() is True
        monitor.stop()
        monitor.start()
        monitor.stop()
        assert monitor.is_running() is False
