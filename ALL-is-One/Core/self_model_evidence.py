"""Evidence bridge from the observed Self Model into local Cognition."""

from __future__ import annotations

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.self_model import SelfModelEntry, SelfModelSnapshot


SELF_SUBJECT_ID = "system.all-is-one"


class SelfModelEvidenceBridge:
    """Project only bounded scalar Self Model facts; never persist or infer."""

    def statements(self, snapshot: SelfModelSnapshot) -> tuple[CognitionStatement, ...]:
        entries = (
            snapshot.identity,
            snapshot.configuration,
            snapshot.capabilities,
            snapshot.runtime_state,
            snapshot.integrity,
            *snapshot.components,
        )
        output: list[CognitionStatement] = []
        for entry in entries:
            output.append(self._statement(entry, "status", entry.status.value))
            for key, value in _scalar_facts(entry.details):
                output.append(self._statement(entry, key, value))
        return tuple(output)

    @staticmethod
    def _statement(entry: SelfModelEntry, field: str, value: object) -> CognitionStatement:
        predicate = f"self.{entry.name}.{field}"
        evidence = CognitionEvidenceReference(
            CognitionSourceKind.SELF_MODEL,
            f"{entry.name}:{field}:{entry.observed_at.isoformat()}",
            entry.source,
            1.0,
            entry.observed_at,
        )
        return CognitionStatement(
            CognitionStatementKind.OBSERVATION,
            CognitionTruthStatus.SOURCED,
            {predicate: value},
            (evidence,),
            1.0,
            {
                "subject_id": SELF_SUBJECT_ID,
                "domain": entry.name,
                "self_model_status": entry.status.value,
            },
        )


def _scalar_facts(details, prefix: str = ""):
    for key, value in details.items():
        path = f"{prefix}.{key}" if prefix else str(key)
        if type(value) in (str, int, float, bool) and (not isinstance(value, str) or value.strip()):
            yield path, value
        elif isinstance(value, dict) or hasattr(value, "items"):
            yield from _scalar_facts(value, path)
