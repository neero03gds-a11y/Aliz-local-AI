"""Policy handoff from local cognition to optional AI assistance."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.cognition_orchestrator import CognitionOrchestrationResult
from Core.provider_escalation import (
    ProviderEscalationDecision,
    ProviderEscalationPolicy,
    ProviderEscalationPolicyService,
    ProviderEscalationRequest,
    ProviderEscalationStatus,
)


class CognitionGatewayStatus(StrEnum):
    LOCAL_COMPLETE = "local_complete"
    PROVIDER_HANDOFF_ALLOWED = "provider_handoff_allowed"
    CONSENT_REQUIRED = "consent_required"
    ESCALATION_DENIED = "escalation_denied"


@dataclass(frozen=True, slots=True)
class CognitionGatewayResult:
    status: CognitionGatewayStatus
    local_result: CognitionOrchestrationResult
    provider_decision: ProviderEscalationDecision | None = None

    @property
    def should_call_provider(self) -> bool:
        return self.status is CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED

    @property
    def called_provider(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "local_status": self.local_result.status.value,
                "provider_status": self.provider_decision.status.value if self.provider_decision else None,
                "provider_id": self.provider_decision.provider_id if self.provider_decision else None,
                "model_id": self.provider_decision.model_id if self.provider_decision else None,
                "should_call_provider": self.should_call_provider,
                "called_provider": False,
            }
        )


class CognitionEscalationGateway:
    def __init__(self, policy_service: ProviderEscalationPolicyService | None = None) -> None:
        self._policy_service = policy_service or ProviderEscalationPolicyService()

    def route(
        self,
        local_result: CognitionOrchestrationResult,
        *,
        escalation_request: ProviderEscalationRequest | None = None,
        policy: ProviderEscalationPolicy | None = None,
    ) -> CognitionGatewayResult:
        if local_result.is_locally_complete:
            return CognitionGatewayResult(CognitionGatewayStatus.LOCAL_COMPLETE, local_result)
        if escalation_request is None or policy is None:
            return CognitionGatewayResult(CognitionGatewayStatus.ESCALATION_DENIED, local_result)

        decision = self._policy_service.evaluate(escalation_request, policy=policy)
        status = {
            ProviderEscalationStatus.ALLOWED: CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED,
            ProviderEscalationStatus.CONSENT_REQUIRED: CognitionGatewayStatus.CONSENT_REQUIRED,
            ProviderEscalationStatus.DENIED: CognitionGatewayStatus.ESCALATION_DENIED,
        }[decision.status]
        return CognitionGatewayResult(status, local_result, decision)
