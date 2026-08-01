"""Presentation-neutral local answer decision pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from uuid import uuid4

from Core.canonical_source_selection import CanonicalSourceSelectionService
from Core.cognition_clarification import (
    ClarificationReason,
    ClarificationRequest,
    CognitionClarificationService,
)
from Core.cognition_orchestrator import CognitionOrchestrationResult
from Core.knowledge_query import KnowledgeQuery, KnowledgeQueryService
from Core.local_knowledge_response import LocalKnowledgeResponseService
from Core.local_response_confidence import (
    LocalResponseConfidenceGate,
    LocalResponseConfidencePolicy,
    LocalResponseGateStatus,
)
from Core.response_composition import ResponseLanguage


class LocalAnswerPipelineStatus(StrEnum):
    LOCAL_RESPONSE = "local_response"
    CLARIFICATION_REQUIRED = "clarification_required"
    PROVIDER_ASSISTANCE_ELIGIBLE = "provider_assistance_eligible"


@dataclass(frozen=True, slots=True)
class LocalAnswerPipelineResult:
    status: LocalAnswerPipelineStatus
    selection_id: str
    local_response: CognitionOrchestrationResult | None = None
    clarification: ClarificationRequest | None = None
    reason: str = ""

    def __post_init__(self) -> None:
        if not self.selection_id.strip() or not self.reason.strip():
            raise ValueError("Local answer results require selection and reason.")
        if self.status is LocalAnswerPipelineStatus.LOCAL_RESPONSE and self.local_response is None:
            raise ValueError("A local response result requires composed output.")
        if self.status is LocalAnswerPipelineStatus.CLARIFICATION_REQUIRED and self.clarification is None:
            raise ValueError("A clarification result requires a clarification request.")


class LocalAnswerDecisionPipeline:
    def __init__(
        self,
        queries: KnowledgeQueryService,
        selections: CanonicalSourceSelectionService,
        local_responses: LocalKnowledgeResponseService,
        gate: LocalResponseConfidenceGate | None = None,
    ) -> None:
        self._queries = queries
        self._selections = selections
        self._responses = local_responses
        self._gate = gate or LocalResponseConfidenceGate()
        self._clarifications = CognitionClarificationService()

    def run(
        self,
        query: KnowledgeQuery,
        *,
        confidence_policy: LocalResponseConfidencePolicy = LocalResponseConfidencePolicy(),
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> LocalAnswerPipelineResult:
        try:
            selection = self._queries.select(query)
            statements = self._selections.resolve(selection)
        except ValueError as error:
            return LocalAnswerPipelineResult(
                LocalAnswerPipelineStatus.PROVIDER_ASSISTANCE_ELIGIBLE,
                str(uuid4()),
                reason=str(error),
            )
        decision = self._gate.evaluate(
            statements,
            subject_id=query.subject_id,
            required_predicates=query.predicates,
            policy=confidence_policy,
        )
        if decision.status is LocalResponseGateStatus.CLARIFICATION_REQUIRED:
            clarification = self._clarifications.prepare(
                reason=ClarificationReason.CONFLICTED_INFORMATION,
                required_field=query.predicates[0],
                language=language,
            )
            return LocalAnswerPipelineResult(
                LocalAnswerPipelineStatus.CLARIFICATION_REQUIRED,
                selection.selection_id,
                clarification=clarification,
                reason=decision.reason,
            )
        if decision.status is LocalResponseGateStatus.PROVIDER_ASSISTANCE_ELIGIBLE:
            return LocalAnswerPipelineResult(
                LocalAnswerPipelineStatus.PROVIDER_ASSISTANCE_ELIGIBLE,
                selection.selection_id,
                reason=decision.reason,
            )
        response = self._responses.respond(
            selection,
            subject_id=query.subject_id,
            language=language,
        )
        return LocalAnswerPipelineResult(
            LocalAnswerPipelineStatus.LOCAL_RESPONSE,
            selection.selection_id,
            local_response=response,
            reason="Selected local knowledge produced a verified response.",
        )
