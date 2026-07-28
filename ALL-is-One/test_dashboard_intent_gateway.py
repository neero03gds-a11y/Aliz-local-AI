from Core.dashboard_intent_gateway import describe_dashboard_intent
from Core.intent_review import IntentReview, IntentReviewStatus


def test_dashboard_intent_gateway_is_read_only_and_path_free() -> None:
    result = describe_dashboard_intent(IntentReview("i", IntentReviewStatus.SELECTION_REQUIRED, (), None, None, None, "Choose."))
    assert result["schema"] == "dashboard_intent.v1"
    assert "approve" not in result and "path" not in str(result)
