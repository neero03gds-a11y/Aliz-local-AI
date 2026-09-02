from __future__ import annotations

from types import SimpleNamespace

from Core.capability_registry import Capability, CapabilityRegistry
from Core.integration_catalog import IntegrationCatalog
from Interaction.macos_control_surface import MacOSControlSurface


class FakeCore:
    def __init__(self) -> None:
        self.runtime = SimpleNamespace(capabilities=CapabilityRegistry({
            "filesystem": Capability("filesystem", True, {}),
            "applications": Capability("applications", True, {}),
            "window_management": Capability("window_management", False, {}),
            "clipboard": Capability("clipboard", True, {}),
            "calendar": Capability("calendar", False, {}),
            "developer_tools": Capability("developer_tools", True, {}),
            "speech_output": Capability("speech_output", True, {}),
            "speech_input_permission": Capability("speech_input_permission", True, {}),
            "speech_input": Capability("speech_input", False, {}),
        }))
        self._integrations = IntegrationCatalog()

    def describe_integrations(self, *, platform: str | None = None):
        return tuple(dict(item.describe()) for item in self._integrations.all(platform=platform))


def test_macos_control_surface_is_deterministic_truthful_and_non_executable() -> None:
    surface = MacOSControlSurface().describe(FakeCore())

    assert surface["schema_version"] == "macos_control_surface.v1"
    assert surface["language"] == "hu"
    operations = surface["operations"]
    assert [item["action_id"] for item in operations] == sorted(item["action_id"] for item in operations)
    assert surface["summary"] == {
        "declared": 28,
        "platform_ready": 20,
        "dashboard_action_review_ready": 23,
        "core_only": 5,
    }
    assert surface["file_management"] == {
        "required": 10,
        "declared": 10,
        "platform_ready": 10,
        "dashboard_action_review_ready": 10,
        "missing_action_ids": (),
        "technical_chain_ready": True,
        "personal_acceptance": "required",
        "permanent_deletion_included": False,
    }
    by_id = {item["action_id"]: item for item in operations}
    assert by_id["macos.finder.reveal"]["dashboard_state"] == "action_review_ready"
    assert by_id["macos.window.minimize"]["platform_ready"] is False
    assert by_id["macos.calendar.read_events"]["platform_ready"] is False
    assert all(item["personal_acceptance"] == "required" for item in operations)
    assert not any(item["executable_from_catalog"] for item in operations)


def test_macos_file_management_readiness_fails_closed_when_filesystem_is_unavailable() -> None:
    core = FakeCore()
    core.runtime.capabilities = CapabilityRegistry({
        "filesystem": Capability("filesystem", False, {}),
    })

    surface = MacOSControlSurface().describe(core)

    assert surface["file_management"]["declared"] == 10
    assert surface["file_management"]["platform_ready"] == 0
    assert surface["file_management"]["technical_chain_ready"] is False
    assert surface["file_management"]["personal_acceptance"] == "required"
