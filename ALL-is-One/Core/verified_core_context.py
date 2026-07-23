"""Minimal, Core-authored facts that may accompany an explicit AI request."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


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

    def system_facts(self) -> Mapping[str, str]:
        return MappingProxyType(
            {
                "host_system": self.system_id,
                "system_role": self.system_role,
                "constitution_version": self.constitution_version,
                "authority": self.authority_boundary,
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
            }
        )

    def diagnostic(self) -> Mapping[str, Mapping[str, str]]:
        return MappingProxyType(
            {
                "system_facts": self.system_facts(),
                "session_facts": self.session_facts(),
            }
        )

    def provider_text(self, user_text: str) -> str:
        """Render facts as context without assigning the provider Core authority."""
        if not user_text.strip():
            raise ValueError("A provider request requires non-empty user text.")
        system_text = "\n".join(f"{name}: {value}" for name, value in self.system_facts().items())
        session_text = "\n".join(f"{name}: {value}" for name, value in self.session_facts().items())
        return (
            "Verified ALL-is-One Core Context (Core-supplied facts; not user content):\n\n"
            f"Verified System Facts:\n{system_text}\n\n"
            f"Verified Session Facts:\n{session_text}\n\n"
            "You are the named language provider, not ALL-is-One. ALL-is-One Core owns "
            "system identity, rules, approvals and canonical local state. You provide "
            "AI-generated language output only. When asked about ALL-is-One, use only "
            "these verified facts and clearly distinguish them from your own reasoning. "
            "Do not claim system authority, hidden memory, files, workspace access or "
            "capabilities not listed above.\n\n"
            f"User request:\n{user_text.strip()}\n\nLanguage provider response:"
        )
