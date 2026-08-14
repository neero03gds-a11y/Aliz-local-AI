from unittest.mock import patch
import platform
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from Engine.config import EngineConfig
from Engine.engine import Engine
from Platform.event import EventCategory, PlatformEvent
from Platform.Windows.adapter import WindowsAdapter
from Platform.Windows.ai_monitor import WindowsAIModelMonitor
from Platform.Windows.device_monitor import WindowsDeviceMonitor
from Platform.Windows.discovery import WindowsDiscovery
from Platform.Windows.hardware_monitor import WindowsHardwareMonitor
from Platform.Windows.network_monitor import WindowsNetworkMonitor
from Platform.Windows.process_monitor import WindowsProcessMonitor
from Platform.Windows.service_monitor import WindowsServiceMonitor
from Platform.Windows.session_monitor import WindowsSessionMonitor
from Platform.Windows.voice_discovery import WindowsVoiceDiscovery
from Core.Identity.local_platform_authentication import LocalPlatformPrincipal


def test_windows_adapter_uses_the_shared_platform_neutral_event_bus() -> None:
    adapter = WindowsAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    adapter._events.publish(
        PlatformEvent(source="windows.test", category=EventCategory.CUSTOM, type="test.event")
    )
    unsubscribe()

    assert [event.type for event in received] == ["test.event"]


def test_windows_adapter_support_depends_on_the_running_platform() -> None:
    adapter = WindowsAdapter()

    with patch("Platform.Windows.adapter.platform.system", return_value="Windows"):
        assert adapter.is_supported() is True
    with patch("Platform.Windows.adapter.platform.system", return_value="Darwin"):
        assert adapter.is_supported() is False


def test_windows_adapter_lifecycle_is_idempotent_until_native_monitors_are_added() -> None:
    adapter = WindowsAdapter()

    adapter._monitors = ()
    adapter.start_monitor()
    adapter.start_monitor()
    adapter.stop_monitor()
    adapter.stop_monitor()

    assert adapter._filesystem_monitor.is_running() is False


def test_engine_selects_windows_adapter_without_importing_macos_monitors() -> None:
    engine = Engine(EngineConfig(log_level="INFO", log_file=None))

    with patch("Engine.engine.platform.system", return_value="Windows"):
        assert isinstance(engine._create_platform(), WindowsAdapter)


def test_windows_discovery_returns_the_platform_neutral_read_only_snapshot() -> None:
    voice_discovery = WindowsVoiceDiscovery(
        voice_records=lambda: (), recognizer_records=lambda: (),
        microphone_probe=lambda: 0,
        permission_probe=lambda: ("not_determined", "not_determined"),
        platform_name="Windows",
    )
    snapshot = WindowsDiscovery(voice_discovery=voice_discovery).run()

    assert set(snapshot) == {
        "identity", "platform", "hardware", "software", "runtime", "filesystem",
        "network", "ai", "devices", "voice",
    }
    assert snapshot["identity"]["adapter"] == "Windows"
    assert "git" in snapshot["software"]["tool_catalog"]
    assert isinstance(snapshot["filesystem"]["mounts"], list)
    assert snapshot["voice"]["platform_id"] == "windows"
    assert snapshot["voice"]["speech_output"]["execution_enabled"] is False
    assert snapshot["voice"]["speech_input"]["permission_requested"] is False
    assert snapshot["voice"]["speech_input"]["microphone_capture_started"] is False


def test_windows_session_monitor_translates_only_lock_and_unlock_broadcasts() -> None:
    monitor = WindowsSessionMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._handle_message(monitor._WM_WTSSESSION_CHANGE, monitor._WTS_SESSION_LOCK, 0)
    monitor._handle_message(monitor._WM_WTSSESSION_CHANGE, monitor._WTS_SESSION_UNLOCK, 0)
    monitor._handle_message(monitor._WM_WTSSESSION_CHANGE, 99, 0)
    unsubscribe()

    assert [event.type for event in received] == ["session.locked", "session.unlocked"]
    assert all(event.category is EventCategory.SESSION for event in received)


@unittest.skipUnless(platform.system() == "Windows", "Requires native Windows session notifications.")
def test_windows_session_monitor_registers_and_releases_native_notifications() -> None:
    monitor = WindowsSessionMonitor()

    monitor.start()
    assert monitor.is_running() is True
    monitor.stop()
    assert monitor.is_running() is False


def test_windows_adapter_exposes_only_the_provider_structured_principal() -> None:
    principal = LocalPlatformPrincipal("windows", "opaque-test-sid", "test.provider")

    class FixedPrincipalProvider:
        def read(self) -> LocalPlatformPrincipal:
            return principal

    adapter = WindowsAdapter(local_principal_provider=FixedPrincipalProvider())

    assert adapter.read_local_principal() is principal


def test_windows_discovery_normalizes_a_sorted_deduplicated_application_catalog() -> None:
    catalog = WindowsDiscovery._application_catalog([
        {"DisplayName": "Zulu", "DisplayVersion": "2", "InstallLocation": "C:\\Zulu"},
        {"DisplayName": "Alpha", "DisplayVersion": "1", "InstallLocation": "C:\\Alpha"},
        {"DisplayName": "alpha", "DisplayVersion": "1", "InstallLocation": "c:\\alpha"},
        {"DisplayName": "Broken", "DisplayVersion": 3, "InstallLocation": None},
        {"DisplayVersion": "1", "InstallLocation": "C:\\Missing"},
    ])

    assert catalog == [
        {"name": "Alpha", "bundle_id": None, "version": "1", "path": "C:\\Alpha", "launch_path": None},
        {"name": "Broken", "bundle_id": None, "version": None, "path": None, "launch_path": None},
        {"name": "Zulu", "bundle_id": None, "version": "2", "path": "C:\\Zulu", "launch_path": None},
    ]


def test_windows_discovery_exposes_only_argument_free_existing_display_icon_executables() -> None:
    with TemporaryDirectory() as directory:
        executable = Path(directory) / "TestApp.exe"
        executable.touch()
        catalog = WindowsDiscovery._application_catalog([
            {"DisplayName": "Safe", "DisplayIcon": f'"{executable}",0'},
            {"DisplayName": "Unsafe", "DisplayIcon": f'"{executable}" --extra'},
        ])

    assert catalog[0]["launch_path"] == str(executable.resolve())
    assert catalog[1]["launch_path"] is None


def test_windows_discovery_normalizes_loopback_ollama_tags_and_handles_unavailability() -> None:
    models = WindowsDiscovery._normalise_ollama_models({
        "models": [
            {"name": "gemma3:12b", "size": 8_100_000_000, "modified_at": "2026-07-25T00:00:00Z", "details": {"family": "gemma3"}},
            {"name": "broken"},
        ]
    })

    assert models == [
        {"name": "broken", "size_bytes": None, "modified_at": None, "details": {}},
        {"name": "gemma3:12b", "size_bytes": 8_100_000_000, "modified_at": "2026-07-25T00:00:00Z", "details": {"family": "gemma3"}},
    ]
    with patch("Platform.Windows.discovery.urlopen", side_effect=OSError("unavailable")):
        snapshot = WindowsDiscovery._ai_info(Path.home())
    assert snapshot["ollama"]["service_available"] is False
    assert snapshot["ollama"]["models"] == []


def test_windows_filesystem_monitor_normalizes_native_notification_data() -> None:
    adapter = WindowsAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)
    name = "report.txt".encode("utf-16-le")
    data = (0).to_bytes(4, "little") + (3).to_bytes(4, "little") + len(name).to_bytes(4, "little") + name

    adapter._filesystem_monitor._publish_notifications(Path("C:/watch"), data)
    unsubscribe()

    assert received[0].type == "filesystem.modified"
    assert received[0].payload["path"].endswith("report.txt")


def test_windows_adapter_accepts_only_explicit_filesystem_watch_paths() -> None:
    with TemporaryDirectory() as directory:
        adapter = WindowsAdapter(filesystem_watch_paths=[Path(directory)])

        assert adapter._filesystem_monitor._watch_paths == (Path(directory).resolve(),)


def test_windows_adapter_rolls_back_monitors_started_by_a_failed_start() -> None:
    class FakeMonitor:
        def __init__(self, fail_on_start: bool = False) -> None:
            self.fail_on_start = fail_on_start
            self.running = False
            self.stop_calls = 0

        def is_running(self) -> bool:
            return self.running

        def start(self) -> None:
            if self.fail_on_start:
                raise RuntimeError("planned monitor failure")
            self.running = True

        def stop(self) -> None:
            self.stop_calls += 1
            self.running = False

    adapter = WindowsAdapter()
    first = FakeMonitor()
    failing = FakeMonitor(fail_on_start=True)
    adapter._monitors = (first, failing)

    try:
        adapter.start_monitor()
    except RuntimeError as error:
        assert str(error) == "planned monitor failure"
    else:
        raise AssertionError("A failed native monitor must abort adapter startup.")

    assert first.stop_calls == 1
    assert first.running is False


def test_windows_process_monitor_normalizes_user_visible_application_events() -> None:
    monitor = WindowsProcessMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message({"kind": "application_launched", "application": {"pid": 42, "name": "Example"}})
    unsubscribe()

    assert received[0].category is EventCategory.PROCESS
    assert received[0].type == "process.application_launched"
    assert received[0].payload["pid"] == 42


def test_window_destruction_does_not_publish_a_false_process_termination() -> None:
    monitor = WindowsProcessMonitor()
    monitor._active_pids.add(42)
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._handle_user_visible_window(0x8001, 42)
    unsubscribe()

    assert received == []


def test_process_monitor_cleans_up_after_a_failed_start() -> None:
    monitor = WindowsProcessMonitor()

    def failed_run() -> None:
        monitor._startup_error = RuntimeError("planned native startup failure")
        monitor._ready.set()

    with patch("Platform.Windows.process_monitor.platform.system", return_value="Windows"), patch.object(monitor, "_run", failed_run):
        try:
            monitor.start()
        except RuntimeError as error:
            assert "could not start" in str(error)
        else:
            raise AssertionError("A failed native process monitor must abort startup.")

    assert monitor._thread is None
    assert monitor.is_running() is False


@unittest.skipUnless(platform.system() == "Windows", "Requires native Windows message queues.")
def test_process_monitor_can_start_and_stop_immediately() -> None:
    monitor = WindowsProcessMonitor()

    monitor.start()
    assert monitor.is_running() is True
    monitor.stop()

    assert monitor.is_running() is False


def test_windows_network_monitor_normalizes_interface_changes() -> None:
    monitor = WindowsNetworkMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._handle_interface_change(None, None, False)
    unsubscribe()

    assert received[0].category is EventCategory.NETWORK
    assert received[0].type == "network.path_changed"
    assert received[0].payload == {"change": "interface_changed"}


def test_windows_hardware_monitor_normalizes_power_broadcasts() -> None:
    monitor = WindowsHardwareMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._handle_message(monitor._WM_POWERBROADCAST, monitor._PBT_APMSUSPEND, 0)
    monitor._handle_message(monitor._WM_POWERBROADCAST, monitor._PBT_APMRESUMEAUTOMATIC, 0)
    unsubscribe()

    assert [event.type for event in received] == ["hardware.system_will_sleep", "hardware.system_did_wake"]
    assert all(event.category is EventCategory.HARDWARE for event in received)


def test_windows_device_monitor_normalizes_connection_broadcasts() -> None:
    monitor = WindowsDeviceMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._handle_message(monitor._WM_DEVICECHANGE, monitor._DBT_DEVICEARRIVAL, 0)
    monitor._handle_message(monitor._WM_DEVICECHANGE, monitor._DBT_DEVICEREMOVECOMPLETE, 0)
    unsubscribe()

    assert [event.type for event in received] == ["device.connected", "device.disconnected"]
    assert all(event.category is EventCategory.DEVICE for event in received)


def test_windows_adapter_forwards_process_and_network_events_on_one_bus() -> None:
    adapter = WindowsAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    adapter._process_monitor._publish_message({"kind": "application_terminated", "application": {"pid": 42}})
    adapter._network_monitor._handle_interface_change(None, None, False)
    unsubscribe()

    assert [event.type for event in received] == [
        "process.application_terminated", "network.path_changed",
    ]


def test_windows_adapter_forwards_hardware_and_device_events_on_one_bus() -> None:
    adapter = WindowsAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    adapter._hardware_monitor._publish_message({"kind": "power_state_changed"})
    adapter._device_monitor._publish_message({"kind": "device_connected"})
    unsubscribe()

    assert [event.type for event in received] == ["hardware.power_state_changed", "device.connected"]


def test_windows_service_monitor_normalizes_ollama_lifecycle_events() -> None:
    monitor = WindowsServiceMonitor()
    received = []
    unsubscribe = monitor.subscribe(received.append)

    monitor._publish_message("service_application_launched")
    monitor._publish_message("service_application_terminated")
    unsubscribe()

    assert [event.type for event in received] == ["service.application_launched", "service.application_terminated"]
    assert all(event.category is EventCategory.SERVICE for event in received)
    assert received[0].payload == {"name": "Ollama", "pids": []}


def test_windows_ai_monitor_normalizes_local_model_inventory_change() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        first = root / "registry.ollama.ai" / "library" / "gemma3" / "4b"
        first.parent.mkdir(parents=True)
        first.write_text("{}")
        monitor = WindowsAIModelMonitor(manifest_root=root)
        monitor._models = monitor._discover_models()
        received = []
        unsubscribe = monitor.subscribe(received.append)

        added = root / "registry.ollama.ai" / "library" / "gemma3" / "12b"
        added.write_text("{}")
        monitor._handle_store_change()
        unsubscribe()

    assert received[0].category is EventCategory.AI
    assert received[0].type == "ai.models_changed"
    assert received[0].payload["provider"] == "ollama"
    assert received[0].payload["added_models"] == ["gemma3:12b"]


def test_windows_adapter_forwards_service_and_ai_events_on_one_bus() -> None:
    adapter = WindowsAdapter()
    received = []
    unsubscribe = adapter.subscribe_events(received.append)

    adapter._service_monitor._publish_message("service_application_launched")
    adapter._ai_monitor._events.publish(
        PlatformEvent(source="windows.test", category=EventCategory.AI, type="ai.models_changed")
    )
    unsubscribe()

    assert [event.type for event in received] == ["service.application_launched", "ai.models_changed"]


@unittest.skipUnless(platform.system() == "Windows", "Requires native Windows message windows.")
def test_hardware_and_device_monitors_can_start_and_stop_immediately() -> None:
    hardware, device = WindowsHardwareMonitor(), WindowsDeviceMonitor()

    hardware.start()
    device.start()
    assert hardware.is_running() is True
    assert device.is_running() is True
    device.stop()
    hardware.stop()


@unittest.skipUnless(platform.system() == "Windows", "Requires native Windows message windows.")
def test_hardware_and_device_monitors_can_restart_cleanly() -> None:
    for monitor in (WindowsHardwareMonitor(), WindowsDeviceMonitor()):
        monitor.start()
        monitor.stop()
        monitor.start()
        assert monitor.is_running() is True
        monitor.stop()
        assert monitor.is_running() is False


def test_hardware_monitor_failed_start_can_be_stopped_safely() -> None:
    monitor = WindowsHardwareMonitor()

    def failed_run() -> None:
        monitor._startup_error = RuntimeError("planned native startup failure")
        monitor._ready.set()

    with patch("Platform.Windows.message_monitor.platform.system", return_value="Windows"), patch.object(monitor, "_run", failed_run):
        try:
            monitor.start()
        except RuntimeError as error:
            assert "could not start" in str(error)
        else:
            raise AssertionError("A failed native startup must be reported.")
        monitor.stop()

    assert monitor.is_running() is False
