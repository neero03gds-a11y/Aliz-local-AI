"""Explicit canonical source selection for local Cognition."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from collections.abc import Mapping
from uuid import uuid4

from Core.canonical_learning_intake import CanonicalLearningIntakeService
from Core.cognition_evidence import CognitionStatement


@dataclass(frozen=True, slots=True)
class CanonicalSourceSelection:
    requester_id: str
    record_ids: tuple[str, ...]
    predicates: tuple[str, ...] = ()
    selection_id: str = ""

    def __post_init__(self) -> None:
        if not self.requester_id.strip() or not self.record_ids:
            raise ValueError("Canonical source selection requires requester and record ids.")
        if any(not item.strip() for item in (*self.record_ids, *self.predicates)):
            raise ValueError("Canonical source selection values cannot be blank.")
        if len(set(self.record_ids)) != len(self.record_ids):
            raise ValueError("Canonical source record ids must be unique.")
        if len(set(self.predicates)) != len(self.predicates):
            raise ValueError("Canonical source predicates must be unique.")
        if not self.selection_id:
            object.__setattr__(self, "selection_id", str(uuid4()))
        elif not self.selection_id.strip():
            raise ValueError("Canonical source selection id cannot be blank.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "selection_id": self.selection_id,
                "record_count": len(self.record_ids),
                "predicate_count": len(self.predicates),
            }
        )


class CanonicalSourceSelectionService:
    def __init__(self, intake: CanonicalLearningIntakeService) -> None:
        self._intake = intake

    def resolve(self, selection: CanonicalSourceSelection) -> tuple[CognitionStatement, ...]:
        statements = self._intake.read(
            selection.record_ids,
            requester_id=selection.requester_id,
        )
        if not selection.predicates:
            return statements
        selected = tuple(
            statement
            for statement in statements
            if next(iter(statement.payload)) in selection.predicates
        )
        missing = set(selection.predicates) - {
            next(iter(statement.payload)) for statement in selected
        }
        if missing:
            raise ValueError("Selected canonical predicates are unavailable.")
        return selected
