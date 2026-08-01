"""End-to-end local cognition orchestration for Cognition 20.10.

The orchestrator connects response composition and reflection over already
labelled cognition statements.  Evidence extraction, semantic resolution and
inference remain explicit upstream steps so this service cannot silently
invent or reinterpret inputs.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.cognition_evidence import CognitionStatement
from Core.reflection_engine import ReflectionEngine, ReflectionReport, ReflectionStatus
from Core.response_composition import (
    ComposedResponse,
    ResponseCompositionService,
    ResponseLanguageProfile,
)


class CognitionOrchestrationStatus(StrEnum):
    LOCAL_RESPONSE = "local_response"
    REVIEW_REQUIRED = "review_required"
    INSUFFICIENT_INPUT = "insufficient_input"


@dataclass(frozen=True, slots=True)
class CognitionOrchestrationResult:
    status: CognitionOrchestrationStatus
    reason: str
    response: ComposedResponse | None = None
    reflection: ReflectionReport | None = None

    def __post_init__(self) -> None:
        if not self.reason.strip():
            raise ValueError("Cognition orchestration requires a reason.")
        if self.status is CognitionOrchestrationStatus.INSUFFICIENT_INPUT:
            if self.response is not None or self.reflection is not None:
                raise ValueError("Insufficient input cannot contain a local response.")
        elif self.response is None or self.reflection is None:
            raise ValueError("A composed cognition result requires response and reflection.")

    @property
    def is_locally_complete(self) -> bool:
        return self.status is CognitionOrchestrationStatus.LOCAL_RESPONSE

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "reason": self.reason,
                "has_response": self.response is not None,
                "response_id": self.response.response_id if self.response else None,
                "reflection_report_id": self.reflection.report_id if self.reflection else None,
                "is_locally_complete": self.is_locally_complete,
            }
        )


class LocalCognitionOrchestrator:
    def __init__(
        self,
        composition: ResponseCompositionService | None = None,
        reflection: ReflectionEngine | None = None,
    ) -> None:
        self._composition = composition or ResponseCompositionService()
        self._reflection = reflection or ReflectionEngine()

    def respond(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        profile: ResponseLanguageProfile = ResponseLanguageProfile(),
        subject_ids: Mapping[str, str] | None = None,
    ) -> CognitionOrchestrationResult:
        if not statements:
            return CognitionOrchestrationResult(
                CognitionOrchestrationStatus.INSUFFICIENT_INPUT,
                "No labelled cognition statement is available for a local response.",
            )
        response = self._composition.compose(
            statements, profile=profile, subject_ids=subject_ids
        )
        report = self._reflection.inspect(response, statements=statements)
        if report.status is ReflectionStatus.VERIFIED:
            return CognitionOrchestrationResult(
                CognitionOrchestrationStatus.LOCAL_RESPONSE,
                "The local response is evidence-bound and reflection-verified.",
                response,
                report,
            )
        return CognitionOrchestrationResult(
            CognitionOrchestrationStatus.REVIEW_REQUIRED,
            "The local response requires review before it can be shown as verified.",
            response,
            report,
        )
