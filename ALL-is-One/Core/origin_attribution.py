"""Human, AI and system origin attribution for cognition inputs.

Origin attribution preserves who or what supplied a statement without
turning that origin into authority.  It contains references only, not voice
samples, credentials, prompts or provider response payloads.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType


class CognitionOriginKind(StrEnum):
    HUMAN = "human"
    AI = "ai"
    SYSTEM = "system"


@dataclass(frozen=True, slots=True)
class HumanOrigin:
    identity_id: str

    def __post_init__(self) -> None:
        if not self.identity_id.strip():
            raise ValueError("Human origin requires an identity reference.")

    @property
    def kind(self) -> CognitionOriginKind:
        return CognitionOriginKind.HUMAN


@dataclass(frozen=True, slots=True)
class AIOrigin:
    provider_id: str
    model_id: str
    model_version: str

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.provider_id, self.model_id, self.model_version)):
            raise ValueError("AI origin requires provider, model and model version.")

    @property
    def kind(self) -> CognitionOriginKind:
        return CognitionOriginKind.AI


@dataclass(frozen=True, slots=True)
class SystemOrigin:
    component_id: str
    component_version: str

    def __post_init__(self) -> None:
        if not self.component_id.strip() or not self.component_version.strip():
            raise ValueError("System origin requires component and version.")

    @property
    def kind(self) -> CognitionOriginKind:
        return CognitionOriginKind.SYSTEM


CognitionOrigin = HumanOrigin | AIOrigin | SystemOrigin


@dataclass(frozen=True, slots=True)
class StatementOriginAttribution:
    statement_id: str
    origin: CognitionOrigin
    attributed_at: datetime

    def __post_init__(self) -> None:
        if not self.statement_id.strip():
            raise ValueError("Origin attribution requires a statement id.")
        if self.attributed_at.tzinfo is None:
            raise ValueError("Origin attribution time must be timezone-aware.")

    def diagnostic(self) -> Mapping[str, object]:
        details: dict[str, object] = {
            "statement_id": self.statement_id,
            "origin_kind": self.origin.kind.value,
            "attributed_at": self.attributed_at.isoformat(),
        }
        if isinstance(self.origin, HumanOrigin):
            details["identity_id"] = self.origin.identity_id
        elif isinstance(self.origin, AIOrigin):
            details.update(
                {
                    "provider_id": self.origin.provider_id,
                    "model_id": self.origin.model_id,
                    "model_version": self.origin.model_version,
                }
            )
        else:
            details.update(
                {
                    "component_id": self.origin.component_id,
                    "component_version": self.origin.component_version,
                }
            )
        return MappingProxyType(details)


@dataclass(frozen=True, slots=True)
class OriginProfile:
    attributions: tuple[StatementOriginAttribution, ...]

    def __post_init__(self) -> None:
        if not self.attributions:
            raise ValueError("An origin profile requires at least one attribution.")
        ids = tuple(item.statement_id for item in self.attributions)
        if len(set(ids)) != len(ids):
            raise ValueError("An origin profile accepts one attribution per statement.")

    @property
    def kinds(self) -> tuple[CognitionOriginKind, ...]:
        return tuple(sorted({item.origin.kind for item in self.attributions}, key=lambda item: item.value))

    @property
    def contains_ai(self) -> bool:
        return CognitionOriginKind.AI in self.kinds

    @property
    def has_independent_non_ai_origin(self) -> bool:
        return any(item.origin.kind in {CognitionOriginKind.HUMAN, CognitionOriginKind.SYSTEM} for item in self.attributions)

    def for_statement(self, statement_id: str) -> StatementOriginAttribution | None:
        return next((item for item in self.attributions if item.statement_id == statement_id), None)

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "statement_count": len(self.attributions),
                "origin_kinds": tuple(kind.value for kind in self.kinds),
                "contains_ai": self.contains_ai,
                "has_independent_non_ai_origin": self.has_independent_non_ai_origin,
            }
        )
