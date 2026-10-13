"""Provider-free surface realization preserves an explicit plan verbatim."""
from Language.contracts import ResponsePlan


def realize_surface(plan: ResponsePlan) -> str:
    if not isinstance(plan, ResponsePlan):
        raise TypeError('Surface realization requires ResponsePlan.')
    return plan.text
