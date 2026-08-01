"""Core-owned lifecycle and public boundary for cognition services."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from threading import RLock

from Core.ai_interaction import AIInteractionRequest
from Core.cognition_evidence import CognitionStatement
from Core.hybrid_cognition import HybridCognitionResult, HybridCognitionService
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.response_composition import ResponseLanguage
from Core.display_localization import DisplayLocale, localized_status_label


class CognitionServiceStatus(StrEnum):
    CREATED = "created"
    READY = "ready"
    DEGRADED = "degraded"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class CognitionServiceSnapshot:
    status: CognitionServiceStatus
    reason: str
    request_count: int

    @property
    def display_status(self) -> str:
        return localized_status_label(self.status)

    def display_status_for(self, locale: str | DisplayLocale) -> str:
        return localized_status_label(self.status, locale)


class CognitionServiceBoundary:
    """The only Core-facing entry point to the composed cognition pipeline."""

    def __init__(self, hybrid: HybridCognitionService | None) -> None:
        self._hybrid = hybrid
        self._status = CognitionServiceStatus.CREATED
        self._reason = "A kognitív szolgáltatás még nem indult el."
        self._request_count = 0
        self._lock = RLock()

    def start(self) -> CognitionServiceSnapshot:
        with self._lock:
            if self._status is CognitionServiceStatus.READY:
                return self.snapshot
            if self._hybrid is None:
                self._status = CognitionServiceStatus.DEGRADED
                self._reason = "A hibrid kognitív szolgáltatás nincs beállítva."
            else:
                self._status = CognitionServiceStatus.READY
                self._reason = "A kognitív szolgáltatás készen áll."
            return self.snapshot

    def stop(self) -> CognitionServiceSnapshot:
        with self._lock:
            self._status = CognitionServiceStatus.STOPPED
            self._reason = "A kognitív szolgáltatás leállt."
            return self.snapshot

    @property
    def snapshot(self) -> CognitionServiceSnapshot:
        with self._lock:
            return CognitionServiceSnapshot(self._status, self._reason, self._request_count)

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
        with self._lock:
            if self._status is not CognitionServiceStatus.READY or self._hybrid is None:
                raise RuntimeError("Kognitív kérés csak működésre kész szolgáltatásnak adható át.")
            self._request_count += 1
        return self._hybrid.respond(
            statements,
            escalation_request=escalation_request,
            policy=policy,
            ai_request=ai_request,
            model_version=model_version,
            language=language,
        )
