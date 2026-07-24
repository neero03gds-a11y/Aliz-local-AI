from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

from Engine.config import EngineConfig
from Engine.engine import Engine
from Platform.event import EventCategory, PlatformEvent
from Platform.Windows.adapter import WindowsAdapter
from Platform.Windows.discovery import WindowsDiscovery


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

    with patch("Platform.Windows.monitor.platform.system", return_value="Windows"):
        adapter.start_monitor()
        adapter.start_monitor()
        assert adapter._filesystem_monitor.is_running() is True
        adapter.stop_monitor()
        adapter.stop_monitor()

    assert adapter._filesystem_monitor.is_running() is False


def test_engine_selects_windows_adapter_without_importing_macos_monitors() -> None:
    engine = Engine(EngineConfig(log_level="INFO", log_file=None))

    with patch("Engine.engine.platform.system", return_value="Windows"):
        assert isinstance(engine._create_platform(), WindowsAdapter)


def test_windows_discovery_returns_the_platform_neutral_read_only_snapshot() -> None:
    snapshot = WindowsDiscovery().run()

    assert set(snapshot) == {
        "identity", "platform", "hardware", "software", "runtime", "filesystem",
        "network", "ai", "devices",
    }
    assert snapshot["identity"]["adapter"] == "Windows"
    assert "git" in snapshot["software"]["tool_catalog"]
    assert isinstance(snapshot["filesystem"]["mounts"], list)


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
