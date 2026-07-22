"""
ALL-is-One Platform Adapter Interface

Minden operációs rendszer adapterének ezt az interfészt kell megvalósítania.
A Core kizárólag ezen keresztül kommunikál a platformmal.
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any, Dict

from Platform.event import PlatformEvent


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
