from Core.intent_outcome import IntentDecisionOutcomeService
from Core.intent_review import IntentReview, IntentReviewStatus


def test_review_outcome_is_path_free_and_surface_neutral() -> None:
    outcome = IntentDecisionOutcomeService().from_review(
        IntentReview("intent-1", IntentReviewStatus.SELECTION_REQUIRED, ({"display_name": "Project", "kind": "local_resource", "resource_kind": "directory"},), None, None, None, "Choose one target.")
    )
    assert outcome.state == "selection_required"
    assert outcome.action_id is None
