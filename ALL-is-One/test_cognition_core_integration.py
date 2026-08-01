from datetime import datetime, timezone
from pathlib import Path

import pytest

from Core.Identity.identity import IdentityRegistry
from Core.ai_interaction import AIInteractionService
from Core.ai_provider import AIProviderService
from Core.approved_learning_write import ApprovedLearningWriteService, LearningRecordTarget
from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.cognition_service import CognitionServiceBoundary, CognitionServiceStatus
from Core.core import Core
from Core.hybrid_cognition import HybridCognitionService
from Core.learning_canonicalization import (
    LearningCandidate,
    LearningCanonicalizationService,
    LearningReviewDecision,
)
from Core.origin_attribution import HumanOrigin, OriginProfile, StatementOriginAttribution
from Core.records import (
    AccessScope,
    KnowledgeRecord,
    Provenance,
    RecordMetadata,
    RecordStore,
    RecordType,
    Retention,
    Sensitivity,
)
from Core.reflection_engine import ReflectionEngine
from Core.response_composition import ResponseCompositionService
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter
from Platform.event_bus import EventBus
from test_local_owner_identity import InMemoryBackend


NOW = datetime(2026, 8, 2, 2, 0, tzinfo=timezone.utc)


class FakePlatform(PlatformAdapter):
    def __init__(self):
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self):
        pass

    def stop_monitor(self):
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self):
        return True


def statement():
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.STATE_RECORD, "state-1", "core", 0.9, NOW
    )
    return CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"preferred_language": "hu-HU"},
        (evidence,),
        0.9,
        {"subject_id": "user.owner"},
    )


def cognition_service():
    interactions = AIInteractionService(AIProviderService())
    return CognitionServiceBoundary(HybridCognitionService(interactions))


def test_cognition_service_lifecycle_and_local_response() -> None:
    service = cognition_service()
    assert service.snapshot.status is CognitionServiceStatus.CREATED
    with pytest.raises(RuntimeError, match="működésre kész"):
        service.respond((statement(),))

    service.start()
    result = service.respond((statement(),))
    assert result.view.status.value == "answer"
    assert service.snapshot.request_count == 1

    service.stop()
    assert service.snapshot.status is CognitionServiceStatus.STOPPED


def test_degraded_service_rejects_requests() -> None:
    service = CognitionServiceBoundary(None)
    assert service.start().status is CognitionServiceStatus.DEGRADED
    with pytest.raises(RuntimeError, match="működésre kész"):
        service.respond(())


def accepted_learning(identities):
    source = statement()
    response = ResponseCompositionService().compose((source,))
    reflection = ReflectionEngine().inspect(response, statements=(source,))
    origins = OriginProfile(
        (
            StatementOriginAttribution(
                source.statement_id, HumanOrigin(identities.owner.id), NOW
            ),
        )
    )
    service = LearningCanonicalizationService()
    proposal = service.propose(
        candidate=LearningCandidate("user.owner", "preferred_language", "hu-HU"),
        supporting_statements=(source,),
        reflection=reflection,
        origins=origins,
    )
    review = service.review(
        proposal,
        reviewer_id=identities.owner.id,
        decision=LearningReviewDecision.ACCEPT,
    )
    return proposal, review


def test_accepted_learning_can_write_one_canonical_knowledge_record() -> None:
    identities = IdentityRegistry.initialize_owner("Owner")
    records = RecordStore(identities)
    service = ApprovedLearningWriteService(identities, records)
    proposal, review = accepted_learning(identities)

    record = service.write(proposal, review, target=LearningRecordTarget.KNOWLEDGE)

    assert isinstance(record, KnowledgeRecord)
    assert record.payload["value"] == "hu-HU"
    assert record.payload["schema"] == "approved_learning.v1"
    assert records.get(record.metadata.id, identities.owner.id) == record
    with pytest.raises(ValueError, match="only once"):
        service.write(proposal, review, target=LearningRecordTarget.KNOWLEDGE)


def test_accepted_learning_is_persisted_before_it_enters_the_record_store() -> None:
    from Core.storage import StorageService, StorageStatus

    identities = IdentityRegistry.initialize_owner("Owner")
    records = RecordStore(identities)
    backend = InMemoryBackend()
    storage = StorageService(backend)
    assert storage.open(create=True).status is StorageStatus.READY
    service = ApprovedLearningWriteService(identities, records, storage)
    proposal, review = accepted_learning(identities)

    record = service.write(proposal, review, target=LearningRecordTarget.MEMORY)

    assert storage.load_record(record.metadata.id) == record
    assert records.get(record.metadata.id, identities.owner.id) == record


def test_rejected_learning_cannot_write_record() -> None:
    identities = IdentityRegistry.initialize_owner("Owner")
    records = RecordStore(identities)
    proposal, review = accepted_learning(identities)
    rejected = type(review)(
        review.proposal_id,
        review.reviewer_id,
        LearningReviewDecision.REJECT,
        type(proposal.status).REJECTED,
        review.reviewed_at,
    )
    with pytest.raises(ValueError, match="accepted learning review"):
        ApprovedLearningWriteService(identities, records).write(
            proposal, rejected, target=LearningRecordTarget.MEMORY
        )


def test_core_runtime_owns_cognition_lifecycle(tmp_path: Path) -> None:
    constitution = tmp_path / "constitution.md"
    constitution.write_text("# Test\n\n**Verzió:** 1.0\n", encoding="utf-8")
    platform = FakePlatform()
    core = Core(constitution_path=constitution)
    runtime = core.start(
        EngineRuntime(EngineConfig("INFO", None), platform, {"platform": {"system": "Darwin"}})
    )

    assert core.cognition_status.status is CognitionServiceStatus.READY
    assert runtime.cognition is not None
    result = core.respond_with_cognition((statement(),))
    assert result.status.value == "local_response"

    core.stop()
    assert core.cognition_status.status is CognitionServiceStatus.STOPPED


def test_reviewed_canonical_learning_can_be_read_back_as_sourced_cognition(
    tmp_path: Path,
) -> None:
    constitution = tmp_path / "constitution.md"
    constitution.write_text("# Test\n\n**Verzió:** 1.0\n", encoding="utf-8")
    core = Core(
        constitution_path=constitution,
        identity_registry=IdentityRegistry.initialize_owner("Owner"),
    )
    core.start(
        EngineRuntime(
            EngineConfig("INFO", None),
            FakePlatform(),
            {"platform": {"system": "Darwin"}},
        )
    )
    proposal, review = accepted_learning(core.identities)
    record = core.write_approved_learning(
        proposal,
        review,
        target=LearningRecordTarget.KNOWLEDGE,
    )

    statements = core.read_canonical_learning(
        (record.metadata.id,),
        requester_id=core.identities.owner.id,
    )

    assert len(statements) == 1
    assert statements[0].payload == {"preferred_language": "hu-HU"}
    assert statements[0].metadata["subject_id"] == "user.owner"
    assert statements[0].truth_status is CognitionTruthStatus.SOURCED
    assert statements[0].evidence[0].source_id == record.metadata.id


def test_canonical_learning_intake_rejects_unreviewed_general_knowledge(
    tmp_path: Path,
) -> None:
    constitution = tmp_path / "constitution.md"
    constitution.write_text("# Test\n\n**Verzió:** 1.0\n", encoding="utf-8")
    core = Core(
        constitution_path=constitution,
        identity_registry=IdentityRegistry.initialize_owner("Owner"),
    )
    core.start(
        EngineRuntime(
            EngineConfig("INFO", None),
            FakePlatform(),
            {"platform": {"system": "Darwin"}},
        )
    )
    owner_id = core.identities.owner.id
    metadata = RecordMetadata(
        RecordType.KNOWLEDGE,
        owner_id,
        "test",
        Sensitivity.NORMAL,
        Retention.PERSISTENT,
        Provenance("test"),
        AccessScope.PRIVATE,
    )
    record = KnowledgeRecord(metadata, {"answer": 42}, "test://source")
    core.records.add(record)

    with pytest.raises(ValueError, match="not a reviewed"):
        core.read_canonical_learning((record.metadata.id,), requester_id=owner_id)
