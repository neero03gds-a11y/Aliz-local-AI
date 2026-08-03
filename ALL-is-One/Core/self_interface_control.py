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
from uuid import uuid4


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
    instruction_id: str
    intent_name: str
    target: str
    source_channel: SelfInterfaceChannel
    status: SelfInterfaceControlStatus
    human_message: str

    def __post_init__(self) -> None:
        if not self.instruction_id.strip():
            raise ValueError("Self-interface instructions require an identity.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": "self_interface_control.v1",
                "instruction_id": self.instruction_id,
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
        instruction_id: str | None = None,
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
            (instruction_id or str(uuid4())).strip(),
            normalized_name,
            normalized_target,
            channel,
            status,
            message,
        )

    def confirm(
        self, instruction: SelfInterfaceControlInstruction
    ) -> SelfInterfaceControlInstruction:
        """Turn one review-required UI instruction into an executable UI instruction.

        This confirms only the exact Presentation instruction.  It does not
        approve a Core operation, platform action or system permission.
        """
        if instruction.status is not SelfInterfaceControlStatus.CONFIRMATION_REQUIRED:
            raise ValueError("Only a pending self-interface confirmation may be confirmed.")
        return SelfInterfaceControlInstruction(
            instruction.instruction_id,
            instruction.intent_name,
            instruction.target,
            instruction.source_channel,
            SelfInterfaceControlStatus.READY,
            "A felületi utasítás megerősítve; a Presentation alkalmazhatja.",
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
