"""Payload-free response provenance manifests for Cognition 20.14."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from Core.origin_attribution import OriginProfile
from Core.reflection_engine import ReflectionReport, ReflectionStatus
from Core.response_composition import ComposedResponse


@dataclass(frozen=True, slots=True)
class ResponseProvenanceEntry:
    statement_id: str
    evidence_ids: tuple[str, ...]
    origin_kind: str
    confidence: float


@dataclass(frozen=True, slots=True)
class ResponseProvenanceManifest:
    response_id: str
    reflection_report_id: str
    entries: tuple[ResponseProvenanceEntry, ...]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "response_id": self.response_id,
                "reflection_report_id": self.reflection_report_id,
                "entry_count": len(self.entries),
                "origin_kinds": tuple(sorted({item.origin_kind for item in self.entries})),
                "evidence_count": len({eid for item in self.entries for eid in item.evidence_ids}),
            }
        )


class ResponseProvenanceService:
    def build(
        self,
        *,
        response: ComposedResponse,
        reflection: ReflectionReport,
        origins: OriginProfile,
    ) -> ResponseProvenanceManifest:
        if reflection.status is not ReflectionStatus.VERIFIED:
            raise ValueError("Response provenance requires verified reflection.")
        if reflection.response_id != response.response_id:
            raise ValueError("Reflection must belong to the response.")
        entries = []
        for segment in response.segments:
            attribution = origins.for_statement(segment.statement_id)
            if attribution is None:
                raise ValueError("Every response statement requires origin attribution.")
            entries.append(
                ResponseProvenanceEntry(
                    segment.statement_id,
                    segment.evidence_ids,
                    attribution.origin.kind.value,
                    segment.confidence,
                )
            )
        return ResponseProvenanceManifest(
            response.response_id, reflection.report_id, tuple(entries)
        )
