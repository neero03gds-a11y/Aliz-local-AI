"""Provider-free response from an explicit canonical source selection."""

from __future__ import annotations

from Core.canonical_source_selection import (
    CanonicalSourceSelection,
    CanonicalSourceSelectionService,
)
from Core.cognition_orchestrator import CognitionOrchestrationResult, LocalCognitionOrchestrator
from Core.response_composition import ResponseLanguage, ResponseLanguageProfile
from Core.semantic_state import SemanticPredicateStatus, SemanticStateService


class LocalKnowledgeResponseService:
    def __init__(
        self,
        selections: CanonicalSourceSelectionService,
        orchestrator: LocalCognitionOrchestrator | None = None,
    ) -> None:
        self._selections = selections
        self._orchestrator = orchestrator or LocalCognitionOrchestrator()

    def respond(
        self,
        selection: CanonicalSourceSelection,
        *,
        subject_id: str,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> CognitionOrchestrationResult:
        statements = self._selections.resolve(selection)
        state = SemanticStateService().build(subject=subject_id, statements=statements)
        if any(
            predicate.status is SemanticPredicateStatus.CONFLICTED
            for predicate in state.predicates.values()
        ):
            raise ValueError("Conflicted canonical knowledge requires clarification.")
        return self._orchestrator.respond(
            statements,
            profile=ResponseLanguageProfile(language=language),
        )
