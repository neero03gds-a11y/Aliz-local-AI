"""Safe AI result ingestion for Cognition 20.12.

One successful, explicitly allowed AI interaction becomes one untrusted,
AI-attributed cognition statement.  It never becomes a fact, memory,
approval or action at this boundary.
"""

from __future__ import annotations

from dataclasses import dataclass

from Core.ai_interaction import AIInteractionResponse, InteractionStatus
from Core.cognition_escalation_gateway import CognitionGatewayResult, CognitionGatewayStatus
from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
)
from Core.origin_attribution import AIOrigin, StatementOriginAttribution


@dataclass(frozen=True, slots=True)
class ProviderIngestionResult:
    statement: CognitionStatement
    attribution: StatementOriginAttribution

    @property
    def is_canonical(self) -> bool:
        return False

    @property
    def is_human_origin(self) -> bool:
        return False


class ProviderResultIngestionService:
    def __init__(self, *, confidence_cap: float = 0.5, max_content_length: int = 500) -> None:
        if not 0.0 <= confidence_cap <= 1.0:
            raise ValueError("Provider ingestion confidence must be between 0.0 and 1.0.")
        if max_content_length < 1:
            raise ValueError("Provider ingestion content length must be positive.")
        self._confidence_cap = confidence_cap
        self._max_content_length = max_content_length
        self._evidence = CognitionEvidenceService()

    def ingest(
        self,
        *,
        gateway: CognitionGatewayResult,
        response: AIInteractionResponse,
        model_version: str,
    ) -> ProviderIngestionResult:
        if gateway.status is not CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED:
            raise ValueError("Provider output requires an explicitly allowed cognition handoff.")
        decision = gateway.provider_decision
        if decision is None:
            raise ValueError("Provider output requires the originating policy decision.")
        if response.status is not InteractionStatus.SUCCESS or response.content is None:
            raise ValueError("Only a successful AI interaction response can be ingested.")
        if response.provider_id != decision.provider_id or response.model != decision.model_id:
            raise ValueError("Provider output must match the allowed provider and model.")
        if not model_version.strip():
            raise ValueError("Provider output requires an explicit model version.")
        if len(response.content) > self._max_content_length:
            raise ValueError("Provider output exceeds the bounded cognition response length.")

        reference = CognitionEvidenceReference(
            CognitionSourceKind.PROVIDER_OUTPUT,
            response.interaction_id,
            response.provider_id,
            self._confidence_cap,
            response.completed_at,
        )
        statement = self._evidence.derive(
            kind=CognitionStatementKind.PROVIDER_SUGGESTION,
            payload={"provider_response": response.content},
            evidence=(reference,),
            confidence=self._confidence_cap,
            metadata={"subject_id": "provider.assistance"},
        )
        attribution = StatementOriginAttribution(
            statement.statement_id,
            AIOrigin(response.provider_id, response.model, model_version),
            response.completed_at,
        )
        return ProviderIngestionResult(statement, attribution)
