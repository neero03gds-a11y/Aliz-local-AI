"""Scoped language examples for later review; no automatic knowledge write-back."""
from dataclasses import dataclass
from Language.Contracts.pipeline import identifier
from Language.Multilingual.contracts import LanguageScope


@dataclass(frozen=True, slots=True)
class LanguageLearningExample:
    example_id: str
    source_input_id: str
    scope: LanguageScope
    scope_id: str
    expected_candidate_ids: tuple[str, ...]
    provenance: tuple[str, ...]

    def __post_init__(self) -> None:
        for value in (self.example_id, self.source_input_id, self.scope_id):
            identifier(value)
        if not isinstance(self.scope, LanguageScope):
            raise ValueError('Explicit learning scope required.')
        for key in ('expected_candidate_ids', 'provenance'):
            items = tuple(getattr(self, key))
            if not items or len(items) > 32 or len(set(items)) != len(items):
                raise ValueError('Learning references must be nonempty, unique and bounded.')
            for item in items:
                identifier(item)
            object.__setattr__(self, key, items)

    @property
    def canonical(self) -> bool:
        return False

    @property
    def review_required(self) -> bool:
        return True
