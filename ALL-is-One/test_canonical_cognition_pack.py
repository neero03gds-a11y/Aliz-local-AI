from datetime import datetime, timezone

import pytest

from Core.Identity.identity import IdentityRegistry
from Core.approved_learning_write import ApprovedLearningWriteService, LearningRecordTarget
from Core.canonical_learning_intake import CanonicalLearningIntakeService
from Core.canonical_record_lifecycle import CanonicalLifecycleAction, CanonicalRecordLifecycleService
from Core.canonical_source_selection import CanonicalSourceSelection, CanonicalSourceSelectionService
from Core.contradiction_resolution import ContradictionResolutionService
from Core.learning_canonicalization import (
    LearningCandidate,
    LearningCanonicalizationService,
    LearningReviewDecision,
)
from Core.local_knowledge_response import LocalKnowledgeResponseService
from Core.local_response_confidence import (
    LocalResponseConfidenceGate,
    LocalResponseConfidencePolicy,
    LocalResponseGateStatus,
)
from Core.origin_attribution import HumanOrigin, OriginProfile, StatementOriginAttribution
from Core.records import RecordStore
from Core.reflection_engine import ReflectionEngine
from Core.response_composition import ResponseCompositionService
from Core.semantic_state import SemanticPredicateStatus, SemanticStateService
from test_cognition_core_integration import statement


NOW = datetime(2026, 8, 2, 8, 0, tzinfo=timezone.utc)


def reviewed_record(*, value="hu-HU", confidence_statement=None, identities=None, records=None):
    identities = identities or IdentityRegistry.initialize_owner("Owner")
    records = records or RecordStore(identities)
    source = confidence_statement or statement()
    response = ResponseCompositionService().compose((source,))
    reflection = ReflectionEngine().inspect(response, statements=(source,))
    origins = OriginProfile(
        (StatementOriginAttribution(source.statement_id, HumanOrigin(identities.owner.id), NOW),)
    )
    learning = LearningCanonicalizationService()
    proposal = learning.propose(
        candidate=LearningCandidate("user.owner", "preferred_language", value),
        supporting_statements=(source,),
        reflection=reflection,
        origins=origins,
    )
    review = learning.review(
        proposal,
        reviewer_id=identities.owner.id,
        decision=LearningReviewDecision.ACCEPT,
    )
    record = ApprovedLearningWriteService(identities, records).write(
        proposal, review, target=LearningRecordTarget.KNOWLEDGE
    )
    return identities, records, record


def test_explicit_source_selection_and_local_response() -> None:
    identities, records, record = reviewed_record()
    selection = CanonicalSourceSelection(
        identities.owner.id,
        (record.metadata.id,),
        ("preferred_language",),
    )
    service = CanonicalSourceSelectionService(CanonicalLearningIntakeService(records))

    statements = service.resolve(selection)
    result = LocalKnowledgeResponseService(service).respond(
        selection, subject_id="user.owner"
    )

    assert statements[0].payload == {"preferred_language": "hu-HU"}
    assert result.is_locally_complete
    assert "Ellenőrzött tény" in result.response.text


def test_source_selection_rejects_unavailable_predicate() -> None:
    identities, records, record = reviewed_record()
    selection = CanonicalSourceSelection(
        identities.owner.id, (record.metadata.id,), ("missing",)
    )
    service = CanonicalSourceSelectionService(CanonicalLearningIntakeService(records))
    with pytest.raises(ValueError, match="predicates are unavailable"):
        service.resolve(selection)


def test_memory_lifecycle_is_a_non_executing_review_proposal() -> None:
    identities, records, record = reviewed_record()
    proposal = CanonicalRecordLifecycleService(records).propose(
        record_id=record.metadata.id,
        requester_id=identities.owner.id,
        action=CanonicalLifecycleAction.REVISE,
        replacement_value="en-US",
    )
    assert proposal.diagnostic()["requires_review"] is True
    assert proposal.diagnostic()["executed"] is False
    assert records.get(record.metadata.id, identities.owner.id) is record


def test_conflict_produces_choice_proposal_without_resolving_it() -> None:
    identities, records, first = reviewed_record(value="hu-HU")
    # A second reviewed record is created in a separate store, then added to the same owner store.
    _, _, second = reviewed_record(value="en-US", identities=identities, records=records)
    intake = CanonicalLearningIntakeService(records)
    statements = intake.read(
        (first.metadata.id, second.metadata.id), requester_id=identities.owner.id
    )
    state = SemanticStateService().build(subject="user.owner", statements=statements)
    predicate = state.predicates["preferred_language"]
    assert predicate.status is SemanticPredicateStatus.CONFLICTED

    proposal = ContradictionResolutionService().propose(
        subject_id="user.owner", predicate_state=predicate
    )
    assert proposal.diagnostic()["requires_user_choice"] is True
    assert proposal.diagnostic()["resolved"] is False


def test_local_response_confidence_gate_distinguishes_conflict_and_success() -> None:
    identities, records, record = reviewed_record()
    statements = CanonicalLearningIntakeService(records).read(
        (record.metadata.id,), requester_id=identities.owner.id
    )
    gate = LocalResponseConfidenceGate()
    accepted = gate.evaluate(
        statements,
        subject_id="user.owner",
        required_predicates=("preferred_language",),
        policy=LocalResponseConfidencePolicy(0.5),
    )
    missing = gate.evaluate(
        statements,
        subject_id="user.owner",
        required_predicates=("timezone",),
    )
    assert accepted.status is LocalResponseGateStatus.LOCAL_ALLOWED
    assert missing.status is LocalResponseGateStatus.PROVIDER_ASSISTANCE_ELIGIBLE
