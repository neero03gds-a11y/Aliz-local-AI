"""Local-first cognition routing for Foundation Knowledge queries."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType

from Core.cognition_audit import CognitionAuditEvent, CognitionAuditEventKind
from Core.cognition_escalation_gateway import CognitionEscalationGateway, CognitionGatewayResult
from Core.cognition_orchestrator import CognitionOrchestrationResult, LocalCognitionOrchestrator
from Core.cognition_sufficiency import CognitionSufficiencyDecision, CognitionSufficiencyPolicy, CognitionSufficiencyService
from Core.foundation_knowledge_cognition import FoundationKnowledgeCognitionBridge
from Core.foundation_knowledge_negative import FoundationKnowledgeNegativeService, NegativeKnowledgeAssertion, NegativeKnowledgeReason
from Core.foundation_knowledge_service import FoundationKnowledgeService
from Core.origin_attribution import OriginProfile, StatementOriginAttribution, SystemOrigin
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.response_composition import ResponseLanguage, ResponseLanguageProfile
from Core.response_provenance import ResponseProvenanceManifest, ResponseProvenanceService


@dataclass(frozen=True, slots=True)
class FoundationKnowledgeRouteResult:
    local: CognitionOrchestrationResult
    sufficiency: CognitionSufficiencyDecision
    gateway: CognitionGatewayResult
    provenance: ResponseProvenanceManifest | None
    audit: CognitionAuditEvent
    negative_knowledge: Mapping[str, object] | None = None

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "local_status": self.local.status.value,
            "sufficiency": self.sufficiency.status.value,
            "gateway_status": self.gateway.status.value,
            "has_provenance": self.provenance is not None,
            "audit_event_id": self.audit.event_id,
            "has_negative_knowledge": self.negative_knowledge is not None,
            "provider_called": False,
        })


class FoundationKnowledgeCognitionRouter:
    def __init__(self, knowledge: FoundationKnowledgeService) -> None:
        self._knowledge = knowledge
        self._bridge = FoundationKnowledgeCognitionBridge()
        self._orchestrator = LocalCognitionOrchestrator()
        self._sufficiency = CognitionSufficiencyService()
        self._gateway = CognitionEscalationGateway()
        self._provenance = ResponseProvenanceService()

    def route(
        self, knowledge_id: str, *, locale: str = "hu",
        escalation_request: ProviderEscalationRequest | None = None,
        escalation_policy: ProviderEscalationPolicy | None = None,
    ) -> FoundationKnowledgeRouteResult:
        language = ResponseLanguage.HUNGARIAN if locale == "hu" else ResponseLanguage.ENGLISH
        item = self._knowledge.get(knowledge_id)
        if item is None:
            local = self._orchestrator.respond(())
            sufficiency = self._sufficiency.evaluate(local, policy=CognitionSufficiencyPolicy())
            gateway = self._gateway.route(local, escalation_request=escalation_request, policy=escalation_policy)
            negative = FoundationKnowledgeNegativeService().matrix((NegativeKnowledgeAssertion(
                knowledge_id, NegativeKnowledgeReason.NO_FRESH_EVIDENCE, (), "knowledge_id_not_found",
            ),))
            audit = CognitionAuditEvent(
                CognitionAuditEventKind.PROVIDER_HANDOFF if gateway.should_call_provider else CognitionAuditEventKind.CLARIFICATION_REQUESTED,
                knowledge_id, (),
            )
            return FoundationKnowledgeRouteResult(local, sufficiency, gateway, None, audit, negative)

        statement = self._bridge.statement(item, locale=locale)
        local = self._orchestrator.respond(
            (statement,), profile=ResponseLanguageProfile(language=language),
        )
        sufficiency = self._sufficiency.evaluate(local, policy=CognitionSufficiencyPolicy())
        gateway = self._gateway.route(local)
        origin = OriginProfile((StatementOriginAttribution(
            statement.statement_id, SystemOrigin("foundation_knowledge", "v1"), datetime.now(timezone.utc),
        ),))
        provenance = self._provenance.build(
            response=local.response, reflection=local.reflection, origins=origin,
        )
        audit = CognitionAuditEvent(
            CognitionAuditEventKind.LOCAL_RESPONSE, knowledge_id,
            (local.response.response_id, provenance.reflection_report_id),
        )
        return FoundationKnowledgeRouteResult(local, sufficiency, gateway, provenance, audit)
