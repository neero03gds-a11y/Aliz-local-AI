"""Core-owned registry of declared technical Integrations.

The catalog describes existing, static Integration boundaries.  It neither
loads code, executes an operation nor grants permission; those remain the
Core contract, Policy, approval and Integration responsibilities respectively.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


@dataclass(frozen=True, slots=True)
class IntegrationDescriptor:
    """A truthful, non-executable declaration of one technical boundary."""

    integration_id: str
    platform: str
    label: str
    operation_ids: tuple[str, ...]
    visible_execution: bool = True

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.integration_id, self.platform, self.label)):
            raise ValueError("Integration descriptors require non-blank identity, platform and label.")
        if not self.operation_ids or any(not operation.strip() for operation in self.operation_ids):
            raise ValueError("Integration descriptors require at least one non-blank operation id.")
        if len(set(self.operation_ids)) != len(self.operation_ids):
            raise ValueError("Integration descriptors cannot repeat operation ids.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "integration_id": self.integration_id,
                "platform": self.platform,
                "label": self.label,
                "operation_ids": self.operation_ids,
                "visible_execution": self.visible_execution,
            }
        )


class IntegrationCatalog:
    """Expose only registered Integration facts to Core and Interaction."""

    def __init__(self, descriptors: tuple[IntegrationDescriptor, ...] | None = None) -> None:
        registered = descriptors or self.default_descriptors()
        self._by_id = {descriptor.integration_id: descriptor for descriptor in registered}
        if len(self._by_id) != len(registered):
            raise ValueError("Integration identifiers must be unique.")

    def all(self, *, platform: str | None = None) -> tuple[IntegrationDescriptor, ...]:
        if platform is None:
            return tuple(self._by_id.values())
        normalized = platform.casefold().strip()
        return tuple(
            descriptor
            for descriptor in self._by_id.values()
            if descriptor.platform.casefold() == normalized
        )

    def supports(self, integration_id: str, operation_id: str) -> bool:
        descriptor = self._by_id.get(integration_id)
        return descriptor is not None and operation_id in descriptor.operation_ids

    @staticmethod
    def default_descriptors() -> tuple[IntegrationDescriptor, ...]:
        return (
            IntegrationDescriptor(
                "macos.visual_use",
                "macOS",
                "macOS Finder és alkalmazásmegnyitás",
                (
                    "macos.finder.reveal",
                    "macos.application.open",
                    "macos.document.open",
                ),
            ),
            IntegrationDescriptor(
                "macos.window_management",
                "macOS",
                "macOS pontos ablakállapot- és geometriakezelés",
                (
                    "macos.window.minimize",
                    "macos.window.restore",
                    "macos.window.set_bounds",
                    "macos.window.enter_fullscreen",
                    "macos.window.exit_fullscreen",
                ),
            ),
            IntegrationDescriptor(
                "macos.application_lifecycle",
                "macOS",
                "macOS pontos alkalmazásbezárás natív mentési párbeszéddel",
                ("macos.application.quit",),
            ),
            IntegrationDescriptor(
                "macos.file_disposition",
                "macOS",
                "macOS visszaállítható fájleltávolítás",
                (
                    "macos.files.trash",
                    "macos.files.restore_from_trash",
                ),
            ),
            IntegrationDescriptor(
                "macos.file_creation",
                "macOS",
                "macOS üres fájl- és mappalétrehozás",
                (
                    "macos.files.create_file",
                    "macos.files.create_text_file",
                    "macos.files.create_folder",
                ),
            ),
            IntegrationDescriptor(
                "macos.file_movement",
                "macOS",
                "macOS felülírásmentes fájl- és mappamozgatás",
                ("macos.files.move",),
            ),
            IntegrationDescriptor(
                "macos.file_copying",
                "macOS",
                "macOS ellenőrzött, felülírásmentes fájl- és mappamásolás",
                ("macos.files.copy_file", "macos.files.copy_folder"),
            ),
            IntegrationDescriptor(
                "macos.file_picker",
                "macOS",
                "Explicit natív fájl- és mappaválasztó átmeneti eredménnyel",
                ("macos.files.present_picker",),
            ),
            IntegrationDescriptor(
                "macos.file_editing",
                "macOS",
                "macOS helyreállítható szövegfájl-módosítás",
                ("macos.files.replace_text",),
            ),
            IntegrationDescriptor(
                "macos.clipboard_read",
                "macOS",
                "Egyszeri, korlátozott szöveges vágólapolvasás payload-audit nélkül",
                ("macos.clipboard.read_text",),
            ),
            IntegrationDescriptor(
                "macos.clipboard_write",
                "macOS",
                "Egyszeri, korlátozott szöveges vágólapírás payload-audit nélkül",
                ("macos.clipboard.write_text",),
            ),
            IntegrationDescriptor(
                "macos.calendar_read",
                "macOS",
                "Időintervallumhoz kötött, átmeneti naptáresemény-lekérdezés",
                ("macos.calendar.read_events",),
            ),
            IntegrationDescriptor(
                "macos.calendar_write",
                "macOS",
                "Egyszeri, jóváhagyott natív naptáresemény-életciklus",
                (
                    "macos.calendar.create_event",
                    "macos.calendar.update_event",
                    "macos.calendar.delete_event",
                ),
            ),
            IntegrationDescriptor(
                "macos.shortcuts_catalog",
                "macOS",
                "macOS Shortcuts katalógus (csak olvasás)",
                ("macos.shortcuts.list",),
                visible_execution=False,
            ),
            IntegrationDescriptor(
                "macos.shortcuts_execution",
                "macOS",
                "macOS Shortcut futtatás (külön, egyszer használható jóváhagyással)",
                ("macos.shortcuts.run",),
            ),
            IntegrationDescriptor(
                "macos.speech_preview",
                "macOS",
                "macOS beszédhang-minta (csak helyi, jóváhagyott előnézet)",
                ("macos.speech.preview_voice",),
            ),
            IntegrationDescriptor(
                "macos.speech_input_permission",
                "macOS",
                "macOS mikrofon- és beszédfelismerési engedély (külön, látható jóváhagyással)",
                ("macos.speech.request_input_access",),
            ),
            IntegrationDescriptor(
                "macos.speech_transcription",
                "macOS",
                "macOS egyszeri hangbevitel és szöveges átirat (külön, látható jóváhagyással)",
                ("macos.speech.transcribe_once",),
            ),
            IntegrationDescriptor(
                "windows.visual_use",
                "Windows",
                "Windows Explorer és alkalmazásmegnyitás",
                (
                    "windows.explorer.reveal",
                    "windows.application.open",
                    "windows.document.open",
                ),
            ),
            IntegrationDescriptor(
                "windows.file_creation",
                "Windows",
                "Windows üres fájl-, szövegfájl- és mappalétrehozás",
                (
                    "windows.files.create_file",
                    "windows.files.create_text_file",
                    "windows.files.create_folder",
                ),
            ),
            IntegrationDescriptor(
                "windows.file_copying",
                "Windows",
                "Windows ellenőrzött, felülírásmentes fájlmásolás",
                ("windows.files.copy_file",),
            ),
            IntegrationDescriptor(
                "windows.file_movement", "Windows",
                "Windows ellenőrzött, felülírásmentes fájl- és mappamozgatás",
                ("windows.files.move",),
            ),
            IntegrationDescriptor(
                "windows.file_editing", "Windows",
                "Windows helyreállítható UTF-8 szövegfájl-módosítás",
                ("windows.files.replace_text",),
            ),
            IntegrationDescriptor(
                "windows.file_disposition", "Windows",
                "Windows Recycle Bin és evidence-alapú visszaállítás",
                ("windows.files.recycle", "windows.files.restore_from_recycle_bin"),
            ),
            IntegrationDescriptor(
                "linux.visual_use",
                "Linux",
                "Linux fájlkezelő és alkalmazásmegnyitás",
                (
                    "linux.file_manager.reveal",
                    "linux.application.open",
                    "linux.document.open",
                ),
            ),
            IntegrationDescriptor(
                "linux.window_management", "Linux", "Linux X11 exact-window kezelés",
                ("linux.window.minimize",),
            ),
            IntegrationDescriptor(
                "linux.clipboard_write", "Linux", "Linux egyszeri UTF-8 vágólapírás",
                ("linux.clipboard.write_text",),
            ),
            IntegrationDescriptor(
                "linux.notification_delivery", "Linux", "Linux helyi desktop-értesítés",
                ("linux.notification.deliver",),
            ),
            IntegrationDescriptor(
                "linux.safe_file_operations", "Linux",
                "Linux home-határos, no-clobber és helyreállítható fájlműveletek",
                (
                    "linux.files.create_file", "linux.files.create_text_file",
                    "linux.files.create_folder", "linux.files.copy", "linux.files.move",
                    "linux.files.replace_text", "linux.files.trash",
                    "linux.files.restore_from_trash",
                ),
            ),
        )
