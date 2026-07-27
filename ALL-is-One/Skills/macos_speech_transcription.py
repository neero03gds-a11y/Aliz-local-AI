"""Core-governed, one-shot macOS speech transcription."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.speech_transcription_integration import (
    MacOSSpeechTranscriptionIntegration,
    SpeechTranscriptionResult,
)


@dataclass(frozen=True, slots=True)
class MacOSSpeechTranscriptionRequest:
    """The selected locale for one explicit, bounded voice turn."""

    locale: str = "hu_HU"
    authentication: AuthenticationContext | None = None


class MacOSSpeechTranscriptionSkill:
    """Request one transcript, never background listening or durable storage."""

    ACTION = "macos.speech.transcribe_once"

    def propose(self, core: Core, request: MacOSSpeechTranscriptionRequest) -> CoreDecision:
        capability = core.runtime.capabilities.get("speech_input")
        if capability is None:
            raise ValueError("macOS speech input facts are unavailable in Platform Discovery.")
        details = capability.details
        if details.get("status") != "ready_for_explicit_integration" or not capability.available:
            raise ValueError("macOS speech input is not authorized and ready for one explicit transcription.")
        if request.locale not in details.get("supported_locales", ()):
            raise ValueError("The requested speech-input locale is not supported by macOS.")
        return core.propose_operation(
            OperationRequest(self.ACTION, "skill.macos_speech_transcription", {"locale": request.locale}, request.authentication)
        )

    @staticmethod
    def execute(
        core: Core,
        approved_action_id: str,
        integration: MacOSSpeechTranscriptionIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None, SpeechTranscriptionResult | None]:
        consumed = core.consume_approved_action(approved_action_id)
        if consumed.approved_action is None:
            return consumed, None, None
        execution, transcript = integration.execute(consumed.approved_action)
        core.record_action_execution(execution)
        return consumed, execution, transcript
