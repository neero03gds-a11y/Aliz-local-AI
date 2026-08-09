"""Minimal, Core-authored facts that may accompany an explicit AI request."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from Core.provider_operating_contract import ProviderConversationMode, ProviderOperatingContract
from Core.task_context import TaskContextPack


@dataclass(frozen=True, slots=True)
class VerifiedCoreContext:
    """Separate durable system identity facts from one request's session facts.

    This object contains no user identity, Memory, Knowledge, State, files,
    workspace content or credentials.  The Core creates it at request time.
    """

    system_id: str
    system_role: str
    constitution_version: str
    authority_boundary: str
    provider_id: str
    model: str
    data_route: str
    memory_sharing: str
    workspace_sharing: str
    interaction_retention: str
    conversation_mode: ProviderConversationMode = ProviderConversationMode.DIRECT_AI_CHAT
    verified_capabilities: tuple[str, ...] = ()
    verified_skills: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if any(
            not value.strip()
            for value in (
                self.system_id,
                self.system_role,
                self.constitution_version,
                self.authority_boundary,
                self.provider_id,
                self.model,
                self.data_route,
                self.memory_sharing,
                self.workspace_sharing,
                self.interaction_retention,
            )
        ):
            raise ValueError("Verified Core Context cannot contain blank facts.")
        if not isinstance(self.conversation_mode, ProviderConversationMode):
            raise ValueError("Verified Core Context requires a declared provider conversation mode.")

    def system_facts(self) -> Mapping[str, str]:
        return MappingProxyType(
            {
                "host_system": self.system_id,
                "system_role": self.system_role,
                "constitution_version": self.constitution_version,
                "authority": self.authority_boundary,
                "system_value": "verified local state, policy-governed actions, skills and supervised AI collaboration in one user-controlled system",
                "verified_capabilities": ", ".join(self.verified_capabilities) or "none_verified",
                "verified_skills": ", ".join(self.verified_skills) or "none_verified",
            }
        )

    def session_facts(self) -> Mapping[str, str]:
        return MappingProxyType(
            {
                "provider": self.provider_id,
                "model": self.model,
                "data_route": self.data_route,
                "memory": self.memory_sharing,
                "workspace": self.workspace_sharing,
                "interaction_retention": self.interaction_retention,
                "conversation_mode": self.conversation_mode.value,
            }
        )

    def diagnostic(self) -> Mapping[str, Mapping[str, str]]:
        contract = ProviderOperatingContract()
        return MappingProxyType(
            {
                "system_facts": self.system_facts(),
                "session_facts": self.session_facts(),
                "provider_operating_contract": contract.passport_facts(),
                "request_handshake": contract.handshake_facts(
                    conversation_mode=self.conversation_mode,
                    data_route=self.data_route,
                    memory_sharing=self.memory_sharing,
                    workspace_sharing=self.workspace_sharing,
                ),
            }
        )

    def provider_text(
        self,
        user_text: str,
        *,
        task_context: TaskContextPack | None = None,
        conversation_history: tuple[tuple[str, str], ...] = (),
        input_mode: str = "write",
    ) -> str:
        """Render facts as context without assigning the provider Core authority."""
        if not user_text.strip():
            raise ValueError("A provider request requires non-empty user text.")
        contract = ProviderOperatingContract()
        return contract.render(
            system_facts=self.system_facts(),
            session_facts=self.session_facts(),
            handshake_facts=contract.handshake_facts(
                conversation_mode=self.conversation_mode,
                data_route=self.data_route,
                memory_sharing=self.memory_sharing,
                workspace_sharing=self.workspace_sharing,
                input_mode=input_mode,
            ),
            user_text=user_text,
            task_context=task_context,
            conversation_history=conversation_history,
        )
