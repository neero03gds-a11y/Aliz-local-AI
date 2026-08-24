from Core.cognitive_decision import CognitiveDecisionRecommendation, DecisionRecommendationStatus
from Core.metacognition_expansion import MetacognitionExpansionService, MetacognitiveIssue


def test_metacognition_reports_gaps_without_changing_recommendation() -> None:
    recommendation = CognitiveDecisionRecommendation(
        "d1", "core:no-action", DecisionRecommendationStatus.INSUFFICIENT_EVIDENCE,
        (), (), (), 0.8, ("reason.unknown",),
    )
    report = MetacognitionExpansionService().inspect(
        recommendation, alternative_option_ids=("option:a",), provider_only_evidence=True,
        authority_boundary_detected=True,
    )
    assert set(report.issues) == set(MetacognitiveIssue)
    assert report.diagnostic()["changed_recommendation"] is False
    assert report.diagnostic()["execution_enabled"] is False
