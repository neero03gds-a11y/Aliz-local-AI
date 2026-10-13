"""Immutable, provider-independent identity data, never authentication evidence."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from hashlib import sha256
import json
import re
from typing import ClassVar, Mapping


def _text(value: str, label: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-blank string.")


def _digest(value: str) -> None:
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise ValueError("A lowercase SHA-256 digest is required.")


def _strings(values: tuple[str, ...], label: str) -> None:
    if not isinstance(values, tuple) or len(set(values)) != len(values):
        raise ValueError(f"{label} must be an immutable, unique tuple.")
    for value in values:
        _text(value, label)


@dataclass(frozen=True, slots=True)
class FundamentalIdentity:
    system_id: str
    constitution_id: str
    constitution_version: str
    constitution_digest: str
    principle_references: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for value in (self.system_id, self.constitution_id, self.constitution_version):
            _text(value, "Fundamental identity reference")
        _digest(self.constitution_digest)
        _strings(self.principle_references, "Principle references")


@dataclass(frozen=True, slots=True)
class InstanceIdentity:
    instance_id: str
    created_at: datetime
    origin_reference: str

    def __post_init__(self) -> None:
        _text(self.instance_id, "Instance id")
        _text(self.origin_reference, "Origin reference")
        if not isinstance(self.created_at, datetime) or self.created_at.utcoffset() is None:
            raise ValueError("Identity creation requires a timezone-aware timestamp.")


@dataclass(frozen=True, slots=True)
class OwnerRelationshipIdentity:
    owner_id: str
    binding_reference: str
    authorized_subject_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _text(self.owner_id, "Owner id")
        _text(self.binding_reference, "Owner binding reference")
        _strings(self.authorized_subject_ids, "Authorized subject references")


@dataclass(frozen=True, slots=True)
class EvolvingSelf:
    revision: int = 1
    history_references: tuple[str, ...] = ()
    learning_references: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError("Evolving-self revision must be a positive integer.")
        _strings(self.history_references, "History references")
        _strings(self.learning_references, "Learning references")


@dataclass(frozen=True, slots=True)
class PresentationPersonality:
    display_name: str
    language: str
    style_preferences: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _text(self.display_name, "Display name")
        _text(self.language, "Language")
        _strings(self.style_preferences, "Style preferences")


@dataclass(frozen=True, slots=True)
class CoreIdentity:
    fundamental: FundamentalIdentity
    instance: InstanceIdentity
    owner_relationship: OwnerRelationshipIdentity
    evolving: EvolvingSelf
    presentation: PresentationPersonality
    revision: int = 1
    schema_version: int = 1
    SCHEMA_VERSION: ClassVar[int] = 1

    def __post_init__(self) -> None:
        expected = ((self.fundamental, FundamentalIdentity), (self.instance, InstanceIdentity),
                    (self.owner_relationship, OwnerRelationshipIdentity), (self.evolving, EvolvingSelf),
                    (self.presentation, PresentationPersonality))
        if any(type(value) is not kind for value, kind in expected):
            raise TypeError("CoreIdentity requires the five immutable identity layers.")
        if type(self.schema_version) is not int or self.schema_version != self.SCHEMA_VERSION:
            raise ValueError("Unsupported CoreIdentity schema version.")
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError("Identity revision must be a positive integer.")

    def to_dict(self) -> dict[str, object]:
        result = asdict(self)
        result["instance"]["created_at"] = self.instance.created_at.isoformat()
        # JSON conversion returns independent lists, never mutable internal data.
        return json.loads(json.dumps(result, ensure_ascii=False))

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    @classmethod
    def from_dict(cls, payload: Mapping[str, object]) -> "CoreIdentity":
        _exact_keys(payload, {"fundamental", "instance", "owner_relationship", "evolving", "presentation", "revision", "schema_version"})
        fundamental = _layer(payload["fundamental"], FundamentalIdentity, {"principle_references"})
        instance = _layer(payload["instance"], InstanceIdentity, set(), timestamp=True)
        owner = _layer(payload["owner_relationship"], OwnerRelationshipIdentity, {"authorized_subject_ids"})
        evolving = _layer(payload["evolving"], EvolvingSelf, {"history_references", "learning_references"})
        presentation = _layer(payload["presentation"], PresentationPersonality, {"style_preferences"})
        return cls(fundamental, instance, owner, evolving, presentation, payload["revision"], payload["schema_version"])

    @classmethod
    def from_json(cls, value: str) -> "CoreIdentity":
        def unique_pairs(pairs):
            result = {}
            for key, item in pairs:
                if key in result:
                    raise ValueError("Duplicate identity JSON field.")
                result[key] = item
            return result
        return cls.from_dict(json.loads(value, object_pairs_hook=unique_pairs))

    @property
    def content_digest(self) -> str:
        return sha256(self.to_json().encode("utf-8")).hexdigest()

    @property
    def continuity_digest(self) -> str:
        """Stable root fingerprint; not a signature or ownership proof."""
        payload = {"system_id": self.fundamental.system_id, "instance": self.to_dict()["instance"],
                   "owner_id": self.owner_relationship.owner_id,
                   "owner_binding": self.owner_relationship.binding_reference}
        return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

    def assert_successor(self, previous: "CoreIdentity") -> None:
        if self.continuity_digest != previous.continuity_digest:
            raise ValueError("A revision cannot silently replace the instance or owner root.")
        if self.fundamental != previous.fundamental or self.owner_relationship != previous.owner_relationship:
            raise ValueError("Fundamental identity and owner relationships need a separate governance change.")
        if self.revision != previous.revision + 1:
            raise ValueError("Identity revisions must be consecutive.")
        if self.evolving != previous.evolving and self.evolving.revision != previous.evolving.revision + 1:
            raise ValueError("Changed evolving-self data requires the next revision.")


def _exact_keys(payload, keys) -> None:
    if not isinstance(payload, Mapping) or set(payload) != keys:
        raise ValueError("Identity schema fields must match exactly.")


def _layer(payload, kind, tuple_fields, timestamp=False):
    from dataclasses import fields
    _exact_keys(payload, {item.name for item in fields(kind)})
    data = dict(payload)
    for key in tuple_fields:
        if not isinstance(data[key], (list, tuple)):
            raise ValueError(f"{key} requires an array.")
        data[key] = tuple(data[key])
    if timestamp:
        if not isinstance(data["created_at"], str):
            raise ValueError("Creation time must be ISO-8601 text.")
        data["created_at"] = datetime.fromisoformat(data["created_at"])
    return kind(**data)
