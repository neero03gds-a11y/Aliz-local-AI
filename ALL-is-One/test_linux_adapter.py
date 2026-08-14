import json
import os
import platform
import struct
import time
import unittest
from types import SimpleNamespace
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
from Platform.Linux.fresh_authentication_discovery import LinuxFreshAuthenticationDiscovery
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider, LinuxPrincipalSnapshot
from Platform.Linux.session_safety_monitor import LinuxSessionSafetyMonitor, LinuxSessionState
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
        "filesystem", "network", "ai", "voice", "devices",
    }
    assert snapshot["identity"]["adapter"] == "Linux"
    assert snapshot["platform"]["system"] == "Linux"
    assert "git" in snapshot["software"]["tool_catalog"]
    assert isinstance(snapshot["software"]["application_catalog"], list)
    assert isinstance(snapshot["network"]["interfaces"], dict)
    assert isinstance(snapshot["filesystem"]["mounts"], list)
    assert "session" in snapshot["runtime"]
    assert snapshot["ai"]["inference_started"] is False
    assert snapshot["voice"]["audio_captured"] is False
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


def test_linux_application_catalog_resolves_only_direct_executable_launchers() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        executable = root / "safe-app"
        executable.touch(mode=0o700)
        direct = root / "direct.desktop"
        direct.write_text(f"[Desktop Entry]\nType=Application\nName=Direct\nExec={executable} --flag %U\n", encoding="utf-8")
        wrapped = root / "wrapped.desktop"
        wrapped.write_text(f"[Desktop Entry]\nType=Application\nName=Wrapped\nExec=sh -c '{executable}'\n", encoding="utf-8")

        catalog = LinuxDiscovery._application_catalog((root,))

    by_name = {item["name"]: item for item in catalog}
    assert by_name["Direct"]["launch_path"] == str(executable.resolve())
    assert by_name["Wrapped"]["launch_path"] is None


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


@unittest.skipUnless(platform.system() == "Linux", "Requires native Linux facilities.")
def test_linux_l3_session_monitor_has_restartable_lifecycle_when_desktop_session_exists() -> None:
    monitor = LinuxSessionSafetyMonitor()
    evidence = monitor.discover()
    if not evidence["availability"]:
        raise unittest.SkipTest("Requires a process-bound systemd-logind desktop session.")

    monitor.start()
    assert monitor.is_running() is True
    monitor.start()
    monitor.stop()
    monitor.stop()
    assert monitor.is_running() is False
    monitor.start()
    monitor.stop()
    assert monitor.is_running() is False


def test_linux_principal_uses_os_sources_and_ignores_environment_identity() -> None:
    provider = LinuxLocalPrincipalProvider()
    account = SimpleNamespace(pw_name="real-user", pw_gid=100)
    session_account = SimpleNamespace(pw_name="session-user", pw_gid=100)
    with (
        patch.dict(os.environ, {"USER": "forged-user", "LOGNAME": "forged-user"}, clear=True),
        patch("Platform.Linux.local_principal.platform.system", return_value="Linux"),
        patch("Platform.Linux.local_principal.os.getuid", return_value=1000),
        patch("Platform.Linux.local_principal.pwd.getpwuid", side_effect=lambda uid: account if uid == 1000 else session_account),
        patch.object(provider, "_session_id", return_value="42"),
        patch.object(provider, "_session_uid", return_value=1001),
        patch.object(provider, "_session_boolean", return_value=True),
        patch.object(LinuxLocalPrincipalProvider, "_session_string", side_effect=lambda _sid, function: "seat0" if function == "sd_session_get_seat" else "x11"),
        patch.object(provider, "_is_administrator", return_value=True),
    ):
        snapshot = provider.discover()

    assert snapshot.uid == 1000
    assert snapshot.username == "real-user"
    assert snapshot.session_user == "session-user"
    assert snapshot.is_remote_session is True
    assert snapshot.session_id == "42"
    assert snapshot.seat_id == "seat0"
    assert snapshot.display_protocol == "x11"
    assert snapshot.principal_status == "known"
    assert snapshot.evidence_freshness == "current_read"
    assert snapshot.owner_verified is False
    assert "forged-user" not in repr(snapshot)


def test_linux_admin_status_never_becomes_device_owner_evidence() -> None:
    snapshot = LinuxPrincipalSnapshot(
        principal_status="known", uid=0, username="root", session_user="root",
        is_administrator=True, is_remote_session=False, session_id="1", seat_id="seat0",
        display_protocol="x11", availability=True, reason="test", source="test",
        evidence_freshness="current_read", observed_at="now",
    )
    assert snapshot.is_administrator is True
    assert snapshot.owner_verified is False
    assert snapshot.to_dict()["owner_verified"] is False


def test_linux_session_monitor_normalizes_and_deduplicates_safety_changes() -> None:
    monitor = LinuxSessionSafetyMonitor("42")
    received = []
    monitor.subscribe(received.append)
    initial = LinuxSessionState(True, True, False, False, "seat0")

    monitor._reconcile(initial, initial)
    monitor._reconcile(initial, LinuxSessionState(True, False, True, False, "seat0"))
    monitor._reconcile(LinuxSessionState(True, False, True, False, "seat0"), LinuxSessionState(True, True, False, False, "seat1"))

    assert [event.type for event in received] == [
        "session.deactivated", "session.locked",
        "session.activated", "session.unlocked", "session.seat_changed",
    ]
    assert all(event.category is EventCategory.SESSION for event in received)


def test_linux_session_monitor_normalizes_session_start_and_end() -> None:
    monitor = LinuxSessionSafetyMonitor("42")
    received = []
    monitor.subscribe(received.append)
    missing = LinuxSessionState(False, False, True, False, None)
    active = LinuxSessionState(True, True, False, True, None)

    monitor._reconcile(missing, active)
    monitor._reconcile(active, missing)

    assert received[0].type == "session.started"
    assert received[-1].type == "session.ended"


def test_linux_session_payload_excludes_credentials_and_personal_content() -> None:
    monitor = LinuxSessionSafetyMonitor("42")
    received = []
    monitor.subscribe(received.append)
    monitor._reconcile(
        LinuxSessionState(True, True, False, False, "seat0"),
        LinuxSessionState(True, False, True, False, "seat0"),
    )
    serialized = json.dumps([dict(event.payload) for event in received]).lower()
    for forbidden in ("password", "credential", "command", "window", "content", "path"):
        assert forbidden not in serialized


def test_linux_fresh_authentication_is_discovery_only() -> None:
    discovery = LinuxFreshAuthenticationDiscovery()
    with (
        patch("Platform.Linux.fresh_authentication_discovery.platform.system", return_value="Linux"),
        patch.object(discovery, "_desktop_agent_present", return_value=True),
        patch("Platform.Linux.fresh_authentication_discovery.Path.is_file", return_value=True),
        patch("Platform.Linux.fresh_authentication_discovery.Path.is_dir", return_value=True),
        patch("Platform.Linux.fresh_authentication_discovery.Path.glob", return_value=iter((Path("libpam.so"),))),
    ):
        result = discovery.discover()

    assert result["available"] is True
    assert result["mechanism"] == "polkit"
    assert result["execution_enabled"] is False
    assert result["reason"] == "discovery_only"
    assert result["password_read"] is False
    assert result["credential_collected"] is False


def test_linux_fresh_authentication_recognizes_kernel_truncated_agent_name() -> None:
    with TemporaryDirectory() as directory:
        proc_root = Path(directory)
        process = proc_root / "123"
        process.mkdir()
        (process / "comm").write_text("lxqt-policykit-\n", encoding="utf-8")

        assert LinuxFreshAuthenticationDiscovery._desktop_agent_present(proc_root) is True


def test_linux_adapter_exposes_shared_principal_and_fresh_auth_contracts() -> None:
    principal = object()
    class PrincipalProvider:
        def read(self): return principal
        def discover(self): return SimpleNamespace(to_dict=lambda: {"uid": 1000})
    class FreshDiscovery:
        def discover(self): return {"available": False, "execution_enabled": False}
    adapter = LinuxAdapter(monitors=(), local_principal_provider=PrincipalProvider(), fresh_authentication_discovery=FreshDiscovery())

    assert adapter.read_local_principal() is principal
    assert adapter.discover_local_principal() == {"uid": 1000}
    assert adapter.discover_fresh_authentication_capability() == {"available": False, "execution_enabled": False}


def test_linux_session_monitor_rejects_non_linux_platform_cleanly() -> None:
    monitor = LinuxSessionSafetyMonitor("42")
    with patch("Platform.Linux.session_safety_monitor.platform.system", return_value="Darwin"):
        try:
            monitor.start()
        except RuntimeError as error:
            assert "only on Linux" in str(error)
        else:
            raise AssertionError("A Linux monitor must reject a non-Linux runtime.")


def test_linux_display_protocol_normalizes_x11_wayland_and_unknown() -> None:
    provider = LinuxLocalPrincipalProvider()
    with patch.object(LinuxLocalPrincipalProvider, "_session_string", side_effect=("x11", "wayland", "tty")):
        assert provider._display_protocol("1") == "x11"
        assert provider._display_protocol("1") == "wayland"
        assert provider._display_protocol("1") == "unknown"
    assert provider._display_protocol(None) == "unknown"


def test_linux_session_evidence_has_explicit_safe_states_and_provenance() -> None:
    active = LinuxSessionSafetyMonitor._normalize_evidence(
        LinuxSessionState(True, True, False, False, "seat0"), "wayland"
    )
    unknown = LinuxSessionSafetyMonitor._normalize_evidence(
        LinuxSessionState(False, False, None, False, None), "tty"
    )

    assert active["session"] == "active"
    assert active["lock"] == "unlocked"
    assert active["display_protocol"] == "wayland"
    assert active["availability"] is True
    assert active["evidence_source"] == "linux.systemd.logind"
    assert unknown["session"] == "unknown"
    assert unknown["lock"] == "unknown"
    assert unknown["display_protocol"] == "unknown"
    assert unknown["availability"] is False


def test_linux_session_discovery_fails_closed_on_unsupported_platform() -> None:
    monitor = LinuxSessionSafetyMonitor()
    with patch("Platform.Linux.session_safety_monitor.platform.system", return_value="Darwin"):
        result = monitor.discover()
    assert result["session"] == "unknown"
    assert result["lock"] == "unknown"
    assert result["display_protocol"] == "unknown"
    assert result["availability"] is False
    assert result["reason"] == "unsupported_platform"
