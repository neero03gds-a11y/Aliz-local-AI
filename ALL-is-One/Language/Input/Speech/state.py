"""Bounded transcript/delivery state machines. They neither record nor play audio."""
from dataclasses import dataclass, replace
from datetime import datetime
from enum import StrEnum
from threading import RLock
from Language.Contracts.pipeline import identifier
from Language.Multilingual.contracts import language_tag
from Language.contracts import StructuredLanguageInput, InputModality, InputFinality


class TranscriptFinality(StrEnum):
    PARTIAL = 'partial'
    FINAL = 'final'


class SpeechState(StrEnum):
    PREPARED = 'prepared'
    ACTIVE = 'active'
    PAUSED = 'paused'
    STOPPED = 'stopped'


class DeliveryStatus(StrEnum):
    PLANNED = 'planned'
    STARTED = 'started'
    INTERRUPTED = 'interrupted'
    DELIVERED = 'delivered'


@dataclass(frozen=True, slots=True)
class Transcript:
    session_id: str
    segment_id: str
    revision: int
    text: str
    finality: TranscriptFinality
    created_at: datetime
    source: str
    language: str = 'und'

    def __post_init__(self) -> None:
        for value in (self.session_id, self.segment_id, self.source):
            identifier(value)
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError('Transcript revision must be positive.')
        if not isinstance(self.text, str) or not self.text.strip() or len(self.text) > 32768:
            raise ValueError('Transcript must be bounded nonempty text.')
        if not isinstance(self.finality, TranscriptFinality) or not isinstance(self.created_at, datetime) or self.created_at.tzinfo is None:
            raise ValueError('Typed finality and aware timestamp required.')
        language_tag(self.language)

    def as_input(self, request_id: str) -> StructuredLanguageInput:
        if self.finality is not TranscriptFinality.FINAL:
            raise ValueError('Partial transcripts cannot enter the final meaning pipeline.')
        return StructuredLanguageInput(request_id, self.source, InputModality.VOICE_TRANSCRIPT, self.text, self.session_id, input_id=self.segment_id, created_at=self.created_at, requested_at=self.created_at, finality=InputFinality.FINAL)


@dataclass(frozen=True, slots=True)
class ResponseDelivery:
    delivery_id: str
    session_id: str
    plan_id: str
    planned_characters: int
    delivered_characters: int = 0
    status: DeliveryStatus = DeliveryStatus.PLANNED

    def __post_init__(self) -> None:
        for value in (self.delivery_id, self.session_id, self.plan_id):
            identifier(value)
        if type(self.planned_characters) is not int or type(self.delivered_characters) is not int or not 1 <= self.planned_characters <= 32768 or not 0 <= self.delivered_characters <= self.planned_characters:
            raise ValueError('Invalid delivery character bounds.')
        if not isinstance(self.status, DeliveryStatus):
            raise ValueError('Typed delivery status required.')
        if self.status is DeliveryStatus.PLANNED and self.delivered_characters:
            raise ValueError('Planned output has not been delivered.')
        if self.status is DeliveryStatus.DELIVERED and self.delivered_characters != self.planned_characters:
            raise ValueError('Complete delivery requires explicit complete progress.')

    @property
    def independently_verified(self) -> bool:
        return False


class SpeechStateService:
    MAX_SESSIONS = 8
    MAX_SEGMENTS = 32
    MAX_DELIVERIES = 32

    def __init__(self) -> None:
        self._ready = False
        self._sessions: dict[str, SpeechState] = {}
        self._segments: dict[str, dict[str, Transcript]] = {}
        self._consumed: dict[str, set[str]] = {}
        self._deliveries: dict[str, ResponseDelivery] = {}
        self._lock = RLock()

    def start(self) -> None:
        with self._lock:
            self._ready = True

    def stop(self) -> None:
        with self._lock:
            self._ready = False
            self._sessions.clear()
            self._segments.clear()
            self._consumed.clear()
            self._deliveries.clear()

    def diagnostic(self) -> dict[str, object]:
        with self._lock:
            return {'ready': self._ready, 'session_count': len(self._sessions), 'retained_transcript_count': sum(len(s) for s in self._segments.values()), 'delivery_count': len(self._deliveries), 'records_audio': False, 'plays_audio': False, 'persistent': False}

    def _require_ready(self) -> None:
        if not self._ready:
            raise RuntimeError('Speech service is stopped.')

    def open(self, session_id: str) -> SpeechState:
        identifier(session_id)
        with self._lock:
            self._require_ready()
            if session_id in self._sessions:
                raise ValueError('Session already exists; close before reuse.')
            if len(self._sessions) >= self.MAX_SESSIONS:
                raise ValueError('Speech session limit reached.')
            self._sessions[session_id] = SpeechState.PREPARED
            self._segments[session_id] = {}
            self._consumed[session_id] = set()
            return SpeechState.PREPARED

    def close(self, session_id: str) -> None:
        with self._lock:
            self._require_ready()
            self._sessions.pop(session_id, None)
            self._segments.pop(session_id, None)
            self._consumed.pop(session_id, None)
            self._deliveries = {k: v for k, v in self._deliveries.items() if v.session_id != session_id}

    def transition(self, session_id: str, target: SpeechState) -> SpeechState:
        with self._lock:
            self._require_ready()
            if not isinstance(target, SpeechState):
                raise ValueError('Typed speech state required.')
            current = self._sessions[session_id]
            allowed = {SpeechState.PREPARED: (SpeechState.ACTIVE, SpeechState.STOPPED), SpeechState.ACTIVE: (SpeechState.PAUSED, SpeechState.STOPPED), SpeechState.PAUSED: (SpeechState.ACTIVE, SpeechState.STOPPED), SpeechState.STOPPED: ()}
            if target not in allowed[current]:
                raise ValueError('Invalid speech state transition.')
            self._sessions[session_id] = target
            if target is SpeechState.STOPPED:
                self._segments[session_id].clear()
            if target in (SpeechState.PAUSED, SpeechState.STOPPED):
                for key, delivery in tuple(self._deliveries.items()):
                    if delivery.session_id == session_id and delivery.status in (DeliveryStatus.PLANNED, DeliveryStatus.STARTED):
                        self._deliveries[key] = replace(delivery, status=DeliveryStatus.INTERRUPTED)
            return target

    def submit(self, transcript: Transcript) -> None:
        if not isinstance(transcript, Transcript):
            raise TypeError('Typed transcript required.')
        with self._lock:
            self._require_ready()
            session_id = transcript.session_id
            if self._sessions.get(session_id) is not SpeechState.ACTIVE:
                raise ValueError('Transcripts require an active matching speech session.')
            records = self._segments[session_id]
            if transcript.segment_id in self._consumed[session_id]:
                raise ValueError('Segment already consumed.')
            old = records.get(transcript.segment_id)
            if old is not None:
                if old.finality is TranscriptFinality.FINAL or transcript.revision != old.revision + 1 or transcript.source != old.source or transcript.created_at < old.created_at:
                    raise ValueError('Final/stale/source-changing transcript update rejected.')
            elif transcript.revision != 1 or len(records) + len(self._consumed[session_id]) >= self.MAX_SEGMENTS:
                raise ValueError('Invalid first revision or segment limit reached.')
            records[transcript.segment_id] = transcript

    def take_final(self, session_id: str, segment_id: str, *, request_id: str) -> StructuredLanguageInput:
        with self._lock:
            self._require_ready()
            if self._sessions.get(session_id) is not SpeechState.ACTIVE:
                raise ValueError('Final transcript consumption requires active session.')
            transcript = self._segments[session_id][segment_id]
            language_input = transcript.as_input(request_id)
            del self._segments[session_id][segment_id]
            self._consumed[session_id].add(segment_id)
            return language_input

    def plan_delivery(self, delivery: ResponseDelivery) -> None:
        if not isinstance(delivery, ResponseDelivery) or delivery.status is not DeliveryStatus.PLANNED:
            raise ValueError('New delivery must be a typed planned record.')
        with self._lock:
            self._require_ready()
            if self._sessions.get(delivery.session_id) is not SpeechState.ACTIVE or delivery.delivery_id in self._deliveries or len(self._deliveries) >= self.MAX_DELIVERIES:
                raise ValueError('Invalid or full delivery session.')
            self._deliveries[delivery.delivery_id] = delivery

    def delivery(self, delivery_id: str) -> ResponseDelivery:
        with self._lock:
            self._require_ready()
            return self._deliveries[delivery_id]

    def report_delivery(self, delivery_id: str, delivered_characters: int, *, finished: bool = False) -> ResponseDelivery:
        if type(finished) is not bool:
            raise ValueError('Explicit finished flag required.')
        with self._lock:
            self._require_ready()
            old = self._deliveries[delivery_id]
            if self._sessions.get(old.session_id) is not SpeechState.ACTIVE or old.status not in (DeliveryStatus.PLANNED, DeliveryStatus.STARTED):
                raise ValueError('Delivery cannot progress after interruption or completion.')
            if type(delivered_characters) is not int or delivered_characters < old.delivered_characters:
                raise ValueError('Delivery progress must be monotonic.')
            new = replace(old, delivered_characters=delivered_characters, status=DeliveryStatus.DELIVERED if finished else DeliveryStatus.STARTED)
            self._deliveries[delivery_id] = new
            return new

    def interrupt(self, delivery_id: str) -> ResponseDelivery:
        with self._lock:
            self._require_ready()
            old = self._deliveries[delivery_id]
            if old.status not in (DeliveryStatus.PLANNED, DeliveryStatus.STARTED):
                raise ValueError('Delivery is already terminal.')
            new = replace(old, status=DeliveryStatus.INTERRUPTED)
            self._deliveries[delivery_id] = new
            return new
