"""Read-only capability view derived from a Platform Discovery snapshot."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType
from typing import Any


@dataclass(frozen=True, slots=True)
class Capability:
    """One capability reported by the local platform."""

    name: str
    available: bool
    details: Mapping[str, Any]


class CapabilityRegistry:
    """Expose Discovery-derived capabilities without making decisions."""

    def __init__(self, capabilities: Mapping[str, Capability]) -> None:
        self._capabilities = MappingProxyType(dict(capabilities))

    @classmethod
    def from_discovery(cls, snapshot: Mapping[str, Any]) -> "CapabilityRegistry":
        filesystem = _mapping(snapshot.get("filesystem"))
        network = _mapping(snapshot.get("network"))
        ai = _mapping(snapshot.get("ai"))
        ollama = _mapping(ai.get("ollama"))
        capabilities = {
            "platform": Capability("platform", True, _mapping(snapshot.get("platform"))),
            "filesystem": Capability("filesystem", bool(filesystem.get("home_exists")), filesystem),
            "network": Capability("network", bool(network.get("interfaces")), network),
            "ollama": Capability("ollama", bool(ollama.get("command_available")), ollama),
        }
        return cls(capabilities)

    def get(self, name: str) -> Capability | None:
        return self._capabilities.get(name)

    def is_available(self, name: str) -> bool:
        capability = self.get(name)
        return capability.available if capability is not None else False

    def all(self) -> Mapping[str, Capability]:
        return self._capabilities


def _mapping(value: Any) -> Mapping[str, Any]:
    return MappingProxyType(dict(value)) if isinstance(value, Mapping) else MappingProxyType({})
