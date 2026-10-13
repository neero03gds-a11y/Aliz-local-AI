"""Explicit scoped language choices, without inferring identity or translating."""
from dataclasses import dataclass
from enum import StrEnum
import re
from Language.Contracts.pipeline import TextSpan, identifier


def language_tag(value: str) -> None:
    # A bounded BCP47-shaped tag, not a claim that a locale package is installed.
    if not isinstance(value, str) or re.fullmatch(r'[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8}){0,5}', value) is None:
        raise ValueError('Expected a bounded language tag; use und when unknown.')


class LanguageScope(StrEnum):
    TURN = 'turn'
    SESSION = 'session'
    USER = 'user'
    PROJECT = 'project'


@dataclass(frozen=True, slots=True)
class LanguageSpan:
    span: TextSpan
    language: str
    detected: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.span, TextSpan) or type(self.detected) is not bool:
            raise ValueError('Typed language span required.')
        language_tag(self.language)


@dataclass(frozen=True, slots=True)
class LanguagePreference:
    language: str
    scope: LanguageScope
    scope_id: str
    source_input_id: str

    def __post_init__(self) -> None:
        language_tag(self.language)
        if not isinstance(self.scope, LanguageScope):
            raise ValueError('Explicit language scope required.')
        identifier(self.scope_id)
        identifier(self.source_input_id)

    def applies_to(self, scope: LanguageScope, scope_id: str) -> bool:
        return self.scope is scope and self.scope_id == scope_id


@dataclass(frozen=True, slots=True)
class MultilingualInput:
    input_id: str
    text_length: int
    spans: tuple[LanguageSpan, ...] = ()
    default_language: str = 'und'

    def __post_init__(self) -> None:
        identifier(self.input_id)
        language_tag(self.default_language)
        if type(self.text_length) is not int or not 0 <= self.text_length <= 32768:
            raise ValueError('Bounded text length required.')
        spans = tuple(self.spans)
        object.__setattr__(self, 'spans', spans)
        if len(spans) > 256:
            raise ValueError('Too many language spans.')
        end = 0
        for item in spans:
            if not isinstance(item, LanguageSpan) or item.span.start < end or item.span.end > self.text_length:
                raise ValueError('Language spans must be ordered, non-overlapping and in bounds.')
            end = item.span.end
