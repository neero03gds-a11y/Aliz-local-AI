"""Bounded non-executable option generation for COGNITION 20.42."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class OptionKind(StrEnum):
    CANDIDATE = "candidate"
    CLARIFY = "clarify"
    DEFER = "defer"
    NO_ACTION = "no_action"


@dataclass(frozen=True, slots=True)
class CognitiveOption:
    option_id: str
    kind: OptionKind
    description_key: str
    supporting_references: tuple[str, ...]
    risk_references: tuple[str, ...]
    reversible: bool
    requires_policy_review: bool

    def __post_init__(self) -> None:
        if not self.option_id.strip() or not self.description_key.strip():
            raise ValueError("Cognitive options require identity and description key.")
        if len(set(self.supporting_references)) != len(self.supporting_references):
            raise ValueError("Option supporting references must be unique.")
        if len(set(self.risk_references)) != len(self.risk_references):
            raise ValueError("Option risk references must be unique.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "option_id": self.option_id,
                "kind": self.kind.value,
                "support_count": len(self.supporting_references),
                "risk_count": len(self.risk_references),
                "reversible": self.reversible,
                "requires_policy_review": self.requires_policy_review,
                "contains_operation": False,
                "execution_enabled": False,
            }
        )


class OptionGenerationService:
    MAX_OPTIONS = 8

    def build(self, candidates: Iterable[CognitiveOption]) -> tuple[CognitiveOption, ...]:
        values = tuple(candidates)
        if len(values) >= self.MAX_OPTIONS:
            raise ValueError("At most seven supplied options are allowed before NO_ACTION.")
        ids = tuple(item.option_id for item in values)
        if len(set(ids)) != len(ids):
            raise ValueError("Cognitive option identifiers must be unique.")
        if any(item.kind is OptionKind.NO_ACTION for item in values):
            raise ValueError("NO_ACTION is reserved and added by the Core service.")
        no_action = CognitiveOption(
            "core:no-action",
            OptionKind.NO_ACTION,
            "option.no_action",
            (),
            (),
            True,
            False,
        )
        return tuple(sorted(values, key=lambda item: item.option_id)) + (no_action,)
