from datetime import datetime, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.learning_canonicalization import (
    LearningCandidate,
    LearningCanonicalizationService,
    LearningProposalStatus,
    LearningReviewDecision,
)
from Core.reflection_engine import ReflectionEngine
from Core.response_composition import ResponseCompositionService
from Core.origin_attribution import (
    AIOrigin,
    HumanOrigin,
    OriginProfile,
    StatementOriginAttribution,
)


NOW = datetime(2026, 8, 1, 20, 0, tzinfo=timezone.utc)


def source_statement(truth=CognitionTruthStatus.SOURCED) -> CognitionStatement:
    kind = (
        CognitionStatementKind.OBSERVATION
        if truth is CognitionTruthStatus.SOURCED
        else CognitionStatementKind.PROVIDER_SUGGESTION
    )
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "context-1",
        "test",
        0.85,
        NOW,
    )
    return CognitionStatement(
        kind,
        truth,
        {"preferred_language": "hu-HU"},
        (evidence,),
        0.85,
        {"subject_id": "user.owner"},
    )


def reflected(statement: CognitionStatement):
    response = ResponseCompositionService().compose((statement,))
    return ReflectionEngine().inspect(response, statements=(statement,))


def human_origins(statement: CognitionStatement) -> OriginProfile:
    return OriginProfile(
        (StatementOriginAttribution(statement.statement_id, HumanOrigin("owner-1"), NOW),)
    )


def test_proposal_is_reviewable_but_never_canonical() -> None:
    source = source_statement()
    proposal = LearningCanonicalizationService().propose(
        candidate=LearningCandidate("user.owner", "preferred_language", "hu-HU"),
        supporting_statements=(source,),
        reflection=reflected(source),
        origins=human_origins(source),
    )

    assert proposal.status is LearningProposalStatus.PROPOSED
    assert proposal.confidence == 0.85
    assert not proposal.is_canonical


def test_acceptance_only_makes_proposal_eligible_for_separate_write_path() -> None:
    source = source_statement()
    service = LearningCanonicalizationService()
    proposal = service.propose(
        candidate=LearningCandidate("user.owner", "preferred_language", "hu-HU"),
        supporting_statements=(source,),
        reflection=reflected(source),
        origins=human_origins(source),
    )
    review = service.review(
        proposal, reviewer_id="owner-1", decision=LearningReviewDecision.ACCEPT
    )

    assert review.status is LearningProposalStatus.ACCEPTED_FOR_CANONICALIZATION
    assert not review.wrote_canonical_record


def test_rejection_remains_explicit() -> None:
    source = source_statement()
    service = LearningCanonicalizationService()
    proposal = service.propose(
        candidate=LearningCandidate("user.owner", "preferred_language", "hu-HU"),
        supporting_statements=(source,),
        reflection=reflected(source),
        origins=human_origins(source),
    )
    review = service.review(
        proposal, reviewer_id="owner-1", decision=LearningReviewDecision.REJECT
    )
    assert review.status is LearningProposalStatus.REJECTED


def test_untrusted_human_statement_cannot_support_learning() -> None:
    untrusted = source_statement(CognitionTruthStatus.UNTRUSTED)
    with pytest.raises(ValueError, match="explicit AI origin"):
        LearningCanonicalizationService().propose(
            candidate=LearningCandidate("user.owner", "preferred_language", "hu-HU"),
            supporting_statements=(untrusted,),
            reflection=reflected(untrusted),
            origins=human_origins(untrusted),
        )


def test_diagnostic_hides_candidate_value() -> None:
    source = source_statement()
    proposal = LearningCanonicalizationService().propose(
        candidate=LearningCandidate("user.owner", "preferred_language", "private-value"),
        supporting_statements=(source,),
        reflection=reflected(source),
        origins=human_origins(source),
    )
    assert "private-value" not in repr(dict(proposal.diagnostic()))


def test_ai_pattern_is_distinct_and_requires_independent_verification() -> None:
    ai_statement = source_statement(CognitionTruthStatus.UNTRUSTED)
    origins = OriginProfile(
        (
            StatementOriginAttribution(
                ai_statement.statement_id,
                AIOrigin("openai", "language-model", "2026-08"),
                NOW,
            ),
        )
    )
    service = LearningCanonicalizationService()
    proposal = service.propose(
        candidate=LearningCandidate("language.pattern", "greeting_style", "concise"),
        supporting_statements=(ai_statement,),
        reflection=reflected(ai_statement),
        origins=origins,
    )

    assert proposal.requires_independent_verification
    assert tuple(kind.value for kind in proposal.origin_kinds) == ("ai",)
    assert not proposal.is_canonical
    with pytest.raises(ValueError, match="independent human or system verification"):
        service.review(
            proposal, reviewer_id="owner-1", decision=LearningReviewDecision.ACCEPT
        )
