"""Presentation-neutral interaction contract for cognition outcomes."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.cognition_escalation_gateway import CognitionGatewayResult, CognitionGatewayStatus
from Core.origin_attribution import CognitionOriginKind
from Core.response_composition import ResponseLanguage, ResponseSegmentKind
from Core.display_localization import (
    DisplayLocale,
    localized_action_label,
    localized_status_label,
)


class CognitionUserAction(StrEnum):
    NONE = "none"
    REMOTE_CONSENT = "remote_consent"
    ADDITIONAL_CONTEXT = "additional_context"
    REVIEW = "review"
    RETRY = "retry"


class CognitionInteractionStatus(StrEnum):
    ANSWER = "answer"
    WAITING_FOR_CONSENT = "waiting_for_consent"
    PROVIDER_HANDOFF_READY = "provider_handoff_ready"
    NEEDS_CONTEXT = "needs_context"
    NEEDS_REVIEW = "needs_review"
    PROVIDER_FAILED = "provider_failed"


@dataclass(frozen=True, slots=True)
class CognitionResponseSegmentView:
    kind: ResponseSegmentKind
    confidence: float


@dataclass(frozen=True, slots=True)
class CognitionInteractionView:
    status: CognitionInteractionStatus
    message: str
    segments: tuple[CognitionResponseSegmentView, ...]
    origin_kinds: tuple[CognitionOriginKind, ...]
    required_user_action: CognitionUserAction
    response_id: str | None
    locale: DisplayLocale = DisplayLocale.HUNGARIAN

    def __post_init__(self) -> None:
        if not self.message.strip():
            raise ValueError("Cognition interaction views require a message.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "status_label": localized_status_label(self.status, self.locale),
                "segment_kinds": tuple(segment.kind.value for segment in self.segments),
                "segment_count": len(self.segments),
                "origin_kinds": tuple(kind.value for kind in self.origin_kinds),
                "required_user_action": self.required_user_action.value,
                "required_user_action_label": localized_action_label(
                    self.required_user_action, self.locale
                ),
                "response_id": self.response_id,
            }
        )


class CognitionInteractionContractService:
    def build(
        self,
        gateway: CognitionGatewayResult,
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
        origin_kinds: tuple[CognitionOriginKind, ...] = (CognitionOriginKind.SYSTEM,),
    ) -> CognitionInteractionView:
        local = gateway.local_result
        if gateway.status is CognitionGatewayStatus.LOCAL_COMPLETE and local.response:
            return CognitionInteractionView(
                CognitionInteractionStatus.ANSWER,
                local.response.text,
                tuple(
                    CognitionResponseSegmentView(segment.kind, segment.confidence)
                    for segment in local.response.segments
                ),
                _unique_origins(origin_kinds),
                CognitionUserAction.NONE,
                local.response.response_id,
                _display_locale(language),
            )
        if gateway.status is CognitionGatewayStatus.CONSENT_REQUIRED:
            return self._state(
                CognitionInteractionStatus.WAITING_FOR_CONSENT,
                language,
                "remote_consent",
                CognitionUserAction.REMOTE_CONSENT,
                origin_kinds,
            )
        if gateway.status is CognitionGatewayStatus.PROVIDER_HANDOFF_ALLOWED:
            return self._state(
                CognitionInteractionStatus.PROVIDER_HANDOFF_READY,
                language,
                "provider_ready",
                CognitionUserAction.NONE,
                origin_kinds,
            )
        if local.response is not None:
            return self._state(
                CognitionInteractionStatus.NEEDS_REVIEW,
                language,
                "review",
                CognitionUserAction.REVIEW,
                origin_kinds,
            )
        return self._state(
            CognitionInteractionStatus.NEEDS_CONTEXT,
            language,
            "context",
            CognitionUserAction.ADDITIONAL_CONTEXT,
            origin_kinds,
        )

    def provider_failure(
        self,
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> CognitionInteractionView:
        return self._state(
            CognitionInteractionStatus.PROVIDER_FAILED,
            language,
            "provider_failed",
            CognitionUserAction.RETRY,
            (CognitionOriginKind.AI,),
        )

    @staticmethod
    def _state(status, language, message_key, action, origins):
        return CognitionInteractionView(
            status,
            _MESSAGES[language][message_key],
            (),
            _unique_origins(origins),
            action,
            None,
            _display_locale(language),
        )


def _unique_origins(origins: tuple[CognitionOriginKind, ...]) -> tuple[CognitionOriginKind, ...]:
    return tuple(sorted(set(origins), key=lambda item: item.value))


def _display_locale(language: ResponseLanguage) -> DisplayLocale:
    return (
        DisplayLocale.ENGLISH
        if language is ResponseLanguage.ENGLISH
        else DisplayLocale.HUNGARIAN
    )


_MESSAGES = {
    ResponseLanguage.HUNGARIAN: {
        "remote_consent": "A válaszhoz távoli AI-segítség kérhető; az adattovábbításhoz jóváhagyás szükséges.",
        "provider_ready": "A helyi bizonyíték nem elegendő; az engedélyezett AI-segítség előkészítve.",
        "review": "A helyi válasz forrásellenőrzése eltérést talált; felülvizsgálat szükséges.",
        "context": "A válaszhoz nincs elegendő ellenőrzött helyi információ.",
        "provider_failed": "Az AI-szolgáltató nem adott használható választ. Később újrapróbálható.",
    },
    ResponseLanguage.ENGLISH: {
        "remote_consent": "Remote AI assistance may help; approval is required before transmitting data.",
        "provider_ready": "Local evidence is insufficient; approved AI assistance is ready for handoff.",
        "review": "Local response traceability requires review.",
        "context": "There is not enough verified local information to answer.",
        "provider_failed": "The AI provider did not return a usable response. You can retry later.",
    },
}
