"""Linux platform adapter and its shared platform-neutral event bus."""

from __future__ import annotations

import platform
from collections.abc import Callable, Iterable

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus
from Platform.Linux.discovery import LinuxDiscovery
from Platform.Linux.clipboard_discovery import LinuxClipboardDiscovery
from Platform.Linux.foreground_discovery import LinuxForegroundDiscovery
from Platform.Linux.fresh_authentication_discovery import LinuxFreshAuthenticationDiscovery
from Platform.Linux.inotify_monitor import ollama_model_monitor, ollama_service_monitor
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider
from Platform.Linux.network_monitor import LinuxNetworkMonitor
from Platform.Linux.notification_discovery import LinuxNotificationDiscovery
from Platform.Linux.process_monitor import LinuxProcessMonitor
from Platform.Linux.sleep_monitor import LinuxSleepMonitor
from Platform.Linux.session_safety_monitor import LinuxSessionSafetyMonitor
from Platform.Linux.snapshot_monitor import LinuxSnapshotMonitor, thermal_event, thermal_snapshot
from Platform.Linux.uevent_monitor import LinuxUEventMonitor
from Platform.monitor import PlatformMonitor
from Platform.operational_snapshot import OperationalSnapshotCollector


class LinuxAdapter(PlatformAdapter):
    """Coordinate read-only Linux discovery and normalized monitor events.

    The first native pair observes user-visible X11 applications and kernel
    route-netlink changes. Tests may inject monitors without changing the
    Core-facing lifecycle or event contract.
    """

    def __init__(
        self,
        *,
        monitors: Iterable[PlatformMonitor] | None = None,
        local_principal_provider: LinuxLocalPrincipalProvider | None = None,
        fresh_authentication_discovery: LinuxFreshAuthenticationDiscovery | None = None,
    ) -> None:
        self._events = EventBus()
        self._discovery = LinuxDiscovery()
        self._foreground_discovery = LinuxForegroundDiscovery()
        self._clipboard_discovery = LinuxClipboardDiscovery()
        self._notification_discovery = LinuxNotificationDiscovery()
        self._process_monitor = LinuxProcessMonitor()
        self._network_monitor = LinuxNetworkMonitor()
        self._uevent_monitor = LinuxUEventMonitor()
        self._sleep_monitor = LinuxSleepMonitor()
        self._thermal_monitor = LinuxSnapshotMonitor(thermal_snapshot, thermal_event)
        self._service_monitor = ollama_service_monitor()
        self._ai_monitor = ollama_model_monitor()
        self._session_monitor = LinuxSessionSafetyMonitor()
        self._local_principal_provider = local_principal_provider or LinuxLocalPrincipalProvider()
        self._fresh_authentication_discovery = fresh_authentication_discovery or LinuxFreshAuthenticationDiscovery()
        self._operational_snapshot = OperationalSnapshotCollector("linux")
        self._monitors = (
            tuple(monitors)
            if monitors is not None
            else (
                self._process_monitor,
                self._network_monitor,
                self._uevent_monitor,
                self._sleep_monitor,
                self._thermal_monitor,
                self._service_monitor,
                self._ai_monitor,
                self._session_monitor,
            )
        )
        self._unsubscribe_monitors = tuple(
            monitor.subscribe(self._events.publish) for monitor in self._monitors
        )

    def discover(self) -> dict:
        return self._discovery.run()

    def read_operational_snapshot(self):
        """Return current aggregate host measurements for read-only surfaces."""
        return self._operational_snapshot.collect()

    def subscribe_events(
        self, handler: Callable[[PlatformEvent], None]
    ) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def start_monitor(self) -> None:
        """Start monitors idempotently and roll back this call on failure."""
        started: list[PlatformMonitor] = []
        try:
            for monitor in self._monitors:
                if monitor.is_running():
                    continue
                monitor.start()
                if monitor.is_running():
                    started.append(monitor)
        except Exception:
            for monitor in reversed(started):
                monitor.stop()
            raise

    def stop_monitor(self) -> None:
        """Stop every monitor in reverse order and report cleanup failures."""
        failures: list[Exception] = []
        for monitor in reversed(self._monitors):
            try:
                monitor.stop()
            except Exception as error:
                failures.append(error)
        if failures:
            raise RuntimeError("One or more Linux monitors could not stop cleanly.") from failures[0]

    def is_supported(self) -> bool:
        return platform.system() == "Linux"

    def read_local_principal(self):
        """Return the process-bound opaque Linux UID principal fact."""
        return self._local_principal_provider.read()

    def discover_local_principal(self) -> dict[str, object]:
        """Return read-only account and logind-session facts without owner claims."""
        return self._local_principal_provider.discover().to_dict()

    def discover_session_safety(self) -> dict[str, object]:
        """Return current normalized session evidence without changing session state."""
        return self._session_monitor.discover()

    def discover_fresh_authentication_capability(self) -> dict[str, object]:
        """Return discovery-only polkit/PAM/desktop-agent readiness."""
        return self._fresh_authentication_discovery.discover()

    def read_foreground_application(self):
        return self._foreground_discovery.read()

    def discover_foreground_capability(self) -> dict[str, object]:
        return self._foreground_discovery.capability()

    def read_clipboard_metadata(self):
        return self._clipboard_discovery.discover()

    def discover_clipboard_capability(self) -> dict[str, object]:
        return self._clipboard_discovery.capability()

    def discover_notification_capability(self):
        return self._notification_discovery.discover()

    def discover_local_ai_capability(self) -> dict[str, object]:
        """Return prompt-free local runtime and fixed loopback endpoint readiness."""
        return self._discovery.discover_local_ai_capability()

    def discover_speech_capability(self) -> dict[str, object]:
        """Return content-free TTS, microphone, recognizer and credential readiness."""
        return self._discovery.discover_speech_capability()
