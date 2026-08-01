"""Truthful gaps derived from the current Self Model, without predictions."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.self_model import SelfModelSnapshot, SelfModelStatus


class CapabilityGapKind(StrEnum):
    UNAVAILABLE = "unavailable"
    NOT_CONFIGURED = "not_configured"
    NOT_IMPLEMENTED = "not_implemented"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class CapabilityGap:
    identifier: str
    kind: CapabilityGapKind
    source: str


class CapabilityGapAwarenessService:
    def inspect(self, snapshot: SelfModelSnapshot) -> tuple[CapabilityGap, ...]:
        gaps: list[CapabilityGap] = []
        for name, details in snapshot.capabilities.details.items():
            if isinstance(details, dict) or hasattr(details, "get"):
                if details.get("available") is False:
                    gaps.append(CapabilityGap(f"capability:{name}", CapabilityGapKind.UNAVAILABLE, snapshot.capabilities.source))
        for entry in (snapshot.identity, *snapshot.components):
            kind = {
                SelfModelStatus.NOT_CONFIGURED: CapabilityGapKind.NOT_CONFIGURED,
                SelfModelStatus.UNAVAILABLE: CapabilityGapKind.UNAVAILABLE,
                SelfModelStatus.NOT_IMPLEMENTED: CapabilityGapKind.NOT_IMPLEMENTED,
                SelfModelStatus.UNKNOWN: CapabilityGapKind.UNKNOWN,
            }.get(entry.status)
            if kind is not None:
                gaps.append(CapabilityGap(f"component:{entry.name}", kind, entry.source))
        return tuple(gaps)
