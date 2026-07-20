"""Platform monitor interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable

from Platform.event import PlatformEvent


class PlatformMonitor(ABC):
    """Receives operating-system events; it does not poll for changes."""

    @abstractmethod
    def start(self) -> None:
        """Subscribe to native operating-system events."""

    @abstractmethod
    def stop(self) -> None:
        """Release native operating-system event subscriptions."""

    @abstractmethod
    def is_running(self) -> bool:
        """Return whether the native event subscription is active."""

    @abstractmethod
    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        """Register a recipient for normalized platform events."""
