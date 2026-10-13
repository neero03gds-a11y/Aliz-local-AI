"""Independent uncertainty axes and targeted clarification candidates."""
from dataclasses import dataclass
from enum import StrEnum
from Language.Contracts.pipeline import identifier


class UncertaintyReason(StrEnum):
    MISSING = 'missing'
    AMBIGUOUS = 'ambiguous'
    CONFLICTING = 'conflicting'
    SOURCE_UNAVAILABLE = 'source_unavailable'
    ASR_UNCERTAIN = 'asr_uncertain'


@dataclass(frozen=True, slots=True)
class UncertaintyRecord:
    input_id: str
    affected_field: str
    reasons: tuple[UncertaintyReason, ...]
    alternatives: tuple[str, ...] = ()
    verified: bool = False

    def __post_init__(self) -> None:
        identifier(self.input_id)
        identifier(self.affected_field)
        reasons = tuple(self.reasons)
        alternatives = tuple(self.alternatives)
        object.__setattr__(self, 'reasons', reasons)
        object.__setattr__(self, 'alternatives', alternatives)
        if not reasons or len(reasons) > 5 or len(set(reasons)) != len(reasons) or any(not isinstance(r, UncertaintyReason) for r in reasons):
            raise ValueError('Uncertainty requires distinct typed reasons.')
        if len(alternatives) > 32 or len(set(alternatives)) != len(alternatives):
            raise ValueError('Alternatives must be bounded and unique.')
        for item in alternatives:
            identifier(item)
        if self.verified is not False:
            raise ValueError('An uncertainty candidate cannot claim verification.')
