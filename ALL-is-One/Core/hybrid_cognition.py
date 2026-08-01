"""Controlled local-first provider round trip for Cognition 20.13."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.ai_interaction import (
    AIInteractionRequest,
    AIInteractionResponse,
    AIInteractionService,
    InteractionStatus,
)
from Core.cognition_escalation_gateway import (
    CognitionEscalationGateway,
    CognitionGatewayResult,
    CognitionGatewayStatus,
)
from Core.cognition_interaction_contract import (
    CognitionInteractionContractService,
    CognitionInteractionView,
)
from Core.cognition_orchestrator import LocalCognitionOrchestrator
from Core.cognition_evidence import CognitionStatement
from Core.origin_attribution import CognitionOriginKind, StatementOriginAttribution
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.provider_result_ingestion import ProviderResultIngestionService
from Core.response_composition import ResponseLanguage, ResponseLanguageProfile


class HybridCognitionStatus(StrEnum):
    LOCAL_RESPONSE = "local_response"
    WAITING_FOR_CONSENT = "waiting_for_consent"
    PROVIDER_HANDOFF_READY = "provider_handoff_ready"
    PROVIDER_RESPONSE = "provider_response"
    PROVIDER_FAILED = "provider_failed"
    ESCALATION_DENIED = "escalation_denied"


@dataclass(frozen=True, slots=True)
class HybridCognitionResult:
    status: HybridCognitionStatus
    view: CognitionInteractionView
    gateway: CognitionGatewayResult
    interaction_response: AIInteractionResponse | None = None
    provider_attribution: StatementOriginAttribution | None = None

    @property
    def provider_was_called(self) -> bool:
        return self.interaction_response is not None


class HybridCognitionService:
    def __init__(
        self,
        ai_interactions: AIInteractionService,
        *,
        orchestrator: LocalCognitionOrchestrator | None = None,
        gateway: CognitionEscalationGateway | None = None,
        ingestion: ProviderResultIngestionService | None = None,
        interaction_contract: CognitionInteractionContractService | None = None,
    ) -> None:
        self._ai = ai_interactions
        self._orchestrator = orchestrator or LocalCognitionOrchestrator()
        self._gateway = gateway or CognitionEscalationGateway()
        self._ingestion = ingestion or ProviderResultIngestionService()
        self._interaction = interaction_contract or CognitionInteractionContractService()

    def respond(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        escalation_request: ProviderEscalationRequest | None = None,
        policy: ProviderEscalationPolicy | None = None,
        ai_request: AIInteractionRequest | None = None,
        model_version: str | None = None,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        local = self._orchestrator.respond(
            statements, profile=ResponseLanguageProfile(language=language)
        )
        gateway = self._gateway.route(
            local, escalation_request=escalation_request, policy=policy
        )
        if gateway.status is CognitionGatewayStatus.LOCAL_COMPLETE:
            return HybridCognitionResult(
                HybridCognitionStatus.LOCAL_RESPONSE,
                self._interaction.build(gateway, language=language),
                gateway,
            )
        if gateway.status is CognitionGatewayStatus.CONSENT_REQUIRED:
            return HybridCognitionResult(
                HybridCognitionStatus.WAITING_FOR_CONSENT,
                self._interaction.build(gateway, language=language),
                gateway,
            )
        if gateway.status is CognitionGatewayStatus.ESCALATION_DENIED:
            return HybridCognitionResult(
                HybridCognitionStatus.ESCALATION_DENIED,
                self._interaction.build(gateway, language=language),
                gateway,
            )
        if ai_request is None:
            return HybridCognitionResult(
                HybridCognitionStatus.PROVIDER_HANDOFF_READY,
                self._interaction.build(gateway, language=language),
                gateway,
            )

        decision = gateway.provider_decision
        if decision is None or ai_request.provider_id != decision.provider_id or ai_request.model != decision.model_id:
            raise ValueError("AI request must match the allowed provider handoff.")
        if model_version is None or not model_version.strip():
            raise ValueError("A controlled provider round trip requires a model version.")

        provider_response = self._ai.interact(ai_request)
        if provider_response.status is not InteractionStatus.SUCCESS:
            return HybridCognitionResult(
                HybridCognitionStatus.PROVIDER_FAILED,
                self._interaction.provider_failure(language=language),
                gateway,
                provider_response,
            )

        ingested = self._ingestion.ingest(
            gateway=gateway,
            response=provider_response,
            model_version=model_version,
        )
        provider_local = self._orchestrator.respond(
            (ingested.statement,), profile=ResponseLanguageProfile(language=language)
        )
        provider_gateway = self._gateway.route(provider_local)
        view = self._interaction.build(
            provider_gateway,
            language=language,
            origin_kinds=(CognitionOriginKind.AI,),
        )
        return HybridCognitionResult(
            HybridCognitionStatus.PROVIDER_RESPONSE,
            view,
            provider_gateway,
            provider_response,
            ingested.attribution,
        )
