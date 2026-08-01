"""Structured self-queries over evidence-labelled Self Model statements."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.cognition_evidence import CognitionStatement


class SelfQueryKind(StrEnum):
    IDENTITY = "identity"
    CAPABILITIES = "capabilities"
    LIMITATIONS = "limitations"
    COMPONENTS = "components"
    RUNTIME = "runtime"


@dataclass(frozen=True, slots=True)
class SelfQuery:
    kind: SelfQueryKind


class SelfQueryService:
    def select(
        self,
        query: SelfQuery,
        statements: tuple[CognitionStatement, ...],
    ) -> tuple[CognitionStatement, ...]:
        domains = {
            SelfQueryKind.IDENTITY: {"identity"},
            SelfQueryKind.CAPABILITIES: {"capabilities"},
            SelfQueryKind.LIMITATIONS: {"capabilities", "integrity", "runtime_state"},
            SelfQueryKind.COMPONENTS: set(),
            SelfQueryKind.RUNTIME: {"runtime_state", "configuration", "integrity"},
        }[query.kind]
        if query.kind is SelfQueryKind.COMPONENTS:
            selected = tuple(
                item for item in statements if item.metadata.get("domain", "").startswith("skill:")
                or item.metadata.get("domain") in {
                    "engine", "core", "platform", "storage", "security", "ai_provider", "skill_runtime"
                }
            )
        else:
            selected = tuple(item for item in statements if item.metadata.get("domain") in domains)
        if not selected:
            raise ValueError("The requested Self Model domain is unavailable.")
        return selected
