from datetime import datetime, timezone

import pytest

from Core.experience_formation import ExperienceCandidate, ExperienceCandidateState
from Core.learning_consolidation import (
    ConsolidationDecision, ConsolidationStage, LearningConsolidationService,
)


def candidate(evidence: tuple[str, ...] = ("e1",)) -> ExperienceCandidate:
    return ExperienceCandidate(
        "experience:1", "event:1", "outcome:1", (), evidence,
        ExperienceCandidateState.OBSERVED, 0.8, datetime.now(timezone.utc),
    )


def test_learning_lifecycle_advances_only_by_explicit_review_and_never_canonicalizes() -> None:
    service = LearningConsolidationService()
    record = service.start("learning:1", candidate())
    advanced = service.review(record, decision=ConsolidationDecision.ADVANCE, reviewer_reference="owner:gabor")
    assert advanced.stage is ConsolidationStage.OBSERVED
    assert advanced.is_canonical is False


def test_learning_without_evidence_cannot_advance() -> None:
    service = LearningConsolidationService()
    record = service.start("learning:1", candidate(()))
    with pytest.raises(ValueError, match="without evidence"):
        service.review(record, decision=ConsolidationDecision.ADVANCE, reviewer_reference="owner:gabor")
