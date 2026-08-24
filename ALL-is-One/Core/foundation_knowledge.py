"""Read-only Foundation Knowledge contracts for KNOWLEDGE 21.0-21.2-A.

Foundation Knowledge is published system knowledge.  It is not Constitution,
Policy, owner configuration, personal memory, provider output or an execution
instruction.  This module validates bounded data and never writes it.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
import json
from pathlib import Path
from types import MappingProxyType


class FoundationKnowledgeDomain(StrEnum):
    SELF_AND_SYSTEM = "self_and_system"
    EPISTEMICS = "epistemics"
    WORLD = "world"
    HUMAN = "human"
    RELATIONSHIPS = "relationships"
    SAFETY = "safety"
    COMPUTING = "computing"
    COMMUNICATION = "communication"


class FoundationEpistemicStatus(StrEnum):
    DEFINITION = "definition"
    CONSTRAINT = "constraint"
    OBSERVATION_RULE = "observation_rule"
    UNCERTAINTY_RULE = "uncertainty_rule"


FORBIDDEN_AUTHORITY_TARGETS = frozenset(
    {
        "constitution",
        "identity_kernel",
        "policy",
        "permission",
        "approval",
        "canonical_memory",
        "execution",
    }
)


@dataclass(frozen=True, slots=True)
class FoundationKnowledgeItem:
    knowledge_id: str
    domain: FoundationKnowledgeDomain
    concept: str
    epistemic_status: FoundationEpistemicStatus
    statement: Mapping[str, str]
    source_reference: str
    confidence: float
    limitations: tuple[str, ...]
    counterexamples: tuple[str, ...]
    authority_targets: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not all(
            value.strip()
            for value in (self.knowledge_id, self.concept, self.source_reference)
        ):
            raise ValueError("Foundation knowledge requires stable identity and source.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Foundation knowledge confidence must be between 0 and 1.")
        if set(self.statement) != {"hu", "en"} or any(
            not isinstance(value, str) or not value.strip()
            for value in self.statement.values()
        ):
            raise ValueError("Foundation knowledge requires non-blank hu/en statements.")
        if not self.limitations:
            raise ValueError("Foundation knowledge requires at least one limitation.")
        if any(not value.strip() for value in (*self.limitations, *self.counterexamples)):
            raise ValueError("Foundation knowledge annotations cannot be blank.")
        if self.authority_targets:
            raise ValueError(
                "Foundation knowledge cannot grant authority: "
                + ", ".join(sorted(self.authority_targets))
            )
        object.__setattr__(self, "statement", MappingProxyType(dict(self.statement)))

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "knowledge_id": self.knowledge_id,
                "domain": self.domain.value,
                "concept": self.concept,
                "epistemic_status": self.epistemic_status.value,
                "confidence": self.confidence,
                "languages": tuple(sorted(self.statement)),
                "limitation_count": len(self.limitations),
                "counterexample_count": len(self.counterexamples),
                "authority_targets": self.authority_targets,
                "source_reference": self.source_reference,
            }
        )


@dataclass(frozen=True, slots=True)
class FoundationKnowledgePack:
    schema: str
    pack_id: str
    version: str
    items: tuple[FoundationKnowledgeItem, ...]

    SCHEMA = "all-is-one.foundation-knowledge.v1"

    def __post_init__(self) -> None:
        if self.schema != self.SCHEMA:
            raise ValueError("Unsupported Foundation Knowledge schema.")
        if not self.pack_id.strip() or not self.version.strip():
            raise ValueError("Foundation Knowledge pack identity is required.")
        if not self.items:
            raise ValueError("Foundation Knowledge packs cannot be empty.")
        ids = tuple(item.knowledge_id for item in self.items)
        if len(set(ids)) != len(ids):
            raise ValueError("Foundation Knowledge identifiers must be unique.")

    @classmethod
    def from_mapping(cls, payload: Mapping[str, object]) -> "FoundationKnowledgePack":
        raw_items = payload.get("items")
        if not isinstance(raw_items, list):
            raise ValueError("Foundation Knowledge items must be a list.")
        items = tuple(_item_from_mapping(item) for item in raw_items)
        return cls(
            schema=_required_string(payload, "schema"),
            pack_id=_required_string(payload, "pack_id"),
            version=_required_string(payload, "version"),
            items=items,
        )

    @classmethod
    def load(cls, path: str | Path) -> "FoundationKnowledgePack":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("Foundation Knowledge root must be an object.")
        return cls.from_mapping(payload)

    def by_domain(
        self, domain: FoundationKnowledgeDomain
    ) -> tuple[FoundationKnowledgeItem, ...]:
        return tuple(item for item in self.items if item.domain is domain)

    def diagnostic(self) -> Mapping[str, object]:
        domains = {domain.value: len(self.by_domain(domain)) for domain in FoundationKnowledgeDomain}
        return MappingProxyType(
            {
                "schema": self.schema,
                "pack_id": self.pack_id,
                "version": self.version,
                "item_count": len(self.items),
                "domains": MappingProxyType(domains),
                "read_only": True,
                "grants_authority": False,
            }
        )


def _item_from_mapping(payload: object) -> FoundationKnowledgeItem:
    if not isinstance(payload, dict):
        raise ValueError("Foundation Knowledge items must be objects.")
    statement = payload.get("statement")
    if not isinstance(statement, dict):
        raise ValueError("Foundation Knowledge statement must be an object.")
    return FoundationKnowledgeItem(
        knowledge_id=_required_string(payload, "knowledge_id"),
        domain=FoundationKnowledgeDomain(_required_string(payload, "domain")),
        concept=_required_string(payload, "concept"),
        epistemic_status=FoundationEpistemicStatus(
            _required_string(payload, "epistemic_status")
        ),
        statement={str(key): str(value) for key, value in statement.items()},
        source_reference=_required_string(payload, "source_reference"),
        confidence=_required_number(payload, "confidence"),
        limitations=_required_strings(payload, "limitations"),
        counterexamples=_optional_strings(payload, "counterexamples"),
        authority_targets=_optional_strings(payload, "authority_targets"),
    )


def _required_string(payload: Mapping[str, object], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Foundation Knowledge field {key} must be a non-blank string.")
    return value


def _required_number(payload: Mapping[str, object], key: str) -> float:
    value = payload.get(key)
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ValueError(f"Foundation Knowledge field {key} must be numeric.")
    return float(value)


def _required_strings(payload: Mapping[str, object], key: str) -> tuple[str, ...]:
    values = _optional_strings(payload, key)
    if not values:
        raise ValueError(f"Foundation Knowledge field {key} cannot be empty.")
    return values


def _optional_strings(payload: Mapping[str, object], key: str) -> tuple[str, ...]:
    value = payload.get(key, [])
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes)):
        raise ValueError(f"Foundation Knowledge field {key} must be a list.")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        raise ValueError(f"Foundation Knowledge field {key} contains a blank item.")
    return tuple(value)
