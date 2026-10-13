"""Deterministic comparison of explicit meaning claims, not a natural-language parser.

An external parser's round-trip is data. Matching its claims cannot certify that
they cover the candidate text, so this module never grants surface release.
"""
from dataclasses import dataclass
from enum import StrEnum

from Language.Generation.Planning.meaning import ContentResponsePlan, ResponseMeaning, text_digest


class MeaningVerdict(StrEnum):
    UNASSESSED = 'round_trip_unavailable'
    MISMATCH = 'meaning_mismatch'
    CLAIMS_MATCH = 'structured_claims_match_unverified_surface'


@dataclass(frozen=True, slots=True)
class RoundTripReading:
    plan_id: str
    content_digest: str
    candidate_digest: str
    meaning: ResponseMeaning
    parser_reference: str

    def __post_init__(self):
        if (type(self.meaning) is not ResponseMeaning
                or type(self.plan_id) is not str or not 1 <= len(self.plan_id) <= 256
                or type(self.parser_reference) is not str or not 1 <= len(self.parser_reference) <= 256):
            raise ValueError('Bound typed round-trip reading required.')
        for digest in (self.content_digest, self.candidate_digest):
            if type(digest) is not str or len(digest) != 64 or any(c not in '0123456789abcdef' for c in digest):
                raise ValueError('SHA-256 binding required.')


@dataclass(frozen=True, slots=True)
class SemanticDifference:
    kind: str
    fact_id: str | None = None


@dataclass(frozen=True, slots=True)
class MeaningComparison:
    plan_id: str
    verdict: MeaningVerdict
    differences: tuple[SemanticDifference, ...] = ()

    def diagnostic(self) -> dict[str, object]:
        # No raw facts, source paths or provider text in diagnostic metadata.
        return {'plan_id': self.plan_id, 'verdict': self.verdict.value,
                'difference_count': len(self.differences),
                'difference_kinds': tuple(sorted({item.kind for item in self.differences})),
                'semantic_understanding_verified': False, 'factual_truth_verified': False,
                'authoritative': False}


def compare_meaning(plan: ContentResponsePlan, candidate_text: str,
                    reading: RoundTripReading | None = None) -> MeaningComparison:
    if type(plan) is not ContentResponsePlan:
        raise TypeError('Content response plan required.')
    if type(candidate_text) is not str or not candidate_text.strip() or len(candidate_text) > 32768:
        raise ValueError('Bounded candidate surface required.')
    if reading is None:
        return MeaningComparison(plan.plan_id, MeaningVerdict.UNASSESSED)
    if type(reading) is not RoundTripReading:
        raise TypeError('Typed round-trip reading required.')
    if (reading.plan_id != plan.plan_id or reading.content_digest != plan.content_digest
            or reading.candidate_digest != text_digest(candidate_text)):
        raise ValueError('Round-trip reading does not match this plan and candidate.')
    differences = []
    for field, kind in (
        ('response_type', 'response_type_shift'), ('communicative_function', 'intent_shift'),
        ('language', 'language_shift'), ('action_status', 'action_status_shift'),
        ('approval_status', 'approval_status_shift'), ('required_phrasing', 'phrasing_constraint_shift'),
        ('forbidden_additions', 'forbidden_constraint_shift'),
    ):
        if getattr(plan.meaning, field) != getattr(reading.meaning, field):
            differences.append(SemanticDifference(kind))
    expected = {fact.fact_id: fact for fact in plan.meaning.facts}
    actual = {fact.fact_id: fact for fact in reading.meaning.facts}
    for fact_id in sorted(expected.keys() - actual.keys()):
        differences.append(SemanticDifference('missing_fact', fact_id))
    for fact_id in sorted(actual.keys() - expected.keys()):
        differences.append(SemanticDifference('added_fact', fact_id))
    for fact_id in sorted(expected.keys() & actual.keys()):
        for field, kind in (
            ('predicate', 'predicate_shift'), ('references', 'changed_reference'),
            ('numbers', 'changed_number'), ('times', 'changed_time'), ('negated', 'negation_flip'),
            ('certainty', 'certainty_shift'), ('truth_status', 'truth_status_shift'),
            ('sources', 'source_attribution_shift'), ('conditions', 'condition_shift'),
            ('logical_links', 'logical_link_shift'),
        ):
            if getattr(expected[fact_id], field) != getattr(actual[fact_id], field):
                differences.append(SemanticDifference(kind, fact_id))
    verdict = MeaningVerdict.MISMATCH if differences else MeaningVerdict.CLAIMS_MATCH
    return MeaningComparison(plan.plan_id, verdict, tuple(differences))
