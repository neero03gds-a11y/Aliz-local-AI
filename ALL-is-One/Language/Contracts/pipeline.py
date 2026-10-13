"""Provider-independent candidate contracts; schema validity is not understanding."""
from __future__ import annotations
from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol
import math


class StageName(StrEnum):
    MORPHOLOGY = 'morphology'
    SYNTAX = 'syntax'
    SEMANTICS = 'semantics'
    REFERENCE = 'reference'
    INTENT = 'intent'
    INFERENCE = 'inference'


class ProcessingStatus(StrEnum):
    CANDIDATE = 'candidate'
    AMBIGUOUS = 'ambiguous'
    UNAVAILABLE = 'unavailable'
    BLOCKED = 'blocked'
    CANCELLED = 'cancelled'
    FAILED = 'failed'


def identifier(value: str, label: str = 'identifier') -> None:
    if not isinstance(value, str) or not value.strip() or len(value) > 256:
        raise ValueError(f'Invalid {label}.')


@dataclass(frozen=True, slots=True)
class TextSpan:
    start: int
    end: int

    def __post_init__(self) -> None:
        if type(self.start) is not int or type(self.end) is not int or not 0 <= self.start < self.end:
            raise ValueError('Text spans require nonnegative, increasing integer offsets.')


@dataclass(frozen=True, slots=True)
class LanguageCandidate:
    candidate_id: str
    label: str
    value: str
    provenance: tuple[str, ...]
    span: TextSpan | None = None
    confidence: float | None = None
    references: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        identifier(self.candidate_id)
        identifier(self.label, 'label')
        if not isinstance(self.value, str) or not self.value.strip() or len(self.value) > 4096:
            raise ValueError('Candidate values must be bounded nonempty strings.')
        for name in ('provenance', 'references'):
            values = tuple(getattr(self, name))
            if len(values) > 32 or len(set(values)) != len(values):
                raise ValueError('Candidate metadata must be bounded and unique.')
            for item in values:
                identifier(item)
            object.__setattr__(self, name, values)
        if not self.provenance:
            raise ValueError('Candidates require provenance.')
        if self.span is not None and not isinstance(self.span, TextSpan):
            raise TypeError('Candidate spans require TextSpan.')
        score = self.confidence
        if score is not None and (type(score) not in (int, float) or not math.isfinite(score) or not 0 <= score <= 1):
            raise ValueError('Confidence is an optional uncalibrated score in [0,1].')

    @property
    def canonical(self) -> bool:
        return False

    @property
    def actionable(self) -> bool:
        return False


@dataclass(frozen=True, slots=True)
class StageResult:
    input_id: str
    stage: StageName
    status: ProcessingStatus
    candidates: tuple[LanguageCandidate, ...] = ()
    reason: str = ''

    def __post_init__(self) -> None:
        identifier(self.input_id)
        if not isinstance(self.stage, StageName) or not isinstance(self.status, ProcessingStatus):
            raise ValueError('Explicit stage and status enums are required.')
        items = tuple(self.candidates)
        object.__setattr__(self, 'candidates', items)
        if len(items) > 32 or any(not isinstance(item, LanguageCandidate) for item in items):
            raise ValueError('Stage results require at most 32 typed candidates.')
        if len({item.candidate_id for item in items}) != len(items):
            raise ValueError('Duplicate candidate ids.')
        if self.status is ProcessingStatus.CANDIDATE and not items:
            raise ValueError('Candidate status requires candidates.')
        if self.status is ProcessingStatus.AMBIGUOUS and len(items) < 2:
            raise ValueError('Ambiguous status requires alternatives.')
        if self.status not in (ProcessingStatus.CANDIDATE, ProcessingStatus.AMBIGUOUS) and items:
            raise ValueError('Unavailable/failed results cannot carry candidates.')
        if not isinstance(self.reason, str) or len(self.reason) > 256:
            raise ValueError('Bounded reason required.')
        if not items and not self.reason.strip():
            raise ValueError('Non-candidate status requires a reason.')


@dataclass(frozen=True, slots=True)
class StageContract:
    stage: StageName
    dependencies: tuple[StageName, ...]
    purpose: str

    def __post_init__(self) -> None:
        object.__setattr__(self, 'dependencies', tuple(self.dependencies))
        if not isinstance(self.stage, StageName) or any(not isinstance(d, StageName) for d in self.dependencies):
            raise ValueError('Stage contract requires enum dependencies.')
        if self.stage in self.dependencies or len(set(self.dependencies)) != len(self.dependencies):
            raise ValueError('Invalid stage dependencies.')
        identifier(self.purpose, 'purpose')


class LanguageStageAdapter(Protocol):
    """Injected, bounded synchronous adapter. No provider is installed by default.

    Implementations must cooperate with request.cancellation; the runner cannot
    forcibly interrupt a blocking third-party call. Results after stop are dropped.
    """
    stage: StageName
    def analyze(self, request: 'StageRequest') -> StageResult: ...


# Forward declaration is resolved by type checkers without a runtime cycle.
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from Language.Runtime.pipeline import StageRequest
