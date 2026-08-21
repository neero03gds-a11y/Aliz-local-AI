"""
ALL-is-One Platform Adapter Interface

Minden operációs rendszer adapterének ezt az interfészt kell megvalósítania.
A Core kizárólag ezen keresztül kommunikál a platformmal.
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, Dict

from Platform.event import PlatformEvent
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind

if TYPE_CHECKING:
    from Core.Identity.fresh_authentication import (
        FreshPlatformAuthenticationEvidence,
        FreshPlatformAuthenticationRequest,
    )
    from Core.Identity.local_platform_authentication import LocalPlatformPrincipal
    from Platform.accessibility import AccessibilityCapabilitySnapshot
    from Platform.clipboard import ClipboardMetadataSnapshot
    from Platform.foreground import ForegroundApplicationSnapshot
    from Platform.notification import NotificationCapabilitySnapshot
    from Platform.productivity import ProductivityCapabilitySnapshot
    from Platform.screen_observation import ScreenObservationCapabilitySnapshot
    from Platform.operational_snapshot import OperationalSnapshot


class PlatformAdapter(ABC):
    """Absztrakt platform interfész."""

    @abstractmethod
    def discover(self) -> Dict[str, Any]:
        """
        Egyszeri teljes rendszerfeltérképezés.
        Visszatér egy strukturált platform leírással.
        """
        pass

    @abstractmethod
    def start_monitor(self) -> None:
        """
        Elindítja a natív eseményfigyelést.
        """
        pass

    @abstractmethod
    def stop_monitor(self) -> None:
        """
        Leállítja az eseményfigyelést.
        """
        pass

    @abstractmethod
    def subscribe_events(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        """Subscribe to platform-neutral events from this adapter."""
        pass

    @abstractmethod
    def is_supported(self) -> bool:
        """
        Ellenőrzi, hogy a platform támogatott-e.
        """
        pass

    def search_local_resources(
        self,
        name_query: str,
        *,
        maximum_results: int = 20,
        kind: LocalResourceKind | None = None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Return read-only local resource facts when this platform implements it.

        This deliberately has a safe default during cross-platform rollout.
        The Core can report an unavailable capability without knowing a native
        API or receiving an executable platform operation.
        """
        raise NotImplementedError("Local resource discovery is not implemented on this platform.")

    def read_local_principal(self) -> "LocalPlatformPrincipal":
        """Return an opaque local platform principal when this platform supports it."""
        raise NotImplementedError("Local platform principal reading is not implemented on this platform.")

    def list_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        """Return read-only names of platform automation shortcuts when available."""
        raise NotImplementedError("Shortcut discovery is not implemented on this platform.")

    def discover_fresh_authentication_capability(self) -> Dict[str, Any]:
        """Return native fresh-authentication capability facts, never a prompt or credential.

        A Platform may report framework availability and its safe collection
        boundary here.  The Core cannot use this method to authenticate a
        person; a later, separately approved adapter must produce any opaque
        evidence.
        """
        raise NotImplementedError("Fresh authentication discovery is not implemented on this platform.")

    def collect_fresh_authentication_evidence(
        self, request: "FreshPlatformAuthenticationRequest"
    ) -> "FreshPlatformAuthenticationEvidence":
        """Run one visible native owner-authentication request when implemented."""
        raise NotImplementedError("Fresh authentication execution is not implemented on this platform.")

    def read_foreground_application(self) -> "ForegroundApplicationSnapshot":
        """Return content-free facts about the current foreground application."""
        raise NotImplementedError("Foreground application discovery is not implemented on this platform.")

    def discover_accessibility_capability(self) -> "AccessibilityCapabilitySnapshot":
        """Return read-only native UI-control readiness without prompting."""
        raise NotImplementedError("Accessibility discovery is not implemented on this platform.")

    def read_clipboard_metadata(self) -> "ClipboardMetadataSnapshot":
        """Return clipboard change and normalized type facts without payload."""
        raise NotImplementedError("Clipboard metadata discovery is not implemented on this platform.")

    def discover_notification_capability(self) -> "NotificationCapabilitySnapshot":
        """Return local-notification readiness without requesting permission."""
        raise NotImplementedError("Notification discovery is not implemented on this platform.")

    def discover_productivity_capability(self) -> "ProductivityCapabilitySnapshot":
        """Return content-free native productivity readiness without prompting."""
        raise NotImplementedError("Productivity discovery is not implemented on this platform.")

    def discover_screen_observation_capability(self) -> "ScreenObservationCapabilitySnapshot":
        """Return content-free screen-observation readiness without prompting."""
        raise NotImplementedError("Screen-observation discovery is not implemented on this platform.")

    def read_operational_snapshot(self) -> "OperationalSnapshot":
        """Return fresh aggregate host metrics without paths, names or content."""
        raise NotImplementedError("Operational snapshot reading is not implemented on this platform.")
