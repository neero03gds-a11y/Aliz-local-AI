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
        voice = _mapping(snapshot.get("voice"))
        accessibility = _mapping(snapshot.get("accessibility"))
        clipboard = _mapping(snapshot.get("clipboard"))
        notifications = _mapping(snapshot.get("notifications"))
        productivity = _mapping(snapshot.get("productivity"))
        screen_observation = _mapping(snapshot.get("screen_observation"))
        software = _mapping(snapshot.get("software"))
        ollama = _mapping(ai.get("ollama"))
        application_catalog = _sequence_of_mappings(software.get("application_catalog"))
        tool_catalog = _mapping(software.get("tool_catalog"))
        speech_output = _mapping(voice.get("speech_output"))
        speech_input = _mapping(voice.get("speech_input"))
        speech_input_permission = _mapping(voice.get("speech_input_permission"))
        productivity_services = _sequence_of_mappings(productivity.get("services"))
        calendar = next(
            (service for service in productivity_services if service.get("service_id") == "calendar"),
            MappingProxyType({}),
        )
        available_tools = tuple(
            name for name, details in tool_catalog.items()
            if isinstance(details, Mapping) and details.get("available") is True
        )
        capabilities = {
            "platform": Capability("platform", True, _mapping(snapshot.get("platform"))),
            "filesystem": Capability("filesystem", bool(filesystem.get("home_exists")), filesystem),
            "network": Capability("network", bool(network.get("interfaces")), network),
            "ollama": Capability(
                "ollama", bool(ollama.get("available", ollama.get("command_available"))), ollama
            ),
            "applications": Capability(
                "applications",
                bool(application_catalog),
                {"installed_count": len(application_catalog), "catalog": application_catalog},
            ),
            "window_management": Capability(
                "window_management",
                accessibility.get("process_trusted") is True,
                accessibility,
            ),
            "clipboard": Capability(
                "clipboard",
                clipboard.get("reads_content") is False and "change_count" in clipboard,
                clipboard,
            ),
            "notifications": Capability(
                "notifications",
                notifications.get("framework_available") is True,
                notifications,
            ),
            "calendar": Capability(
                "calendar",
                calendar.get("framework_available") is True
                and calendar.get("application_available") is True
                and calendar.get("authorization_status") in {"authorized", "full_access", "write_only"}
                and productivity.get("reads_content") is False,
                calendar,
            ),
            "screen_observation": Capability(
                "screen_observation",
                screen_observation.get("screen_recording_authorized") is True
                and screen_observation.get("reads_content") is False
                and screen_observation.get("prompt_started") is False,
                screen_observation,
            ),
            "developer_tools": Capability(
                "developer_tools",
                bool(available_tools),
                {"available_tools": available_tools, "catalog": tool_catalog},
            ),
            "speech_output": Capability("speech_output", bool(speech_output.get("available")), speech_output),
            "speech_input": Capability("speech_input", bool(speech_input.get("available")), speech_input),
            "speech_input_permission": Capability(
                "speech_input_permission", bool(speech_input_permission.get("available")), speech_input_permission
            ),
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


def _sequence_of_mappings(value: Any) -> tuple[Mapping[str, Any], ...]:
    if not isinstance(value, (tuple, list)):
        return ()
    return tuple(_mapping(item) for item in value if isinstance(item, Mapping))
