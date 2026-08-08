import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from Engine.config import EngineConfig
from Engine.engine import Engine
from Platform.event import EventCategory, PlatformEvent
from Platform.Linux.adapter import LinuxAdapter
from Platform.Linux.discovery import LinuxDiscovery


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
    adapter = LinuxAdapter()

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
