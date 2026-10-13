"""Exact surface preservation check, explicitly not semantic or factual verification."""
from dataclasses import dataclass
from enum import StrEnum
from Language.contracts import ResponsePlan
from Language.Contracts.pipeline import identifier


class SurfaceVerdict(StrEnum):
    EXACT = 'exact_surface_match'
    CHANGED = 'surface_changed_requires_semantic_review'


@dataclass(frozen=True, slots=True)
class SurfaceVerification:
    plan_id: str
    verdict: SurfaceVerdict

    def __post_init__(self) -> None:
        identifier(self.plan_id)
        if not isinstance(self.verdict, SurfaceVerdict):
            raise ValueError("Typed surface verdict required.")

    @property
    def semantics_verified(self) -> bool:
        return False

    @property
    def factual_truth_verified(self) -> bool:
        return False

    def diagnostic(self) -> dict[str, object]:
        return {'plan_id': self.plan_id, 'verdict': self.verdict.value, 'semantics_verified': False, 'factual_truth_verified': False}


def verify_surface(plan: ResponsePlan, *, expected_text: str) -> SurfaceVerification:
    if not isinstance(plan, ResponsePlan) or not isinstance(expected_text, str) or not expected_text.strip():
        raise ValueError('Typed plan and explicit expected surface required.')
    return SurfaceVerification(plan.plan_id, SurfaceVerdict.EXACT if plan.text == expected_text else SurfaceVerdict.CHANGED)
