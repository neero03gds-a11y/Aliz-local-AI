from Core.answer_provenance_view import AnswerProvenanceViewService
from Core.approved_learning_write import ApprovedLearningWriteService, LearningRecordTarget
from Core.canonical_knowledge_review import CanonicalKnowledgeReviewService
from Core.canonical_learning_intake import CanonicalLearningIntakeService
from Core.canonical_record_lifecycle import CanonicalLifecycleAction, CanonicalRecordLifecycleService
from Core.canonical_record_lifecycle_execution import (
    REVOKED_LEARNING_SCHEMA,
    CanonicalLifecycleExecutionStatus,
    CanonicalRecordLifecycleExecutionService,
)
from Core.canonical_source_selection import CanonicalSourceSelectionService
from Core.knowledge_query import KnowledgeQuery, KnowledgeQueryService
from Core.local_answer_pipeline import LocalAnswerDecisionPipeline, LocalAnswerPipelineStatus
from Core.local_knowledge_response import LocalKnowledgeResponseService
from Core.local_response_confidence import LocalResponseConfidencePolicy
from Core.records import RecordStore
from Core.storage import StorageService, StorageStatus
from test_canonical_cognition_pack import reviewed_record
from test_local_owner_identity import InMemoryBackend


def services(records):
    intake = CanonicalLearningIntakeService(records)
    selections = CanonicalSourceSelectionService(intake)
    responses = LocalKnowledgeResponseService(selections)
    return intake, selections, LocalAnswerDecisionPipeline(
        KnowledgeQueryService(records), selections, responses
    )


def test_review_view_is_presentation_neutral_and_owner_scoped() -> None:
    identities, records, record = reviewed_record()
    view = CanonicalKnowledgeReviewService(records).view(
        record.metadata.id, requester_id=identities.owner.id
    ).describe()
    assert view["schema"] == "canonical_knowledge_review.v1"
    assert view["predicate"] == "preferred_language"
    assert view["value"] == "hu-HU"
    assert "delete" in view["allowed_actions"]


def test_approved_revision_replaces_record_in_storage_and_record_store() -> None:
    identities, _, _ = reviewed_record()
    records = RecordStore(identities)
    storage = StorageService(InMemoryBackend())
    assert storage.open(create=True).status is StorageStatus.READY
    # Create a fresh proposal in the persistent test stores.
    from test_cognition_core_integration import accepted_learning

    learning, review = accepted_learning(identities)
    original = ApprovedLearningWriteService(identities, records, storage).write(
        learning, review, target=LearningRecordTarget.KNOWLEDGE
    )
    lifecycle = CanonicalRecordLifecycleService(records)
    proposal = lifecycle.propose(
        record_id=original.metadata.id,
        requester_id=identities.owner.id,
        action=CanonicalLifecycleAction.REVISE,
        replacement_value="en-US",
    )
    approved = lifecycle.approve(proposal, reviewer_id=identities.owner.id)

    result = CanonicalRecordLifecycleExecutionService(records, storage).execute(approved)

    assert result.status is CanonicalLifecycleExecutionStatus.COMPLETED
    assert records.get(original.metadata.id, identities.owner.id) is None
    assert storage.load_record(original.metadata.id) is None
    replacement = records.get(result.resulting_record_id, identities.owner.id)
    assert replacement.payload["value"] == "en-US"
    assert storage.load_record(result.resulting_record_id) == replacement


def test_unapproved_lifecycle_proposal_cannot_execute() -> None:
    identities, records, record = reviewed_record()
    proposal = CanonicalRecordLifecycleService(records).propose(
        record_id=record.metadata.id,
        requester_id=identities.owner.id,
        action=CanonicalLifecycleAction.DELETE,
    )
    try:
        CanonicalRecordLifecycleExecutionService(records).execute(proposal)
    except ValueError as error:
        assert "owner approval" in str(error)
    else:
        raise AssertionError("Unapproved lifecycle execution must fail.")


def test_failed_persistent_replacement_rolls_both_stores_back_to_original() -> None:
    identities, records, original = reviewed_record()
    storage = StorageService(InMemoryBackend())
    assert storage.open(create=True).status is StorageStatus.READY
    lifecycle = CanonicalRecordLifecycleService(records)
    approved = lifecycle.approve(
        lifecycle.propose(
            record_id=original.metadata.id,
            requester_id=identities.owner.id,
            action=CanonicalLifecycleAction.REVISE,
            replacement_value="en-US",
        ),
        reviewer_id=identities.owner.id,
    )

    try:
        CanonicalRecordLifecycleExecutionService(records, storage).execute(approved)
    except RuntimeError as error:
        assert "missing from persistent Storage" in str(error)
    else:
        raise AssertionError("A missing persistent source must abort replacement.")

    assert records.get(original.metadata.id, identities.owner.id) is original
    assert storage.load_record(original.metadata.id) == original
    assert len(records.query(identities.owner.id)) == 1
    assert len(storage.query()) == 1


def test_revocation_leaves_non_active_tombstone() -> None:
    identities, records, record = reviewed_record()
    lifecycle = CanonicalRecordLifecycleService(records)
    proposal = lifecycle.approve(
        lifecycle.propose(
            record_id=record.metadata.id,
            requester_id=identities.owner.id,
            action=CanonicalLifecycleAction.REVOKE,
        ),
        reviewer_id=identities.owner.id,
    )
    result = CanonicalRecordLifecycleExecutionService(records).execute(proposal)
    tombstone = records.get(result.resulting_record_id, identities.owner.id)
    assert tombstone.payload["schema"] == REVOKED_LEARNING_SCHEMA
    try:
        CanonicalLearningIntakeService(records).read(
            (tombstone.metadata.id,), requester_id=identities.owner.id
        )
    except ValueError as error:
        assert "not a reviewed" in str(error)
    else:
        raise AssertionError("Revoked knowledge must not re-enter Cognition.")


def test_structured_query_runs_local_pipeline_and_builds_payload_free_provenance() -> None:
    identities, records, record = reviewed_record()
    intake, selections, pipeline = services(records)
    query = KnowledgeQuery(
        identities.owner.id,
        "user.owner",
        ("preferred_language",),
    )
    result = pipeline.run(query, confidence_policy=LocalResponseConfidencePolicy(0.5))
    selection = KnowledgeQueryService(records).select(query)
    statements = selections.resolve(selection)
    provenance = AnswerProvenanceViewService().build(result, statements=statements).describe()

    assert result.status is LocalAnswerPipelineStatus.LOCAL_RESPONSE
    assert provenance["route"] == "local"
    assert provenance["knowledge_source_count"] == 1
    assert provenance["contains_payload"] is False
    assert record.metadata.id in provenance["source_ids"]


def test_missing_structured_knowledge_becomes_provider_eligible_without_calling_one() -> None:
    identities, records, _ = reviewed_record()
    _, _, pipeline = services(records)
    result = pipeline.run(
        KnowledgeQuery(identities.owner.id, "user.owner", ("timezone",))
    )
    assert result.status is LocalAnswerPipelineStatus.PROVIDER_ASSISTANCE_ELIGIBLE
    assert result.local_response is None
