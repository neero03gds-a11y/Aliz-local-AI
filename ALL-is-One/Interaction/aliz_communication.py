"""Surface adapter for the shared conversation path. It never dispatches requests.

An existing UI/controller displays prepare_message()/prepare_interpretation()
output, explicitly invokes the existing Core boundary, then supplies its response.
Native capture/playback retain their existing separate permission flows.
"""
from __future__ import annotations

from threading import RLock

from Core.user_interaction import (
    UserCommunicationMode, UserInteractionKind, UserInteractionRequest, UserInteractionResponse,
)
from Interaction.voice_capture import VoiceTranscriptSegment
from Language.contracts import InputModality
from Language.Input.Speech import Transcript, TranscriptFinality, SpeechState


class AlizCommunicationGateway:
    def __init__(self, session):
        self._session = session
        self._requests = {}
        self._segments = {}
        self._lock = RLock()

    @classmethod
    def open(cls, core, authentication, *, project_id=None, duration_seconds=1800):
        return cls(core.open_aliz_communication(authentication,
            project_id=project_id, duration_seconds=duration_seconds))

    @property
    def conversation(self):
        return self._session

    def text(self, text: str):
        return self._session.submit_text(text)

    def speech_transition(self, target: SpeechState):
        return self._session.speech_transition(target)

    def native_segment(self, segment: VoiceTranscriptSegment):
        """Adapt an already captured native segment; never start a microphone."""
        if (not isinstance(segment, VoiceTranscriptSegment) or type(segment.sequence) is not int
                or segment.sequence < 1 or type(segment.final) is not bool):
            raise ValueError('Typed native segment and finality required.')
        with self._lock:
            revision, final = self._segments.get(segment.sequence, (0, False))
            if final:
                raise ValueError('Native segment was already finalized.')
            result = self._session.submit_transcript(Transcript(
                self._session.session_id, f'native-{segment.sequence}', revision + 1,
                segment.text, TranscriptFinality.FINAL if segment.final else TranscriptFinality.PARTIAL,
                segment.created_at, 'native_speech_adapter', 'hu'))
            self._segments[segment.sequence] = (revision + 1, segment.final)
            return result

    def prepare_message(self, request_id: str, *, provider_id: str | None = None,
                        model: str | None = None, approve_remote_transmission: bool = False):
        """Return the existing interaction contract for review; zero API calls."""
        with self._lock:
            turn = self._session.turn(request_id)
            if request_id in self._requests or turn.reply is not None:
                raise ValueError('Message already prepared or completed.')
            request = UserInteractionRequest(
                UserInteractionKind.MESSAGE, provider_id=provider_id, model=model,
                approve_remote_transmission=approve_remote_transmission,
                user_text=turn.source.text, source='aliz_communication',
                conversation_id=self._session.session_id,
                communication_mode=(UserCommunicationMode.WRITE if turn.source.modality is InputModality.TEXT
                                    else UserCommunicationMode.CONVERSATION),
                id=turn.source.request_id, requested_at=turn.source.created_at)
            self._requests[request_id] = (request.kind, self._session.dialogue().revision)
            return request

    def complete_message(self, response: UserInteractionResponse):
        """Connect an existing Core reply to text presentation and optional speech."""
        if not isinstance(response, UserInteractionResponse):
            raise TypeError('Typed interaction response required.')
        with self._lock:
            kind, revision = self._requests[response.request_id]
            if response.kind is not kind:
                raise ValueError('Response kind does not match the pending message.')
            if self._session.dialogue().revision != revision:
                raise ValueError('Dialogue changed while the message was pending.')
            plan = self._session.record_reply(response.request_id, text=response.human_message,
                origin='reported_core_interaction')
            del self._requests[response.request_id]
            return plan

    def close(self):
        with self._lock:
            self._requests.clear()
            self._segments.clear()
            self._session.close()
