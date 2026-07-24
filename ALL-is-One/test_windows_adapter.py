from unittest.mock import patch

from Engine.config import EngineConfig
from Engine.engine import Engine
from Platform.event import EventCategory, PlatformEvent
from Platform.Windows.adapter import WindowsAdapter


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

    adapter.start_monitor()
    adapter.start_monitor()
    assert adapter._monitoring is True
    adapter.stop_monitor()
    adapter.stop_monitor()

    assert adapter._monitoring is False


def test_engine_selects_windows_adapter_without_importing_macos_monitors() -> None:
    engine = Engine(EngineConfig(log_level="INFO", log_file=None))

    with patch("Engine.engine.platform.system", return_value="Windows"):
        assert isinstance(engine._create_platform(), WindowsAdapter)
