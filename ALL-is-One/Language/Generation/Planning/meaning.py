"""Closed content plans. Values describe claims, never confer Core authority."""
from dataclasses import asdict, dataclass, field
from hashlib import sha256
import json
from uuid import uuid4


def _text(value: str, limit: int = 512) -> None:
    if type(value) is not str or not value.strip() or len(value) > limit:
        raise ValueError('Meaning values must be non-empty, bounded strings.')


def _texts(values: tuple[str, ...]) -> None:
    if type(values) is not tuple or len(values) > 32:
        raise ValueError('Meaning collections must be bounded immutable tuples.')
    for value in values:
        _text(value)
    if len(set(values)) != len(values):
        raise ValueError('Duplicate meaning values are ambiguous.')


@dataclass(frozen=True, slots=True)
class MeaningFact:
    fact_id: str
    predicate: str
    references: tuple[str, ...] = ()
    numbers: tuple[str, ...] = ()
    times: tuple[str, ...] = ()
    negated: bool = False
    certainty: str = 'unknown'
    truth_status: str = 'unverified'
    sources: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()
    logical_links: tuple[str, ...] = ()

    def __post_init__(self):
        for value in (self.fact_id, self.predicate, self.certainty, self.truth_status):
            _text(value)
        for values in (self.references, self.numbers, self.times, self.sources,
                       self.conditions, self.logical_links):
            _texts(values)
        if type(self.negated) is not bool:
            raise ValueError('Negation must be an explicit boolean.')


@dataclass(frozen=True, slots=True)
class ResponseMeaning:
    response_type: str
    communicative_function: str
    facts: tuple[MeaningFact, ...]
    language: str = 'hu'
    action_status: str = 'not_executed'
    approval_status: str = 'not_granted'
    required_phrasing: tuple[str, ...] = ()
    forbidden_additions: tuple[str, ...] = ('new_facts', 'speculation', 'authority_claims')

    def __post_init__(self):
        for value in (self.response_type, self.communicative_function, self.language,
                       self.action_status, self.approval_status):
            _text(value)
        if type(self.facts) is not tuple or not 1 <= len(self.facts) <= 32:
            raise ValueError('A plan requires 1–32 explicit facts.')
        if any(type(fact) is not MeaningFact for fact in self.facts):
            raise ValueError('Typed immutable facts required.')
        if len({fact.fact_id for fact in self.facts}) != len(self.facts):
            raise ValueError('Fact identifiers must be unique.')
        _texts(self.required_phrasing)
        _texts(self.forbidden_additions)
        if len(canonical_meaning(self)) > 16000:
            raise ValueError('Meaning plan exceeds the total content budget.')


def canonical_meaning(meaning: ResponseMeaning) -> str:
    if type(meaning) is not ResponseMeaning:
        raise TypeError('Typed response meaning required.')
    return json.dumps(asdict(meaning), ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def text_digest(text: str) -> str:
    return sha256(text.encode('utf-8')).hexdigest()


@dataclass(frozen=True, slots=True)
class ContentResponsePlan:
    request_id: str
    meaning: ResponseMeaning
    plan_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self):
        _text(self.request_id, 256)
        _text(self.plan_id, 256)
        canonical_meaning(self.meaning)

    @property
    def content_digest(self) -> str:
        return text_digest(canonical_meaning(self.meaning))
