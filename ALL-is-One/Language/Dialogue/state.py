"""Explicit bounded dialogue state; no implicit transcript or persistent memory."""
from dataclasses import dataclass, replace
from threading import RLock
from Language.Contracts.pipeline import identifier


@dataclass(frozen=True, slots=True)
class DialogueField:
    name: str
    value: str
    source_input_id: str
    dependencies: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        identifier(self.name)
        identifier(self.source_input_id)
        if not isinstance(self.value, str) or not self.value.strip() or len(self.value) > 2048:
            raise ValueError('Dialogue field requires a bounded value.')
        dependencies = tuple(self.dependencies)
        if len(dependencies) > 16 or len(set(dependencies)) != len(dependencies):
            raise ValueError('Dependencies must be bounded and unique.')
        for item in dependencies:
            identifier(item)
        object.__setattr__(self, 'dependencies', dependencies)


@dataclass(frozen=True, slots=True)
class OpenQuestion:
    question_id: str
    field_name: str
    source_input_id: str
    attempts: int = 0

    def __post_init__(self) -> None:
        for value in (self.question_id, self.field_name, self.source_input_id):
            identifier(value)
        if type(self.attempts) is not int or not 0 <= self.attempts <= 3:
            raise ValueError('Clarification attempts are bounded at three.')


@dataclass(frozen=True, slots=True)
class DialogueSnapshot:
    session_id: str
    revision: int = 1
    fields: tuple[DialogueField, ...] = ()
    questions: tuple[OpenQuestion, ...] = ()
    topics: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        identifier(self.session_id)
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError('Dialogue revision must be positive.')
        for key, bound, kind in (('fields', 32, DialogueField), ('questions', 16, OpenQuestion), ('topics', 8, str)):
            items = tuple(getattr(self, key))
            if len(items) > bound or any(not isinstance(item, kind) for item in items):
                raise ValueError('Dialogue collection violates type or bound.')
            object.__setattr__(self, key, items)
        if len({f.name for f in self.fields}) != len(self.fields) or len({q.question_id for q in self.questions}) != len(self.questions):
            raise ValueError('Duplicate dialogue identifiers.')
        if len(set(self.topics)) != len(self.topics):
            raise ValueError('Duplicate topics.')
        for topic in self.topics:
            identifier(topic)


@dataclass(frozen=True, slots=True)
class RepairResult:
    before_revision: int
    state: DialogueSnapshot
    invalidated_dependencies: tuple[str, ...]
    source_input_id: str
    # Not an action, authorization update, or canonical knowledge mutation.


class DialogueStateService:
    MAX_SESSIONS = 16

    def __init__(self) -> None:
        self._states: dict[str, DialogueSnapshot] = {}
        self._ready = False
        self._lock = RLock()

    def start(self) -> None:
        with self._lock:
            if not self._ready:
                self._states.clear()
            self._ready = True

    def stop(self) -> None:
        with self._lock:
            self._ready = False
            self._states.clear()

    def _require_ready(self) -> None:
        if not self._ready:
            raise RuntimeError('Dialogue service is stopped.')

    @property
    def session_count(self) -> int:
        with self._lock:
            return len(self._states)

    def open(self, session_id: str) -> DialogueSnapshot:
        identifier(session_id)
        with self._lock:
            self._require_ready()
            if session_id in self._states:
                return self._states[session_id]
            if len(self._states) >= self.MAX_SESSIONS:
                raise ValueError('Dialogue session limit reached; close a session explicitly.')
            state = DialogueSnapshot(session_id)
            self._states[session_id] = state
            return state

    def close(self, session_id: str) -> None:
        with self._lock:
            self._require_ready()
            self._states.pop(session_id, None)

    def get(self, session_id: str) -> DialogueSnapshot:
        with self._lock:
            self._require_ready()
            return self._states[session_id]

    def _current(self, session_id: str, expected_revision: int) -> DialogueSnapshot:
        self._require_ready()
        state = self._states[session_id]
        if type(expected_revision) is not int or state.revision != expected_revision:
            raise ValueError('Stale dialogue revision.')
        return state

    def put_field(self, session_id: str, field: DialogueField, *, expected_revision: int) -> RepairResult:
        if not isinstance(field, DialogueField):
            raise TypeError('Typed dialogue field required.')
        with self._lock:
            state = self._current(session_id, expected_revision)
            old = next((f for f in state.fields if f.name == field.name), None)
            invalidated = old.dependencies if old is not None and old.value != field.value else ()
            if old is not None and old.value == field.value:
                field = replace(field, dependencies=tuple(dict.fromkeys(old.dependencies + field.dependencies)))
            updated = replace(state, revision=state.revision + 1, fields=tuple(f for f in state.fields if f.name != field.name) + (field,))
            self._states[session_id] = updated
            return RepairResult(state.revision, updated, invalidated, field.source_input_id)

    def ask(self, session_id: str, question: OpenQuestion, *, expected_revision: int) -> DialogueSnapshot:
        if not isinstance(question, OpenQuestion):
            raise TypeError('Typed question required.')
        with self._lock:
            state = self._current(session_id, expected_revision)
            if any(q.question_id == question.question_id for q in state.questions):
                raise ValueError('Question already open; use retry.')
            updated = replace(state, revision=state.revision + 1, questions=state.questions + (question,))
            self._states[session_id] = updated
            return updated

    def retry(self, session_id: str, question_id: str, *, expected_revision: int) -> DialogueSnapshot:
        with self._lock:
            state = self._current(session_id, expected_revision)
            question = next((q for q in state.questions if q.question_id == question_id), None)
            if question is None:
                raise ValueError('Unknown question.')
            updated_question = replace(question, attempts=question.attempts + 1)
            updated = replace(state, revision=state.revision + 1, questions=tuple(updated_question if q.question_id == question_id else q for q in state.questions))
            self._states[session_id] = updated
            return updated

    def answer(self, session_id: str, question_id: str, field: DialogueField, *, expected_revision: int) -> RepairResult:
        with self._lock:
            state = self._current(session_id, expected_revision)
            question = next((q for q in state.questions if q.question_id == question_id), None)
            if question is None or not isinstance(field, DialogueField) or question.field_name != field.name:
                raise ValueError('Answer must name one open question and its field.')
            result = self.put_field(session_id, field, expected_revision=expected_revision)
            updated = replace(result.state, questions=tuple(q for q in state.questions if q.question_id != question_id))
            self._states[session_id] = updated
            return replace(result, state=updated)

    def push_topic(self, session_id: str, topic_id: str, *, expected_revision: int) -> DialogueSnapshot:
        identifier(topic_id)
        with self._lock:
            state = self._current(session_id, expected_revision)
            updated = replace(state, revision=state.revision + 1, topics=tuple(t for t in state.topics if t != topic_id) + (topic_id,))
            self._states[session_id] = updated
            return updated
