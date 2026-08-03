"""Core-validated, non-executable control contract for ALL-is-One surfaces.

The contract lets any local Interaction channel request the same bounded UI
change without receiving a browser, window-system or platform handle.  A
validated instruction is still only a Presentation instruction; it cannot
perform a system operation or grant authority to the requesting channel.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class SelfInterfaceChannel(StrEnum):
    WRITE = "write"
    DICTATE = "dictate"
    CONVERSATION = "conversation"
    WIDGET = "widget"
    DASHBOARD = "dashboard"


class SelfInterfaceControlStatus(StrEnum):
    READY = "ready"
    CONFIRMATION_REQUIRED = "confirmation_required"


_SURFACES = frozenset({"dashboard", "widget", "static", "orbital"})
_WINDOWS = frozenset(
    {
        "overview",
        "conversation",
        "tasks",
        "approvals",
        "system",
        "security",
        "knowledge",
        "providers",
        "capabilities",
        "integrations",
        "platform",
        "monitors",
        "activity",
        "owner",
        "settings",
    }
)
_TARGETS_BY_INTENT = MappingProxyType(
    {
        "navigation.surface.open": _SURFACES,
        "window.open": _WINDOWS,
        "window.close": _WINDOWS,
        "window.minimize": _WINDOWS,
        "window.restore": _WINDOWS,
        "layout.restore": frozenset({"workspace"}),
        "layout.reset": frozenset({"workspace"}),
        "communication.mode.write": frozenset({"communication"}),
        "communication.mode.dictate": frozenset({"communication"}),
        "communication.mode.conversation": frozenset({"communication"}),
    }
)


@dataclass(frozen=True, slots=True)
class SelfInterfaceControlInstruction:
    intent_name: str
    target: str
    source_channel: SelfInterfaceChannel
    status: SelfInterfaceControlStatus
    human_message: str

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": "self_interface_control.v1",
                "intent_name": self.intent_name,
                "target": self.target,
                "source_channel": self.source_channel.value,
                "status": self.status.value,
                "human_message": self.human_message,
                "presentation_only": True,
                "grants_authority": False,
            }
        )


class SelfInterfaceControlService:
    """Validate a small UI command without executing it."""

    @property
    def supported_intents(self) -> frozenset[str]:
        return frozenset(_TARGETS_BY_INTENT)

    def validate(
        self,
        intent_name: str,
        target: str,
        *,
        source_channel: str,
    ) -> SelfInterfaceControlInstruction:
        normalized_name = intent_name.strip()
        normalized_target = target.strip().casefold()
        if normalized_name not in _TARGETS_BY_INTENT:
            raise ValueError("Unsupported self-interface control intent.")
        if normalized_target not in _TARGETS_BY_INTENT[normalized_name]:
            raise ValueError("Unsupported self-interface control target.")
        try:
            channel = SelfInterfaceChannel(source_channel.strip().casefold())
        except ValueError as error:
            raise ValueError("Unsupported self-interface source channel.") from error

        confirmation = normalized_name == "layout.reset"
        status = (
            SelfInterfaceControlStatus.CONFIRMATION_REQUIRED
            if confirmation
            else SelfInterfaceControlStatus.READY
        )
        message = self._message(normalized_name, normalized_target, confirmation)
        return SelfInterfaceControlInstruction(
            normalized_name, normalized_target, channel, status, message
        )

    @staticmethod
    def _message(intent_name: str, target: str, confirmation: bool) -> str:
        if confirmation:
            return "Az elrendezés alaphelyzetbe állítása külön megerősítést igényel."
        if intent_name == "navigation.surface.open":
            return f"A(z) {target} felület megnyitási utasítása ellenőrzött."
        if intent_name.startswith("window."):
            return f"A(z) {target} ablak {intent_name.removeprefix('window.')} utasítása ellenőrzött."
        if intent_name.startswith("communication.mode."):
            return "A kommunikációs mód váltási utasítása ellenőrzött."
        return "A helyi felületi utasítás ellenőrzött."
