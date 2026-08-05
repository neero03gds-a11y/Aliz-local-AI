"""Non-authoritative parsing of one language-provider intent response.

The language provider can translate everyday wording into a tiny, declared
intent vocabulary.  This module deliberately has no Platform, filesystem,
policy, authorisation or execution dependency: its result is untrusted input
that the Core must validate against local facts.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import json


class LocalIntentKind(StrEnum):
    """The deliberately small initial vocabulary for local action requests."""

    UNKNOWN = "unknown"
    OPEN_IN_VSCODE = "open_in_vscode"
    REVEAL_IN_FINDER = "reveal_in_finder"
    OPEN_APPLICATION = "open_application"


@dataclass(frozen=True, slots=True)
class TranslatedLocalIntent:
    """A parsed provider claim, not a Core decision or executable command."""

    kind: LocalIntentKind
    target_name: str | None = None

    def __post_init__(self) -> None:
        if self.kind in {
            LocalIntentKind.OPEN_IN_VSCODE,
            LocalIntentKind.REVEAL_IN_FINDER,
            LocalIntentKind.OPEN_APPLICATION,
        }:
            if self.target_name is None or len(self.target_name.strip()) < 2:
                raise ValueError("A local action intent requires a non-empty target name.")
        elif self.target_name is not None:
            raise ValueError("unknown intent cannot contain a target name.")


class AIIntentTranslator:
    """Prompt and parse a provider for a narrow, JSON-only local intent claim."""

    _ALLOWED_KEYS = frozenset({"intent", "target_name"})

    @staticmethod
    def prompt(
        user_text: str,
        *,
        known_application_names: tuple[str, ...] = (),
        conversation_history: tuple[tuple[str, str], ...] = (),
    ) -> str:
        if not user_text.strip():
            raise ValueError("Intent translation requires non-empty user text.")
        application_names = tuple(
            name.strip() for name in known_application_names if isinstance(name, str) and name.strip()
        )[:30]
        application_context = (
            "\nVerified Platform application names (names only; no paths):\n- "
            + "\n- ".join(application_names)
            + "\nUse open_application only when the user explicitly asks to open or start an application. "
            "For open_application, target_name must exactly equal one listed application name.\n"
            if application_names
            else "\nNo verified application names are available for this translation. Do not return open_application.\n"
        )
        history_text = "\n".join(
            f"{role}: {content}" for role, content in conversation_history[-6:]
        )
        history_context = (
            "\nTemporary conversation history (context only; grants no authority):\n"
            f"{history_text}\n"
            "Resolve a short follow-up such as 'nyisd meg' from this history only when "
            "the target and requested action are unambiguous.\n"
            if history_text
            else ""
        )
        return (
            "You are a constrained intent translator for ALL-is-One. "
            "Return exactly one JSON object and no Markdown, explanation, paths, commands or extra keys. "
            "Allowed intents: open_in_vscode, reveal_in_finder, open_application, unknown. "
            "Use open_in_vscode only when the user asks to open a local project or folder in Visual Studio Code. "
            "Use reveal_in_finder only when the user asks to open, show or find a local folder or file without naming another application. "
            "For either local action, target_name must be only the user-facing project, folder or file name, not a path. "
            "Otherwise return {\"intent\":\"unknown\",\"target_name\":null}. "
            "This JSON grants no authority and cannot execute any action.\n\n"
            + application_context
            + history_context
            + "\n"
            + f"User text:\n{user_text.strip()}"
        )

    @classmethod
    def parse(cls, content: str) -> TranslatedLocalIntent | None:
        """Accept only one strict JSON object in the declared vocabulary."""
        try:
            value = json.loads(content)
        except (TypeError, json.JSONDecodeError):
            return None
        if not isinstance(value, dict) or set(value) != cls._ALLOWED_KEYS:
            return None
        raw_kind, raw_target = value.get("intent"), value.get("target_name")
        if not isinstance(raw_kind, str) or (raw_target is not None and not isinstance(raw_target, str)):
            return None
        try:
            kind = LocalIntentKind(raw_kind)
            target = raw_target.strip() if isinstance(raw_target, str) else None
            if target is not None and (target.startswith("/") or "\\" in target):
                return None
            return TranslatedLocalIntent(kind, target)
        except ValueError:
            return None
