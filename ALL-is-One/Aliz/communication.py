"""Bounded local conversation joining Language, Dialogue, Speech and scoped Memory.

No microphone, playback, provider calls, automatic remembering or persistence.
Core supplies a shared lock and a live owner/device/session authorization guard.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from functools import wraps
from time import monotonic
from uuid import uuid4

from Language.contracts import InputModality, StructuredLanguageInput, ResponsePlan
from Language.Dialogue.state import DialogueField, DialogueSnapshot, OpenQuestion
from Language.Input.Normalization import normalize
from Language.Input.Speech import Transcript, TranscriptFinality, SpeechState, ResponseDelivery
from Language.Runtime.pipeline import PipelineResult
from Language.Generation.Planning.meaning import ContentResponsePlan, ResponseMeaning
from Language.Generation.MeaningDiff.semantic import RoundTripReading
from Language.Generation.Realization.controlled import ControlledResponse
from Memory.contracts import MemoryKind


def _active(method):
    @wraps(method)
    def guarded(self, *args, **kwargs):
        with self._lock:
            self._check()
            return method(self, *args, **kwargs)
    return guarded


@dataclass(frozen=True, slots=True)
class CommunicationTurn:
    source: StructuredLanguageInput
    dialogue: DialogueSnapshot
    local_pipeline: PipelineResult
    interpretation: object | None = None
    reply: ResponsePlan | None = None
    controlled_response: ControlledResponse | None = None


class AlizCommunicationSession:
    MAX_TURNS = 32

    def __init__(self, *, language, workspace, require_authorized, lock,
                 prepare_interpretation, consume_interpretation, on_close,
                 duration_seconds: int = 1800):
        if type(duration_seconds) is not int or not 30 <= duration_seconds <= 3600:
            raise ValueError('Conversation lifetime must be 30–3600 seconds.')
        self._lock = lock
        self._guard = require_authorized
        self._language = language
        self._workspace = workspace
        self._prepare_interpretation = prepare_interpretation
        self._consume_interpretation = consume_interpretation
        self._on_close = on_close
        self._id = str(uuid4())
        self._expires = monotonic() + duration_seconds
        self._closed = False
        self._turns: dict[str, CommunicationTurn] = {}
        self._interpretation_requests = {}
        self._content_plans: dict[str, ContentResponsePlan] = {}
        self._remembered = {}
        self._delivery_ids = set()
        self._speech_state = SpeechState.PREPARED
        self._guard()
        language.dialogue.open(self._id)
        try:
            language.speech.open(self._id)
        except Exception:
            language.dialogue.close(self._id)
            raise

    @property
    def session_id(self) -> str:
        return self._id

    def _check(self):
        self.expire_if_due()
        if self._closed:
            raise RuntimeError('Communication session is closed or expired.')
        self._guard()

    def expire_if_due(self) -> None:
        """Lazy expiry: no timer, polling worker or background task."""
        with self._lock:
            if not self._closed and monotonic() >= self._expires:
                self.close()

    def close(self) -> None:
        """Local erasure is always allowed, including during Core shutdown."""
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._turns.clear()
            self._interpretation_requests.clear()
            self._content_plans.clear()
            self._remembered.clear()
            self._delivery_ids.clear()
            self._language.dialogue.close(self._id)
            self._language.speech.close(self._id)
            self._on_close(self._id)

    @_active
    def diagnostic(self) -> dict[str, object]:
        return {'session_id': self._id, 'turn_count': len(self._turns),
                'dialogue_revision': self._language.dialogue.get(self._id).revision,
                'speech_state': self._speech_state.value, 'delivery_count': len(self._delivery_ids),
                'transient': True, 'automatic_memory_write': False,
                'automatic_api_call': False, 'captures_audio': False, 'plays_audio': False}

    def _capacity(self):
        if len(self._turns) >= self.MAX_TURNS:
            raise ValueError('Turn limit reached; close this session and open a new one.')

    def _accept(self, source: StructuredLanguageInput) -> CommunicationTurn:
        self._capacity()
        normalize(source)  # Validate bounds before changing dialogue state.
        state = self._language.dialogue.get(self._id)
        state = self._language.dialogue.put_field(self._id,
            DialogueField('last_input', source.input_id, source.input_id),
            expected_revision=state.revision).state
        result = self._language.process_input(source, context=state)
        turn = CommunicationTurn(source, state, result)
        self._turns[source.request_id] = turn
        return turn

    @_active
    def submit_text(self, text: str) -> CommunicationTurn:
        return self._accept(StructuredLanguageInput(
            str(uuid4()), 'communication_text', InputModality.TEXT, text,
            conversation_id=self._id))

    @_active
    def speech_transition(self, target: SpeechState) -> SpeechState:
        self._speech_state = self._language.speech.transition(self._id, target)
        return self._speech_state

    @_active
    def submit_transcript(self, transcript: Transcript) -> CommunicationTurn | None:
        if not isinstance(transcript, Transcript) or transcript.session_id != self._id:
            raise ValueError('Transcript must belong to this conversation.')
        self._capacity()
        self._language.speech.submit(transcript)
        if transcript.finality is TranscriptFinality.PARTIAL:
            return None
        source = self._language.speech.take_final(self._id, transcript.segment_id, request_id=str(uuid4()))
        return self._accept(source)

    @_active
    def turn(self, request_id: str) -> CommunicationTurn:
        return self._turns[request_id]

    def _current_turn(self, request_id: str) -> CommunicationTurn:
        turn = self._turns[request_id]
        if turn.dialogue.revision != self._language.dialogue.get(self._id).revision:
            raise ValueError('Dialogue changed; prepare a new turn before using this response.')
        return turn

    @_active
    def prepare_interpretation(self, request_id: str, *, provider_id: str, model: str, language: str = 'hu'):
        turn = self._current_turn(request_id)
        request = self._prepare_interpretation(turn.source, provider_id=provider_id, model=model, language=language)
        if request_id in self._interpretation_requests or turn.interpretation is not None:
            raise ValueError('Interpretation already prepared or consumed for this turn.')
        self._interpretation_requests[request_id] = (request, language)
        return request  # Display this exact payload; it is NOT sent here.

    @_active
    def consume_interpretation(self, request_id: str, response):
        turn = self._current_turn(request_id)
        request, language = self._interpretation_requests[request_id]
        result = self._consume_interpretation(turn.source, request, response, language=language)
        self._turns[request_id] = replace(turn, interpretation=result)
        del self._interpretation_requests[request_id]
        return result

    @_active
    def dialogue(self) -> DialogueSnapshot:
        return self._language.dialogue.get(self._id)

    @_active
    def ask(self, request_id: str, *, field_name: str, question_id: str, expected_revision: int):
        turn = self._current_turn(request_id)
        if turn.reply is not None:
            raise ValueError('Start a new turn after recording a reply.')
        state = self._language.dialogue.ask(self._id,
            OpenQuestion(question_id, field_name, turn.source.input_id), expected_revision=expected_revision)
        self._interpretation_requests.pop(request_id, None)
        self._content_plans.pop(request_id, None)
        self._turns[request_id] = replace(turn, dialogue=state, interpretation=None,
            local_pipeline=self._language.process_input(turn.source, context=state))
        return state

    @_active
    def set_field(self, request_id: str, *, name: str, value: str,
                  expected_revision: int, question_id: str | None = None):
        turn = self._turns[request_id]
        state = self._language.dialogue.get(self._id)
        if turn.reply is not None or not any(f.name == 'last_input' and f.source_input_id == turn.source.input_id for f in state.fields):
            raise ValueError('Dialogue changes require the latest unanswered turn.')
        field = DialogueField(name, value, turn.source.input_id)
        if name == 'last_input':
            raise ValueError('last_input is maintained by the communication service.')
        if question_id is None:
            result = self._language.dialogue.put_field(self._id, field, expected_revision=expected_revision)
        else:
            result = self._language.dialogue.answer(self._id, question_id, field, expected_revision=expected_revision)
        self._interpretation_requests.pop(request_id, None)
        self._content_plans.pop(request_id, None)
        self._turns[request_id] = replace(turn, dialogue=result.state,
            local_pipeline=self._language.process_input(turn.source, context=result.state),
            interpretation=None)
        return result

    @_active
    def record_reply(self, request_id: str, *, text: str, origin: str) -> ResponsePlan:
        turn = self._current_turn(request_id)
        if turn.reply is not None:
            raise ValueError('Reply already recorded for this turn.')
        if request_id in self._content_plans:
            raise ValueError('A planned response must pass the controlled generation gate.')
        if not isinstance(text, str) or not 1 <= len(text) <= 32768:
            raise ValueError('Reply must be bounded text.')
        plan, _ = self._language.prepare_response(request_id=request_id, text=text, origin=origin)
        self._turns[request_id] = replace(turn, reply=plan)
        return plan

    @_active
    def plan_reply_content(self, request_id: str, meaning: ResponseMeaning) -> ContentResponsePlan:
        """Freeze content before accepting any candidate formulation for this turn."""
        turn = self._current_turn(request_id)
        if turn.reply is not None or request_id in self._content_plans:
            raise ValueError('Response content is already planned or delivered.')
        plan = self._language.plan_response_content(request_id=request_id, meaning=meaning)
        self._content_plans[request_id] = plan
        return plan

    @_active
    def record_controlled_reply(self, request_id: str, *, content_plan_id: str,
                                candidate_text: str | None = None,
                                reading: RoundTripReading | None = None) -> ControlledResponse:
        turn = self._current_turn(request_id)
        if turn.reply is not None:
            raise ValueError('Reply already recorded for this turn.')
        plan = self._content_plans.get(request_id)
        if plan is None or plan.plan_id != content_plan_id:
            raise ValueError('Response must use this turn\'s frozen content plan.')
        result = self._language.realize_response_content(plan, candidate_text=candidate_text, reading=reading)
        self._turns[request_id] = replace(turn, reply=result.plan, controlled_response=result)
        self._content_plans.pop(request_id)
        return result

    @_active
    def plan_speech_reply(self, request_id: str) -> ResponseDelivery:
        turn = self._current_turn(request_id)
        if turn.reply is None:
            raise ValueError('Record a visible reply before planning speech delivery.')
        if any(self._language.speech.delivery(i).plan_id == turn.reply.plan_id for i in self._delivery_ids):
            raise ValueError('Speech delivery was already planned for this reply.')
        delivery = ResponseDelivery(str(uuid4()), self._id, turn.reply.plan_id, len(turn.reply.text))
        self._language.speech.plan_delivery(delivery)
        self._delivery_ids.add(delivery.delivery_id)
        return delivery  # Native playback still needs its existing authorization path.

    @_active
    def report_delivery(self, delivery_id: str, delivered_characters: int, *, finished: bool = False):
        if delivery_id not in self._delivery_ids:
            raise ValueError('Delivery belongs to another conversation.')
        return self._language.speech.report_delivery(delivery_id, delivered_characters, finished=finished)

    @_active
    def interrupt_delivery(self, delivery_id: str):
        if delivery_id not in self._delivery_ids:
            raise ValueError('Delivery belongs to another conversation.')
        return self._language.speech.interrupt(delivery_id)

    @_active
    def remember(self, request_id: str, *, summary: str, kind: MemoryKind = MemoryKind.EPISODIC):
        """Explicit owner-supplied summary; reported, scoped, non-canonical memory."""
        turn = self._turns[request_id]
        if request_id in self._remembered:
            raise ValueError('Turn already remembered; correct or forget the memory explicitly.')
        if not isinstance(summary, str) or not summary.strip() or len(summary) > 4096:
            raise ValueError('A bounded, explicitly reviewed summary is required.')
        references = (f'conversation:{self._id}:input:{turn.source.input_id}',)
        if turn.reply is not None:
            references += (f'reported_reply:{turn.reply.plan_id}',)
        entry = self._workspace.add_memory(kind=kind, summary=summary,
            source_references=references, created_at=datetime.now(timezone.utc))
        self._remembered[request_id] = entry.entry_id
        return entry

    @_active
    def recall(self, *, query: str, limit: int = 10):
        """Return current local scope matches; never append them to an AI prompt."""
        if not isinstance(query, str) or len(query) > 4096:
            raise ValueError('Bounded memory query required.')
        return self._workspace.retrieve_memory(query=query, limit=limit)

    @_active
    def forget(self, entry_id: str):
        return self._workspace.forget_memory(entry_id)
