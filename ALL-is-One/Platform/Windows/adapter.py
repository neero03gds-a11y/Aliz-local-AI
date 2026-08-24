"""Windows platform adapter and its shared platform-neutral event bus."""

from __future__ import annotations

import platform
from collections.abc import Callable, Iterable
from pathlib import Path
from threading import RLock

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus
from Platform.Windows.discovery import WindowsDiscovery
from Platform.Windows.ai_monitor import WindowsAIModelMonitor
from Platform.Windows.device_monitor import WindowsDeviceMonitor
from Platform.Windows.hardware_monitor import WindowsHardwareMonitor
from Platform.Windows.monitor import WindowsFilesystemMonitor
from Platform.Windows.network_monitor import WindowsNetworkMonitor
from Platform.Windows.process_monitor import WindowsProcessMonitor
from Platform.Windows.service_monitor import WindowsServiceMonitor
from Platform.Windows.session_monitor import WindowsSessionMonitor
from Platform.Windows.local_principal import WindowsLocalPrincipalProvider
from Platform.Windows.fresh_authentication_discovery import WindowsFreshAuthenticationDiscovery
from Platform.Windows.fresh_authentication import WindowsFreshAuthentication
from Platform.event import EventCategory
from Platform.operational_snapshot import OperationalSnapshotCollector
from Platform.Windows.voice_discovery import WindowsVoiceDiscovery


class WindowsAdapter(PlatformAdapter):
    """Windows boundary for Core.

    Native Windows monitors are intentionally added only as they are
    implemented.  Their normalized ``PlatformEvent`` values must be published
    through ``_events``; this keeps the Core contract identical to macOS.
    """

    def __init__(
        self,
        filesystem_watch_paths: Iterable[str | Path] = (),
        *,
        local_principal_provider: WindowsLocalPrincipalProvider | None = None,
        fresh_authentication_discovery: WindowsFreshAuthenticationDiscovery | None = None,
        fresh_authentication: WindowsFreshAuthentication | None = None,
        voice_discovery: WindowsVoiceDiscovery | None = None,
    ) -> None:
        self._events = EventBus()
        self._session_event_lock = RLock()
        self._latest_session_event: PlatformEvent | None = None
        self._discovery = WindowsDiscovery()
        self._filesystem_monitor = WindowsFilesystemMonitor(filesystem_watch_paths)
        self._process_monitor = WindowsProcessMonitor()
        self._network_monitor = WindowsNetworkMonitor()
        self._hardware_monitor = WindowsHardwareMonitor()
        self._device_monitor = WindowsDeviceMonitor()
        self._service_monitor = WindowsServiceMonitor()
        self._ai_monitor = WindowsAIModelMonitor()
        self._session_monitor = WindowsSessionMonitor()
        self._local_principal_provider = local_principal_provider or WindowsLocalPrincipalProvider()
        self._fresh_authentication_discovery = (
            fresh_authentication_discovery or WindowsFreshAuthenticationDiscovery()
        )
        self._fresh_authentication = fresh_authentication or WindowsFreshAuthentication()
        self._voice_discovery = voice_discovery or WindowsVoiceDiscovery()
        self._operational_snapshot = OperationalSnapshotCollector("windows")
        self._monitors = (
            self._filesystem_monitor, self._process_monitor, self._network_monitor,
            self._hardware_monitor, self._device_monitor,
            self._service_monitor, self._ai_monitor, self._session_monitor,
        )
        self._unsubscribe_monitors = tuple(
            monitor.subscribe(self._receive_monitor_event) for monitor in self._monitors
        )

    def _receive_monitor_event(self, event: PlatformEvent) -> None:
        if event.category is EventCategory.SESSION:
            with self._session_event_lock:
                self._latest_session_event = event
        self._events.publish(event)

    def discover(self) -> dict:
        return self._discovery.run()

    def read_operational_snapshot(self):
        """Return current aggregate host measurements for read-only surfaces."""
        return self._operational_snapshot.collect()

    def subscribe_events(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        unsubscribe = self._events.subscribe(handler)
        with self._session_event_lock:
            latest = self._latest_session_event
        if latest is not None:
            handler(latest)
        return unsubscribe

    def discover_fresh_authentication_capability(self) -> dict[str, object]:
        """Return content-free Windows Hello/WebAuthn readiness without opening UI."""
        return dict(self._fresh_authentication_discovery.discover())

    def discover_voice_capability(self) -> dict[str, object]:
        """Return promptless speech facts and disabled future execution routes."""
        return dict(self._voice_discovery.describe())

    def collect_fresh_authentication_evidence(self, request):
        """Use only a reviewed credential-free native verifier; never credential UI."""
        return self._fresh_authentication.authenticate(request)

    def start_monitor(self) -> None:
        """Start native monitors, rolling back monitors started by this call."""
        started = []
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
        """Stop native monitor subscriptions in reverse startup order."""
        for monitor in reversed(self._monitors):
            monitor.stop()

    def is_supported(self) -> bool:
        return platform.system() == "Windows"

    def read_local_principal(self):
        """Read only the provider's opaque current-token principal fact."""
        return self._local_principal_provider.read()
