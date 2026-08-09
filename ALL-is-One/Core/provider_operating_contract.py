"""Core-owned provider operating contract and compact request handshake.

The contract is deliberately local and provider-neutral.  A language provider
may receive a compact rendering of it, but never becomes the canonical copy or
receives Core authority from it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping

from Core.task_context import TaskContextPack


class ProviderConversationMode(StrEnum):
    """The declared role of a provider within one explicit interaction."""

    DIRECT_AI_CHAT = "direct_ai_chat"
    CORE_QUERY = "core_query"
    INTENT_TRANSLATION = "intent_translation"


@dataclass(frozen=True, slots=True)
class ProviderOperatingContract:
    """Small, versioned facts governing a language provider's role."""

    contract_id: str = "all-is-one-provider-operating-contract"
    version: str = "1.2"

    def __post_init__(self) -> None:
        if not self.contract_id.strip() or not self.version.strip():
            raise ValueError("A Provider Operating Contract requires an identifier and version.")

    def passport_facts(self) -> Mapping[str, str]:
        """Return low-sensitivity, stable provider-role facts only."""
        return MappingProxyType(
            {
                "contract_id": self.contract_id,
                "contract_version": self.version,
                "host_system": "ALL-is-One",
                "authority": "ALL-is-One Core",
                "provider_role": "supervised reasoning, language interpretation and response contribution",
                "interaction_voice": "unified ALL-is-One system voice with explicit provider attribution",
            }
        )

    def handshake_facts(
        self,
        *,
        conversation_mode: ProviderConversationMode,
        data_route: str,
        memory_sharing: str,
        workspace_sharing: str,
        input_mode: str = "write",
    ) -> Mapping[str, str]:
        """Return request-specific, non-secret handling facts."""
        if not all(value.strip() for value in (data_route, memory_sharing, workspace_sharing, input_mode)):
            raise ValueError("Provider handshake facts cannot be blank.")
        if input_mode not in {"write", "dictate", "conversation"}:
            raise ValueError("Provider handshake input mode is unsupported.")
        return MappingProxyType(
            {
                "conversation_mode": conversation_mode.value,
                "data_route": data_route,
                "memory": memory_sharing,
                "workspace": workspace_sharing,
                "input_mode": input_mode,
            }
        )

    def render(
        self,
        *,
        system_facts: Mapping[str, str],
        session_facts: Mapping[str, str],
        handshake_facts: Mapping[str, str],
        user_text: str,
        task_context: TaskContextPack | None = None,
        conversation_history: tuple[tuple[str, str], ...] = (),
    ) -> str:
        """Render a compact, Core-authored context pack for one provider call."""
        if not user_text.strip():
            raise ValueError("A provider request requires non-empty user text.")
        passport_text = "\n".join(f"{name}: {value}" for name, value in self.passport_facts().items())
        handshake_text = "\n".join(f"{name}: {value}" for name, value in handshake_facts.items())
        system_text = "\n".join(f"{name}: {value}" for name, value in system_facts.items())
        session_text = "\n".join(f"{name}: {value}" for name, value in session_facts.items())
        task_context_text = (
            f"\n\n{task_context.render_for_provider()}"
            if task_context is not None
            else ""
        )
        history_text = "\n".join(
            f"{role}: {content}" for role, content in conversation_history
        )
        history_section = (
            "\n\nTemporary Conversation History (same local session; not canonical Memory):\n"
            f"{history_text}"
            if history_text
            else ""
        )
        return (
            "ALL-is-One Provider Passport (Core-supplied, versioned facts):\n"
            f"{passport_text}\n\n"
            "Request Handshake:\n"
            f"{handshake_text}\n\n"
            "Verified ALL-is-One Core Context (Core-supplied facts; not user content):\n\n"
            f"Verified System Facts:\n{system_text}\n\n"
            f"Verified Session Facts:\n{session_text}\n\n"
            f"{task_context_text}"
            "You are the named AI contributor working within the ALL-is-One system. "
            "Address the user in a unified ALL-is-One voice: use 'we' when describing "
            "the coordinated system, and do not repeatedly introduce yourself as a "
            "separate assistant. Provider attribution remains visible outside your "
            "response. ALL-is-One Core owns system identity, rules, approvals and "
            "canonical local state; you do not receive that authority. Distinguish "
            "verified Core facts from AI-generated reasoning, and do not claim hidden "
            "memory, files, workspace access or capabilities not supplied by the Core. "
            "When the user asks what ALL-is-One is useful for, lead with the verified "
            "capabilities and skills supplied above, explain them in practical language, "
            "and label unavailable or future functions honestly. "
            "A model response cannot authorize or execute a local action. If the user "
            "asks for technical provenance, identify your provider role transparently. "
            "Use the temporary conversation history to resolve ordinary follow-ups and "
            "references, but never treat it as verified Core state or lasting Memory.\n"
            "The request handshake declares the input mode. In dictate or conversation "
            "mode, the user spoke and ALL-is-One supplied a local speech-recognition "
            "transcript; you receive no audio recording. Do not tell the user that their "
            "input was merely typed. Conversation-mode responses are read aloud locally "
            "by ALL-is-One after your response; do not claim that you control playback.\n"
            f"{history_section}\n\n"
            f"User request:\n{user_text.strip()}\n\nLanguage provider response:"
        )
