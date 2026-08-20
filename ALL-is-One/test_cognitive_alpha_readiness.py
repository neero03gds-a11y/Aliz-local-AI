from Core.cognitive_alpha_readiness import CognitiveAlphaEvidence, CognitiveAlphaReadinessService


def test_expanded_alpha_is_technically_ready_but_not_personally_accepted() -> None:
    report = CognitiveAlphaReadinessService().evaluate(CognitiveAlphaEvidence(
        80, True, True, True, True, ("UT-030", "UT-031", "UT-032", "UT-033", "UT-034"),
    ))
    assert report.technical_ready is True
    assert report.release_ready is False
    assert report.diagnostic()["personal_acceptance_claimed"] is False
    assert report.diagnostic()["gates"]["personal_acceptance"] == "personal_test_required"


def test_missing_technical_evidence_blocks_alpha() -> None:
    report = CognitiveAlphaReadinessService().evaluate(CognitiveAlphaEvidence(
        79, False, False, True, True, (),
    ))
    assert report.technical_ready is False
    assert report.release_ready is False
    assert report.blockers == ("foundation_knowledge", "local_first_cognition")
