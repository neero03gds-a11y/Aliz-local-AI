"""macOS adapter that coordinates discovery and native platform monitors."""

from __future__ import annotations

import platform
from collections.abc import Callable, Iterable
from pathlib import Path
from threading import RLock

from Platform.adapter import PlatformAdapter
from Platform.macOS.accessibility_discovery import MacOSAccessibilityDiscovery
from Platform.macOS.clipboard_discovery import MacOSClipboardDiscovery
from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.macOS.ai_monitor import MacOSAIModelMonitor
from Platform.macOS.device_monitor import MacOSDeviceMonitor
from Platform.macOS.discovery import MacOSDiscovery
from Platform.macOS.hardware_monitor import MacOSHardwareMonitor
from Platform.macOS.monitor import MacOSMonitor
from Platform.macOS.network_monitor import MacOSNetworkMonitor
from Platform.macOS.notification_discovery import MacOSNotificationDiscovery
from Platform.macOS.productivity_discovery import MacOSProductivityDiscovery
from Platform.macOS.screen_observation_discovery import MacOSScreenObservationDiscovery
from Platform.macOS.process_monitor import MacOSProcessMonitor
from Platform.macOS.service_monitor import MacOSServiceMonitor
from Platform.macOS.session_monitor import MacOSSessionMonitor
from Platform.macOS.fresh_authentication_discovery import MacOSFreshAuthenticationDiscovery
from Platform.macOS.fresh_authentication import MacOSFreshAuthentication
from Platform.macOS.foreground_discovery import MacOSForegroundDiscovery
from Platform.macOS.resource_discovery import MacOSLocalResourceDiscovery
from Platform.macOS.shortcuts_discovery import MacOSShortcutsDiscovery
from Platform.monitor import PlatformMonitor
from Platform.operational_snapshot import OperationalSnapshotCollector
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


class MacOSAdapter(PlatformAdapter):
    """Coordinate macOS discovery and publish all monitor events on one bus.

    ``filesystem_watch_paths`` is explicit by design.  The adapter never
    chooses personal directories or silently watches a user's home folder.
    """

    def __init__(self, filesystem_watch_paths: Iterable[str | Path] = ()) -> None:
        self._events = EventBus()
        self._session_event_lock = RLock()
        self._latest_session_event: PlatformEvent | None = None
        self._accessibility_discovery = MacOSAccessibilityDiscovery()
        self._clipboard_discovery = MacOSClipboardDiscovery()
        self._notification_discovery = MacOSNotificationDiscovery()
        self._productivity_discovery = MacOSProductivityDiscovery()
        self._screen_observation_discovery = MacOSScreenObservationDiscovery()
        self._discovery = MacOSDiscovery()
        self._resource_discovery = MacOSLocalResourceDiscovery()
        self._shortcuts_discovery = MacOSShortcutsDiscovery()
        self._filesystem_monitor = MacOSMonitor(filesystem_watch_paths)
        self._process_monitor = MacOSProcessMonitor()
        self._network_monitor = MacOSNetworkMonitor()
        self._hardware_monitor = MacOSHardwareMonitor()
        self._device_monitor = MacOSDeviceMonitor()
        self._service_monitor = MacOSServiceMonitor()
        self._ai_monitor = MacOSAIModelMonitor()
        self._session_monitor = MacOSSessionMonitor()
        self._fresh_authentication_discovery = MacOSFreshAuthenticationDiscovery()
        self._fresh_authentication = MacOSFreshAuthentication()
        self._foreground_discovery = MacOSForegroundDiscovery()
        self._operational_snapshot = OperationalSnapshotCollector("macos")
        self._monitors: tuple[PlatformMonitor, ...] = (
            self._filesystem_monitor,
            self._process_monitor,
            self._network_monitor,
            self._hardware_monitor,
            self._device_monitor,
            self._service_monitor,
            self._ai_monitor,
            self._session_monitor,
        )
        self._unsubscribe_monitors = tuple(
            monitor.subscribe(self._receive_monitor_event) for monitor in self._monitors
        )

    def _receive_monitor_event(self, event: PlatformEvent) -> None:
        """Publish monitor events while retaining the latest session boundary.

        Native monitors start before Core subscribes to the Engine runtime.  A
        one-item session replay prevents the initial lock state from being lost
        without retaining payloads or general platform history.
        """

        if event.category is EventCategory.SESSION:
            with self._session_event_lock:
                self._latest_session_event = event
        self._events.publish(event)

    def discover(self):
        return self._discovery.run()

    def read_operational_snapshot(self):
        """Return current aggregate host measurements for read-only surfaces."""
        return self._operational_snapshot.collect()

    def search_local_resources(
        self,
        name_query: str,
        *,
        maximum_results: int = 20,
        kind: LocalResourceKind | None = None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Translate a read-only, home-scoped macOS resource lookup."""
        return self._resource_discovery.search(
            name_query, maximum_results=maximum_results, kind=kind
        )

    def list_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        """Translate the native Shortcuts catalog into bounded platform facts."""
        return self._shortcuts_discovery.list(maximum_results=maximum_results)

    def discover_fresh_authentication_capability(self) -> dict[str, object]:
        """Translate only LocalAuthentication framework availability into shared facts."""
        return self._fresh_authentication_discovery.discover()

    def collect_fresh_authentication_evidence(self, request):
        """Present one native macOS owner-authentication dialog for an exact request."""
        return self._fresh_authentication.authenticate(request)

    def read_foreground_application(self):
        """Return only application identity and content-free window geometry."""
        return self._foreground_discovery.read()

    def discover_accessibility_capability(self):
        """Report Accessibility readiness without displaying a system prompt."""
        return self._accessibility_discovery.discover()

    def read_clipboard_metadata(self):
        """Return normalized clipboard types and change state without payload."""
        return self._clipboard_discovery.discover()

    def discover_notification_capability(self):
        """Return notification authorization state without displaying a prompt."""
        return self._notification_discovery.discover()

    def discover_productivity_capability(self):
        """Report productivity framework, app and authorization facts without content or prompts."""
        return self._productivity_discovery.discover()

    def discover_screen_observation_capability(self):
        """Report Screen Recording readiness without reading pixels or displaying a prompt."""
        return self._screen_observation_discovery.discover()

    def subscribe_events(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        """Subscribe to platform-neutral events from every active monitor."""
        unsubscribe = self._events.subscribe(handler)
        with self._session_event_lock:
            latest_session_event = self._latest_session_event
        if latest_session_event is not None:
            handler(latest_session_event)
        return unsubscribe

    def start_monitor(self) -> None:
        """Start every monitor, undoing this call's work if one fails."""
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
        """Stop all monitor subscriptions in reverse startup order."""
        failures: list[Exception] = []
        for monitor in reversed(self._monitors):
            try:
                monitor.stop()
            except Exception as error:
                failures.append(error)
        if failures:
            raise RuntimeError("One or more macOS monitors could not stop cleanly.") from failures[0]

    def is_supported(self) -> bool:
        return platform.system() == "Darwin"
