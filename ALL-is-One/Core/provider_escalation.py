"""Provider escalation policy decisions for Cognition 20.8.

The policy decides whether provider assistance may be requested.  It does
not select credentials, build provider payloads, transmit data or call a
model.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class EscalationReason(StrEnum):
    INSUFFICIENT_LOCAL_EVIDENCE = "insufficient_local_evidence"
    CONFLICTED_LOCAL_STATE = "conflicted_local_state"
    LANGUAGE_ASSISTANCE = "language_assistance"
    CREATIVE_ASSISTANCE = "creative_assistance"


class EscalationDataClass(StrEnum):
    PUBLIC = "public"
    NORMAL = "normal"
    PERSONAL = "personal"
    CONFIDENTIAL = "confidential"


class ProviderRoute(StrEnum):
    LOCAL = "local"
    REMOTE = "remote"


class ProviderEscalationStatus(StrEnum):
    ALLOWED = "allowed"
    CONSENT_REQUIRED = "consent_required"
    DENIED = "denied"


@dataclass(frozen=True, slots=True)
class ProviderEscalationRequest:
    reason: EscalationReason
    route: ProviderRoute
    data_class: EscalationDataClass
    provider_id: str
    model_id: str
    user_consent: bool = False

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.model_id.strip():
            raise ValueError("Provider escalation requires provider and model identifiers.")


@dataclass(frozen=True, slots=True)
class ProviderEscalationPolicy:
    allow_local: bool = True
    allow_remote: bool = True
    remote_allowed_data_classes: tuple[EscalationDataClass, ...] = (
        EscalationDataClass.PUBLIC,
        EscalationDataClass.NORMAL,
    )
    require_remote_consent: bool = True

    def __post_init__(self) -> None:
        if len(set(self.remote_allowed_data_classes)) != len(self.remote_allowed_data_classes):
            raise ValueError("Remote allowed data classes must be unique.")


@dataclass(frozen=True, slots=True)
class ProviderEscalationDecision:
    status: ProviderEscalationStatus
    reason: str
    provider_id: str
    model_id: str
    route: ProviderRoute

    @property
    def may_call_provider(self) -> bool:
        return self.status is ProviderEscalationStatus.ALLOWED

    @property
    def called_provider(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "reason": self.reason,
                "provider_id": self.provider_id,
                "model_id": self.model_id,
                "route": self.route.value,
                "may_call_provider": self.may_call_provider,
                "called_provider": False,
            }
        )


class ProviderEscalationPolicyService:
    def evaluate(
        self,
        request: ProviderEscalationRequest,
        *,
        policy: ProviderEscalationPolicy,
    ) -> ProviderEscalationDecision:
        if request.route is ProviderRoute.LOCAL:
            if not policy.allow_local:
                return self._decision(request, ProviderEscalationStatus.DENIED, "Local provider escalation is disabled.")
            return self._decision(request, ProviderEscalationStatus.ALLOWED, "Local provider assistance is allowed by policy.")

        if not policy.allow_remote:
            return self._decision(request, ProviderEscalationStatus.DENIED, "Remote provider escalation is disabled.")
        if request.data_class not in policy.remote_allowed_data_classes:
            return self._decision(request, ProviderEscalationStatus.DENIED, "The data class is not allowed on a remote route.")
        if policy.require_remote_consent and not request.user_consent:
            return self._decision(request, ProviderEscalationStatus.CONSENT_REQUIRED, "Explicit remote transmission consent is required.")
        return self._decision(request, ProviderEscalationStatus.ALLOWED, "Remote provider assistance is allowed by policy and consent.")

    @staticmethod
    def _decision(
        request: ProviderEscalationRequest,
        status: ProviderEscalationStatus,
        reason: str,
    ) -> ProviderEscalationDecision:
        return ProviderEscalationDecision(
            status, reason, request.provider_id, request.model_id, request.route
        )
