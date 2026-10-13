"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from dataclasses import replace
from datetime import datetime
from Core.ai_interaction import AIInteractionRequest, AIInteractionResponse
from Core.language_interpretation import LanguageInterpretationResult
from Core.interaction_session import InteractionSessionIntroduction, InteractionSessionSummary, InteractionSessionTurn
from Core.user_interaction import UserInteractionRequest, UserInteractionResponse
from Language import LanguagePreparation, MeaningDiff, ResponsePlan, StructuredLanguageInput, StructuredMeaning, InputModality
from Core.lifecycle_state import CoreState


class LanguageCoreFacade:
    def handle_user_interaction(self, request: UserInteractionRequest) -> UserInteractionResponse:
        """Handle an explicit surface-neutral request without granting adapter authority."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can handle user interactions only in READY state.")
            self._check_aliz_constitution_binding()
        input_diagnostic = None
        pipeline_diagnostic = None
        conversation = None
        if request.user_text is not None:
            with self._lock:
                conversation = self._aliz_communication_sessions.get(request.conversation_id)
                if conversation is not None:
                    turn = conversation.turn(request.id)
                    mode = "write" if turn.source.modality is InputModality.TEXT else "conversation"
                    if (request.user_text != turn.source.text or request.communication_mode.value != mode
                            or conversation.dialogue().revision != turn.dialogue.revision):
                        raise ValueError("Interaction no longer matches the current communication turn.")
                    prepared = LanguagePreparation(turn.source, StructuredMeaning(turn.source.input_id))
                    pipeline_diagnostic = dict(turn.local_pipeline.diagnostic())
                else:
                    # Closed communication handles must not silently fall back to legacy chat.
                    if request.source == "aliz_communication":
                        raise RuntimeError("Communication session is no longer available.")
                    prepared = self.prepare_language_input(
                        request_id=request.id, source=request.source,
                        communication_mode=request.communication_mode.value,
                        text=request.user_text, conversation_id=request.conversation_id,
                        requested_at=request.requested_at)
                    pipeline_diagnostic = dict(self._aliz_domains.process_language_input(prepared.input).diagnostic())
                input_diagnostic = dict(prepared.diagnostic())
        response = self._user_interactions.handle(self, request)
        with self._lock:
            if conversation is not None:
                try:
                    if self._aliz_communication_sessions.get(request.conversation_id) is not conversation:
                        raise RuntimeError("Communication session closed while response was pending.")
                    if conversation.dialogue().revision != turn.dialogue.revision:
                        raise RuntimeError("Communication context changed while response was pending.")
                except (RuntimeError, PermissionError):
                    self._user_interactions.clear_conversation(request.conversation_id)
                    raise
            if self._state is CoreState.READY:
                plan, meaning_diff = self.prepare_language_response(
                    request_id=request.id,
                    text=response.human_message,
                    origin=str(response.diagnostic.get("route", "user_interaction")),
                )
                language_diagnostic: dict[str, object] = {
                    "response": dict(plan.diagnostic()),
                    "meaning_diff": dict(meaning_diff.diagnostic()),
                }
                surface = self._aliz_domains.verify_response_surface(plan, expected_text=response.human_message)
                language_diagnostic["surface_verification"] = dict(surface.diagnostic())
            else:
                # A slow provider may finish after shutdown. Preserve its existing
                # result without reopening domains or retaining the completed turn.
                self._user_interactions.clear_temporary_references()
                language_diagnostic = {
                    "response": {"status": "not_prepared", "reason": "core_not_ready"},
                    "meaning_diff": {"status": "not_evaluated", "verified": False},
                }
        if input_diagnostic is not None:
            language_diagnostic["input"] = input_diagnostic
        if pipeline_diagnostic is not None:
            language_diagnostic["pipeline"] = pipeline_diagnostic
        return replace(
            response,
            diagnostic={**response.diagnostic, "aliz_language": language_diagnostic},
        )

    def prepare_language_interpretation(
        self, source: StructuredLanguageInput, *, provider_id: str,
        model: str, language: str = "hu",
    ) -> AIInteractionRequest:
        """Prepare a reviewable prompt locally; never invoke a provider.

        Display the exact request before a separately approved interact_ai call.
        Ordinary chat does not automatically enter this interpretation route.
        """
        with self._lock:
            self._require_language_interpretation_access()
            return self._language_interpretation.prepare(
                source, provider_id=provider_id, model=model, language=language)

    def consume_language_interpretation(
        self, source: StructuredLanguageInput, request: AIInteractionRequest,
        response: AIInteractionResponse, *, language: str = "hu",
    ) -> LanguageInterpretationResult:
        """Feed an existing response to language stages, with zero API calls.

        This validates data bindings, not provider authenticity or permission.
        No canonical writes, decisions, actions or follow-up calls occur here.
        """
        with self._lock:
            self._require_language_interpretation_access()
            return self._language_interpretation.consume(source, request, response, language=language)

    def prepare_language_input(
        self,
        *,
        request_id: str,
        source: str,
        communication_mode: str,
        text: str,
        conversation_id: str | None = None,
        requested_at: datetime | None = None,
    ) -> LanguagePreparation:
        """Create one transient, uninterpreted Language envelope."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Language preparation requires READY Core state.")
        return self._aliz_domains.prepare_language_input(
            request_id=request_id,
            source=source,
            communication_mode=communication_mode,
            text=text,
            conversation_id=conversation_id,
            requested_at=requested_at,
        )

    def prepare_language_response(
        self, *, request_id: str, text: str, origin: str
    ) -> tuple[ResponsePlan, MeaningDiff]:
        """Describe one existing response without rewriting or interpreting it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Language response preparation requires READY Core state.")
        return self._aliz_domains.prepare_language_response(
            request_id=request_id, text=text, origin=origin
        )

    def plan_response_content(self, *, request_id: str, meaning):
        """Freeze explicit content locally; never derive it from an AI callback."""
        with self._lock:
            self._require_language_interpretation_access()
            return self._aliz_domains.plan_response_content(request_id=request_id, meaning=meaning)

    def realize_response_content(self, plan, *, candidate_text: str | None = None, reading=None):
        """Compare a supplied round-trip and select a safe local content display."""
        with self._lock:
            self._require_language_interpretation_access()
            return self._aliz_domains.realize_response_content(plan, candidate_text=candidate_text, reading=reading)

    def open_interaction_session(
        self, *, provider_id: str, model: str, source: str
    ) -> InteractionSessionIntroduction:
        """Open an explicit, local session with Core-authored identity and AI attribution."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can open interaction sessions only in READY state.")
        if self.is_remote_provider(provider_id):
            raise RuntimeError("Remote providers currently support explicit one-turn interactions only.")
        return self._interaction_sessions.open(self, provider_id=provider_id, model=model, source=source)

    def continue_interaction_session(self, session_id: str, user_message: str) -> InteractionSessionTurn:
        """Obtain one attributed AI contribution for an active ephemeral session."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can continue interaction sessions only in READY state.")
        return self._interaction_sessions.respond(self, session_id, user_message)

    def close_interaction_session(self, session_id: str) -> InteractionSessionSummary:
        """Close one session and discard its temporary conversation context."""
        return self._interaction_sessions.close(session_id)
