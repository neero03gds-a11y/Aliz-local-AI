"""Provider-free generation gate and deterministic, lossless fallback.

Until a reviewed semantic parser/verifier exists, changed free text is never
released by this path, even when provider-supplied structured claims match.
There is no implicit retry, provider call or executable adapter in this service.
"""
from dataclasses import dataclass

from Language.contracts import ResponsePlan
from Language.Generation.Planning.meaning import ContentResponsePlan, canonical_meaning, text_digest
from Language.Generation.MeaningDiff.semantic import RoundTripReading, MeaningComparison, compare_meaning


def deterministic_fallback(plan: ContentResponsePlan) -> str:
    # This is a lossless content display, not a claim of fluent Hungarian generation.
    # JSON escaping preserves boundaries even for quotes/newlines inside claims.
    return ('A rögzített választerv tartalma (nem független tényellenőrzés):\n'
            + canonical_meaning(plan.meaning))


@dataclass(frozen=True, slots=True)
class ControlledResponse:
    plan: ResponsePlan
    content_plan_id: str
    comparison: MeaningComparison
    route: str
    candidate_digest: str | None

    def diagnostic(self) -> dict[str, object]:
        return {'content_plan_id': self.content_plan_id, 'response_plan_id': self.plan.plan_id,
                'route': self.route, 'candidate_digest': self.candidate_digest,
                'delivered_digest': text_digest(self.plan.text),
                'meaning_diff': self.comparison.diagnostic(),
                'fallback_format': 'lossless_structured_content',
                'api_calls': 0, 'retry_count': 0, 'authoritative': False}


def realize_controlled(plan: ContentResponsePlan, *, candidate_text: str | None = None,
                       reading: RoundTripReading | None = None) -> ControlledResponse:
    if type(plan) is not ContentResponsePlan:
        raise TypeError('Content plan required.')
    if candidate_text is None and reading is not None:
        raise ValueError('A round-trip reading requires its exact candidate text.')
    fallback = deterministic_fallback(plan)
    comparison = compare_meaning(plan, fallback if candidate_text is None else candidate_text, reading)
    if candidate_text is None:
        route = 'strict_content_display'
    elif candidate_text == fallback:
        route = 'exact_content_display'
    else:
        route = 'fallback_unverified_or_changed_surface'
    # Both text and later speech receive this same selected ResponsePlan.
    response = ResponsePlan(request_id=plan.request_id, text=fallback, origin='controlled_local_generation')
    return ControlledResponse(response, plan.plan_id, comparison, route,
                              None if candidate_text is None else text_digest(candidate_text))
