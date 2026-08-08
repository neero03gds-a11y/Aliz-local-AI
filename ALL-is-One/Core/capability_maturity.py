"""Machine-readable product maturity facts for truthful Alpha surfaces."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping


class CapabilityReadiness(StrEnum):
    PLANNED = "planned"
    IMPLEMENTED = "implemented"
    INTEGRATED = "integrated"
    OPERATIONAL = "operational"
    UNSUPPORTED = "unsupported"


class CapabilityEvidenceStatus(StrEnum):
    DECLARED = "declared"
    SELF_TESTED = "self_tested"
    INDEPENDENTLY_VERIFIED = "independently_verified"
    PERSONALLY_EXPERIENCED = "personally_experienced"
    OWNER_EVIDENCE_ACKNOWLEDGED = "owner_evidence_acknowledged"
    PERSONALLY_ACCEPTED = "personally_accepted"
    RELEASE_ACCEPTED = "release_accepted"
    EVIDENCE_CONFLICT = "evidence_conflict"


# Compatibility name for callers while the registry filename remains stable.
CapabilityMaturity = CapabilityReadiness


@dataclass(frozen=True, slots=True)
class CapabilityMaturityEntry:
    capability_id: str
    label: str
    readiness: CapabilityReadiness
    evidence_status: CapabilityEvidenceStatus
    evidence: tuple[str, ...]
    alpha_visible: bool
    notes: str

    def __post_init__(self) -> None:
        if not self.capability_id.strip() or not self.label.strip() or not self.notes.strip():
            raise ValueError("Capability maturity entries require identity, label and notes.")
        if self.readiness is not CapabilityReadiness.PLANNED and not self.evidence:
            raise ValueError("Non-planned readiness requires explicit evidence.")
        if self.evidence_status is not CapabilityEvidenceStatus.DECLARED and not self.evidence:
            raise ValueError("Evidence status above declared requires explicit evidence.")

    @property
    def maturity(self) -> CapabilityReadiness:
        """Temporary source compatibility; this value is readiness, never acceptance."""
        return self.readiness


class CapabilityMaturityRegistry:
    SCHEMA = "all-is-one.capability-maturity.v2"

    def __init__(self, entries: tuple[CapabilityMaturityEntry, ...]) -> None:
        by_id = {entry.capability_id: entry for entry in entries}
        if len(by_id) != len(entries):
            raise ValueError("Capability maturity identifiers must be unique.")
        self._entries = MappingProxyType(by_id)

    @classmethod
    def load(cls, path: str | Path) -> "CapabilityMaturityRegistry":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if payload.get("schema") != cls.SCHEMA:
            raise ValueError("Unsupported capability maturity schema.")
        raw_entries = payload.get("entries")
        if not isinstance(raw_entries, list):
            raise ValueError("Capability maturity entries must be a list.")
        entries = tuple(
            CapabilityMaturityEntry(
                capability_id=str(item["capability_id"]),
                label=str(item["label"]),
                readiness=CapabilityReadiness(str(item["readiness"])),
                evidence_status=CapabilityEvidenceStatus(str(item["evidence_status"])),
                evidence=tuple(str(value) for value in item.get("evidence", ())),
                alpha_visible=bool(item["alpha_visible"]),
                notes=str(item["notes"]),
            )
            for item in raw_entries
        )
        return cls(entries)

    def get(self, capability_id: str) -> CapabilityMaturityEntry | None:
        return self._entries.get(capability_id)

    def all(self) -> Mapping[str, CapabilityMaturityEntry]:
        return self._entries

    def describe(self) -> tuple[Mapping[str, object], ...]:
        return tuple(
            MappingProxyType(
                {
                    "capability_id": entry.capability_id,
                    "label": entry.label,
                    "readiness": entry.readiness.value,
                    "evidence_status": entry.evidence_status.value,
                    "evidence": entry.evidence,
                    "alpha_visible": entry.alpha_visible,
                    "notes": entry.notes,
                }
            )
            for entry in self._entries.values()
        )
