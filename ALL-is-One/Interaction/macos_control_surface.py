"""Truthful, read-only macOS control surface derived from Core facts.

The surface tells Dashboard and voice clients which operations exist, whether
their Platform capability is currently available, and whether the operation
is already reachable through the Dashboard action-review route.  It grants no
authority and contains no executable handle.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from Core.core import Core


@dataclass(frozen=True, slots=True)
class _OperationPresentation:
    label_hu: str
    group: str
    capability: str


_PRESENTATION: Mapping[str, _OperationPresentation] = {
    "macos.finder.reveal": _OperationPresentation("Megmutatás a Finderben", "alkalmazások_és_ablakok", "filesystem"),
    "macos.application.open": _OperationPresentation("Alkalmazás megnyitása", "alkalmazások_és_ablakok", "applications"),
    "macos.document.open": _OperationPresentation("Dokumentum megnyitása", "alkalmazások_és_ablakok", "filesystem"),
    "macos.application.quit": _OperationPresentation("Alkalmazás szabályos bezárása", "alkalmazások_és_ablakok", "applications"),
    "macos.window.minimize": _OperationPresentation("Aktív ablak minimalizálása", "alkalmazások_és_ablakok", "window_management"),
    "macos.window.restore": _OperationPresentation("Ablak visszaállítása", "alkalmazások_és_ablakok", "window_management"),
    "macos.window.set_bounds": _OperationPresentation("Ablak áthelyezése és méretezése", "alkalmazások_és_ablakok", "window_management"),
    "macos.window.enter_fullscreen": _OperationPresentation("Teljes képernyő bekapcsolása", "alkalmazások_és_ablakok", "window_management"),
    "macos.window.exit_fullscreen": _OperationPresentation("Teljes képernyő kikapcsolása", "alkalmazások_és_ablakok", "window_management"),
    "macos.files.trash": _OperationPresentation("Áthelyezés a Kukába", "fájlok_és_mappák", "filesystem"),
    "macos.files.restore_from_trash": _OperationPresentation("Visszaállítás a Kukából", "fájlok_és_mappák", "filesystem"),
    "macos.files.create_file": _OperationPresentation("Üres fájl létrehozása", "fájlok_és_mappák", "filesystem"),
    "macos.files.create_text_file": _OperationPresentation("Szövegfájl létrehozása", "fájlok_és_mappák", "filesystem"),
    "macos.files.create_folder": _OperationPresentation("Mappa létrehozása", "fájlok_és_mappák", "filesystem"),
    "macos.files.move": _OperationPresentation("Fájl vagy mappa áthelyezése", "fájlok_és_mappák", "filesystem"),
    "macos.files.copy_file": _OperationPresentation("Fájl másolása", "fájlok_és_mappák", "filesystem"),
    "macos.files.copy_folder": _OperationPresentation("Mappa másolása", "fájlok_és_mappák", "filesystem"),
    "macos.files.present_picker": _OperationPresentation("Fájl vagy mappa kiválasztása", "fájlok_és_mappák", "filesystem"),
    "macos.files.replace_text": _OperationPresentation("Szövegfájl ellenőrzött módosítása", "fájlok_és_mappák", "filesystem"),
    "macos.clipboard.read_text": _OperationPresentation("Vágólap szövegének olvasása", "vágólap_és_adatok", "clipboard"),
    "macos.clipboard.write_text": _OperationPresentation("Szöveg másolása a vágólapra", "vágólap_és_adatok", "clipboard"),
    "macos.calendar.read_events": _OperationPresentation("Naptáresemények lekérdezése", "személyes_szolgáltatások", "calendar"),
    "macos.calendar.create_event": _OperationPresentation("Naptáresemény létrehozása", "személyes_szolgáltatások", "calendar"),
    "macos.shortcuts.list": _OperationPresentation("Parancsok listázása", "automatizálás", "developer_tools"),
    "macos.shortcuts.run": _OperationPresentation("Parancs futtatása", "automatizálás", "developer_tools"),
    "macos.speech.preview_voice": _OperationPresentation("Rendszerhang kipróbálása", "hang_és_beszéd", "speech_output"),
    "macos.speech.request_input_access": _OperationPresentation("Hangbemeneti engedély előkészítése", "hang_és_beszéd", "speech_input_permission"),
    "macos.speech.transcribe_once": _OperationPresentation("Egyszeri diktálás", "hang_és_beszéd", "speech_input"),
}

_DASHBOARD_ACTION_REVIEW = frozenset({
    "macos.finder.reveal",
    "macos.application.open",
    "macos.document.open",
    "macos.application.quit",
    "macos.window.minimize",
    "macos.window.restore",
    "macos.window.set_bounds",
    "macos.window.enter_fullscreen",
    "macos.window.exit_fullscreen",
    "macos.clipboard.read_text",
    "macos.clipboard.write_text",
    "macos.calendar.read_events",
    "macos.calendar.create_event",
    "macos.files.trash",
    "macos.files.restore_from_trash",
    "macos.files.create_file",
    "macos.files.create_text_file",
    "macos.files.create_folder",
    "macos.files.move",
    "macos.files.copy_file",
    "macos.files.copy_folder",
    "macos.files.replace_text",
    "macos.files.present_picker",
})

_REQUIRED_FILE_MANAGEMENT_ACTIONS = frozenset({
    "macos.files.trash",
    "macos.files.restore_from_trash",
    "macos.files.create_file",
    "macos.files.create_text_file",
    "macos.files.create_folder",
    "macos.files.move",
    "macos.files.copy_file",
    "macos.files.copy_folder",
    "macos.files.present_picker",
    "macos.files.replace_text",
})


class MacOSControlSurface:
    """Build one deterministic client-facing view from current Core state."""

    schema_version = "macos_control_surface.v1"

    def describe(self, core: Core) -> dict[str, object]:
        integrations = core.describe_integrations(platform="macos")
        operations: list[dict[str, object]] = []
        for integration in integrations:
            integration_id = str(integration["integration_id"])
            for action_id in integration["operation_ids"]:
                presentation = _PRESENTATION.get(str(action_id))
                if presentation is None:
                    continue
                capability = core.runtime.capabilities.get(presentation.capability)
                platform_ready = capability is not None and capability.available
                dashboard_state = (
                    "action_review_ready"
                    if action_id in _DASHBOARD_ACTION_REVIEW
                    else "core_only"
                )
                operations.append({
                    "action_id": action_id,
                    "label": presentation.label_hu,
                    "group": presentation.group,
                    "integration_id": integration_id,
                    "capability": presentation.capability,
                    "platform_ready": platform_ready,
                    "dashboard_state": dashboard_state,
                    "personal_acceptance": "required",
                    "executable_from_catalog": False,
                })
        operations.sort(key=lambda item: str(item["action_id"]))
        file_operations = tuple(
            item for item in operations
            if item["action_id"] in _REQUIRED_FILE_MANAGEMENT_ACTIONS
        )
        declared_file_actions = frozenset(
            str(item["action_id"]) for item in file_operations
        )
        missing_file_actions = tuple(sorted(
            _REQUIRED_FILE_MANAGEMENT_ACTIONS - declared_file_actions
        ))
        file_platform_ready = all(
            bool(item["platform_ready"]) for item in file_operations
        ) and not missing_file_actions
        file_review_ready = all(
            item["dashboard_state"] == "action_review_ready"
            for item in file_operations
        ) and not missing_file_actions
        return {
            "schema_version": self.schema_version,
            "platform": "macOS",
            "language": "hu",
            "operations": tuple(operations),
            "summary": {
                "declared": len(operations),
                "platform_ready": sum(bool(item["platform_ready"]) for item in operations),
                "dashboard_action_review_ready": sum(
                    item["dashboard_state"] == "action_review_ready" for item in operations
                ),
                "core_only": sum(item["dashboard_state"] == "core_only" for item in operations),
            },
            "file_management": {
                "required": len(_REQUIRED_FILE_MANAGEMENT_ACTIONS),
                "declared": len(file_operations),
                "platform_ready": sum(
                    bool(item["platform_ready"]) for item in file_operations
                ),
                "dashboard_action_review_ready": sum(
                    item["dashboard_state"] == "action_review_ready"
                    for item in file_operations
                ),
                "missing_action_ids": missing_file_actions,
                "technical_chain_ready": file_platform_ready and file_review_ready,
                "personal_acceptance": "required",
                "permanent_deletion_included": False,
            },
            "human_message": (
                "A lista a Core által deklarált macOS-műveleteket mutatja. "
                "A katalógus önmagában nem hajt végre műveletet és nem ad jogosultságot."
            ),
        }
