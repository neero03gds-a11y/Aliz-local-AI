"""
ALL-is-One Platform Adapter Interface

Minden operációs rendszer adapterének ezt az interfészt kell megvalósítania.
A Core kizárólag ezen keresztül kommunikál a platformmal.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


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
    def is_supported(self) -> bool:
        """
        Ellenőrzi, hogy a platform támogatott-e.
        """
        pass