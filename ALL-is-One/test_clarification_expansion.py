import pytest

from Core.clarification_expansion import (
    ClarificationExpansionService, ExpandedClarificationReason,
    ExpandedClarificationRequest,
)
from Core.response_composition import ResponseLanguage


def test_expanded_clarification_is_localized_and_bounded() -> None:
    service = ClarificationExpansionService()
    hu = service.prepare(
        reason=ExpandedClarificationReason.GOAL_CONFLICT,
        required_reference="goal.priority", option_ids=("goal:a", "goal:b"),
    )
    en = service.prepare(
        reason=ExpandedClarificationReason.INSUFFICIENT_EVIDENCE,
        required_reference="evidence.more", language=ResponseLanguage.ENGLISH,
    )
    assert "célok" in hu.prompt
    assert "verified information" in en.prompt


def test_expanded_clarification_rejects_unbounded_options() -> None:
    with pytest.raises(ValueError, match="bounded"):
        ExpandedClarificationRequest(
            ExpandedClarificationReason.VALUE_CONFLICT, "value.priority", "key", "prompt",
            tuple(f"o:{i}" for i in range(9)),
        )
