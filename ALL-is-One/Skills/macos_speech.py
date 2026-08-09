"""Core-governed request path for one local macOS voice preview."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.speech_integration import MacOSSpeechPreviewIntegration


@dataclass(frozen=True, slots=True)
class MacOSVoicePreviewRequest:
    """A selected installed voice; it is not arbitrary spoken content."""

    voice_name: str | None = None
    authentication: AuthenticationContext | None = None


@dataclass(frozen=True, slots=True)
class MacOSTextReadbackRequest:
    """One explicitly selected local text fragment for audible readback."""

    text: str
    voice_name: str | None = None
    rate: int = 175
    pitch: int = 50
    volume: int = 80
    authentication: AuthenticationContext | None = None


class MacOSSpeechSkill:
    """Propose and execute only a Core-approved local voice sample."""

    ACTION = "macos.speech.preview_voice"
    READBACK_ACTION = "macos.speech.read_text"
    # Long assistant answers must remain bounded, but 1,500 characters made
    # ordinary diagnostic and capability summaries silently unspeakable.
    MAX_READBACK_CHARACTERS = 12_000

    def propose(self, core: Core, request: MacOSVoicePreviewRequest) -> CoreDecision:
        capability = core.runtime.capabilities.get("speech_output")
        if capability is None or not capability.available:
            raise ValueError("macOS speech output is unavailable in Platform Discovery.")
        details = capability.details
        voices = tuple(item for item in details.get("voices", ()) if isinstance(item, dict))
        default_voice = details.get("default_voice", {})
        voice_name = request.voice_name or default_voice.get("name")
        if not isinstance(voice_name, str) or not voice_name.strip():
            raise ValueError("No installed default voice is available for local preview.")
        if not any(item.get("name") == voice_name for item in voices):
            raise ValueError("The requested voice is absent from Platform Discovery.")
        voice = next(item for item in voices if item.get("name") == voice_name)
        parameters = {"voice_name": voice_name}
        if isinstance(voice.get("engine_id"), str):
            parameters["engine_id"] = voice["engine_id"]
        if isinstance(voice.get("model_id"), str):
            parameters["model_id"] = voice["model_id"]
        return core.propose_operation(
            OperationRequest(
                self.ACTION,
                "skill.macos_speech",
                parameters,
                request.authentication,
            )
        )

    def propose_readback(self, core: Core, request: MacOSTextReadbackRequest) -> CoreDecision:
        """Propose a bounded, explicitly selected local text readback.

        The caller must provide the exact visible fragment. This method never
        obtains text from a provider, file, clipboard or another application.
        """
        capability = core.runtime.capabilities.get("speech_output")
        if capability is None or not capability.available:
            raise ValueError("macOS speech output is unavailable in Platform Discovery.")
        text = request.text.strip()
        if not text:
            raise ValueError("The selected local text is empty.")
        if len(text) > self.MAX_READBACK_CHARACTERS:
            raise ValueError(f"Selected local text exceeds {self.MAX_READBACK_CHARACTERS} characters.")
        details = capability.details
        voices = tuple(item for item in details.get("voices", ()) if isinstance(item, dict))
        default_voice = details.get("default_voice", {})
        voice_name = request.voice_name or default_voice.get("name")
        if not isinstance(voice_name, str) or not voice_name.strip():
            raise ValueError("No installed default voice is available for local readback.")
        if not any(item.get("name") == voice_name for item in voices):
            raise ValueError("The requested voice is absent from Platform Discovery.")
        if not 80 <= request.rate <= 260:
            raise ValueError("The speech rate must be between 80 and 260 words per minute.")
        if not 0 <= request.pitch <= 100:
            raise ValueError("The speech pitch must be between 0 and 100 percent.")
        if not 0 <= request.volume <= 100:
            raise ValueError("The speech volume must be between 0 and 100 percent.")
        voice = next(item for item in voices if item.get("name") == voice_name)
        parameters = {
            "voice_name": voice_name, "text": text, "rate": str(request.rate),
            "pitch": str(request.pitch), "volume": str(request.volume),
        }
        if isinstance(voice.get("engine_id"), str):
            parameters["engine_id"] = voice["engine_id"]
        if isinstance(voice.get("model_id"), str):
            parameters["model_id"] = voice["model_id"]
        return core.propose_operation(
            OperationRequest(
                self.READBACK_ACTION,
                "skill.macos_speech",
                parameters,
                request.authentication,
            )
        )

    @staticmethod
    def execute(
        core: Core,
        approved_action_id: str,
        integration: MacOSSpeechPreviewIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumed = core.consume_approved_action(approved_action_id)
        if consumed.approved_action is None:
            return consumed, None
        result = integration.execute(consumed.approved_action)
        core.record_action_execution(result)
        return consumed, result
