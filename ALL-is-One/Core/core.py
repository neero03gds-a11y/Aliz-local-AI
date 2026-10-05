"""Constitution-aligned Core lifecycle, event reception and decision preparation."""

from __future__ import annotations

import logging
import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from pathlib import Path
from threading import RLock
from types import MappingProxyType

from Core.Identity.Constitution.IdentityConstitution import ConstitutionReference
from Core.Identity.identity import (
    AssuranceLevel,
    AuthenticationContext,
    AuthorizationDecision,
    AuthorizationEvaluator,
    AuthorizationRequirement,
    AuthorizationStatus,
    IdentityRegistry,
)
from Core.Identity.local_platform_authentication import LocalPlatformAuthenticationService
from Core.Identity.security import SecurityDecision, SecurityFoundation, SecurityStatus
from Core.ai_provider import AIProviderRequest, AIProviderResponse, AIProviderService
from Core.remote_provider_security import (
    RemoteDataClass,
    RemoteProviderSecurityService,
    RemoteRequestSummary,
    RemoteTransmissionApproval,
    RemoteTransmissionDecision,
)
from Core.ai_interaction import AIInteractionRequest, AIInteractionResponse, AIInteractionService, InteractionStatus
from Core.cognition_evidence import CognitionStatement
from Core.cognition_service import CognitionServiceBoundary, CognitionServiceSnapshot
from Core.cognition_orchestrator import CognitionOrchestrationResult
from Core.hybrid_cognition import HybridCognitionResult, HybridCognitionService
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.response_composition import ResponseLanguage
from Core.foundation_knowledge_response import FoundationKnowledgeResponseService
from Core.foundation_knowledge_service import FoundationKnowledgeService
from Core.foundation_knowledge_cognition_router import (
    FoundationKnowledgeCognitionRouter,
    FoundationKnowledgeRouteResult,
)
from Core.developer_alpha_product_journey import (
    AlphaJourneyEvidence,
    DeveloperAlphaProductJourneyService,
)
from Core.approved_learning_write import ApprovedLearningWriteService, LearningRecordTarget
from Core.canonical_learning_intake import CanonicalLearningIntakeService
from Core.canonical_source_selection import (
    CanonicalSourceSelection,
    CanonicalSourceSelectionService,
)
from Core.local_knowledge_response import LocalKnowledgeResponseService
from Core.canonical_record_lifecycle import (
    CanonicalLifecycleAction,
    CanonicalRecordLifecycleProposal,
    CanonicalRecordLifecycleService,
)
from Core.canonical_record_lifecycle_execution import (
    CanonicalLifecycleExecutionResult,
    CanonicalRecordLifecycleExecutionService,
)
from Core.canonical_knowledge_review import (
    CanonicalKnowledgeReviewService,
    CanonicalKnowledgeReviewView,
)
from Core.knowledge_query import KnowledgeQuery, KnowledgeQueryService
from Core.local_answer_pipeline import (
    LocalAnswerDecisionPipeline,
    LocalAnswerPipelineResult,
)
from Core.local_response_confidence import LocalResponseConfidencePolicy
from Core.learning_canonicalization import LearningProposal, LearningProposalReview
from Core.action_authorization import (
    ActionAuthorizationStatus,
    ActionAuthorizationResult,
    ApprovedAction,
    ApprovedActionService,
    ExplicitActionApproval,
)
from Core.action_execution import ActionExecutionAuditLog, ActionExecutionResult
from Core.high_risk_confirmation import (
    HighRiskConfirmationResult,
    HighRiskConfirmationService,
    HighRiskConfirmationStatus,
)
from Core.security_configuration import SecuritySettings
from Core.security_settings_review import SecuritySettingsReview, SecuritySettingsReviewService
from Core.security_settings_storage import SecuritySettingsStorageService
from Core.Identity.fresh_authentication import (
    FreshAuthenticationRequestService,
    FreshPlatformAuthenticationEvidence,
    FreshPlatformAuthenticationRequest,
)
from Core.Identity.fresh_authentication_consumption import (
    EvidenceConsumptionStatus,
    FreshAuthenticationEvidenceConsumptionService,
)
from Core.operation_contract import OperationContractCatalog, OperationRequest
from Core.canonical_intent import CanonicalIntent, CanonicalIntentKind, CanonicalIntentService
from Core.intent_translation import TranslatedLocalIntent
from Core.intent_resolution import IntentResolution, IntentResolutionService
from Core.intent_policy import IntentPolicyAssessment, IntentPolicyGate
from Core.intent_operation_bridge import IntentOperationBridge, IntentOperationDraft
from Core.intent_decision import IntentDecisionPreparation
from Core.intent_review import IntentReviewService
from Core.integration_catalog import IntegrationCatalog
from Core.document_support import DocumentSupportAssessment, DocumentSupportCatalog
from Core.file_conflict_review import (
    FileConflictChoice,
    FileConflictResolution,
    FileConflictReview,
    FileConflictReviewService,
    FileTargetCandidate,
)
from Core.task_service import Task, TaskService, TaskStatus
from Core.skill_runtime import SkillRequest, SkillResult, SkillRuntime
from Core.self_model import SelfModelService, SelfModelSnapshot
from Core.self_model_evidence import SelfModelEvidenceBridge
from Core.self_query import SelfQuery, SelfQueryService
from Core.capability_gap import CapabilityGap, CapabilityGapAwarenessService
from Core.capability_knowledge_graph import (
    CapabilityKnowledgeGraphService,
    CapabilityKnowledgeGraphSnapshot,
)
from Core.capability_maturity import CapabilityMaturityRegistry
from Core.operational_capability_readiness import (
    OperationalCapabilityReadinessService,
    OperationalCapabilityReadinessSnapshot,
)
from Core.potential_capability import (
    CapabilityRequirementKind,
    PotentialCapabilityAssessment,
    PotentialCapabilityDefinition,
    PotentialCapabilityService,
)
from Core.self_explanation import SelfCapabilityExplanation, SelfExplanationService
from Core.file_write_payload import FileWritePayloadReference, FileWritePayloadService
from Core.session_safety import SessionSafetyService, SessionSafetyState
from Core.integrity import IntegrityService
from Core.verified_core_context import VerifiedCoreContext
from Core.task_context import (
    TaskContextPack,
    TaskContextReview,
    TaskContextReviewDecision,
    TaskContextReviewService,
)
from Core.context_source import VerifiedContextSource
from Core.interaction_session import (
    InteractionSessionIntroduction,
    InteractionSessionService,
    InteractionSessionSummary,
    InteractionSessionTurn,
)
from Core.user_interaction import UserInteractionRequest, UserInteractionResponse, UserInteractionService
from Core.user_vocabulary import UserVocabularyEntry, UserVocabularyService, VocabularyTargetKind
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind
from Core.capability_registry import CapabilityRegistry
from Core.decision import (
    ActionProposal,
    ApprovalEvaluator,
    ApprovalStatus,
    CoreDecision,
    DecisionAuditLog,
    DecisionStatus,
    EvaluationRequest,
    PolicyEvaluator,
    OperationPolicyEvaluator,
    OperationPolicyRequirements,
    RiskEvaluator,
    RiskLevel,
)
from Core.runtime import CoreRuntime
from Core.records import (
    AccessScope,
    CoreRecord,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordStore,
    RecordType,
    Retention,
    Sensitivity,
)
from Core.storage import StorageInfo, StorageService, StorageStatus
from Engine.runtime import EngineRuntime
from Platform.event import EventCategory, PlatformEvent
from Aliz import AlizDomainComposition, AlizDomainSnapshot
from Cognition import LocalCognitionDomain
from Language import LanguagePreparation, MeaningDiff, ResponsePlan


class CoreState(StrEnum):
    CREATED = "created"
    STARTING = "starting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class CoreTelemetry:
    """Ephemeral, non-persistent Core event reception state."""

    received_event_count: int
    last_event: PlatformEvent | None
    decision_count: int
    last_decision: CoreDecision | None


class Core:
    """Receive state, prepare explainable decisions, and never execute actions."""

    def __init__(
        self,
        constitution_path: str | Path | None = None,
        *,
        policy_evaluator: PolicyEvaluator | None = None,
        identity_registry: IdentityRegistry | None = None,
        security_foundation: SecurityFoundation | None = None,
        storage_service: StorageService | None = None,
        ai_provider_service: AIProviderService | None = None,
        skill_runtime: SkillRuntime | None = None,
        self_model_service: SelfModelService | None = None,
        integrity_service: IntegrityService | None = None,
        user_interaction_service: UserInteractionService | None = None,
        interaction_session_service: InteractionSessionService | None = None,
        remote_provider_security_service: RemoteProviderSecurityService | None = None,
        approved_action_service: ApprovedActionService | None = None,
        session_safety_service: SessionSafetyService | None = None,
        task_context_review_service: TaskContextReviewService | None = None,
        local_platform_authentication_service: LocalPlatformAuthenticationService | None = None,
        operation_contract_catalog: OperationContractCatalog | None = None,
        integration_catalog: IntegrationCatalog | None = None,
        document_support_catalog: DocumentSupportCatalog | None = None,
        file_conflict_review_service: FileConflictReviewService | None = None,
        task_service: TaskService | None = None,
        user_vocabulary_service: UserVocabularyService | None = None,
        canonical_intent_service: CanonicalIntentService | None = None,
        intent_resolution_service: IntentResolutionService | None = None,
        intent_policy_gate: IntentPolicyGate | None = None,
        intent_operation_bridge: IntentOperationBridge | None = None,
        high_risk_confirmation_service: HighRiskConfirmationService | None = None,
        fresh_authentication_consumption_service: FreshAuthenticationEvidenceConsumptionService | None = None,
        fresh_authentication_request_service: FreshAuthenticationRequestService | None = None,
        security_settings: SecuritySettings | None = None,
        security_settings_review_service: SecuritySettingsReviewService | None = None,
        cognition_service: CognitionServiceBoundary | None = None,
        capability_maturity_registry: CapabilityMaturityRegistry | None = None,
        foundation_knowledge_service: FoundationKnowledgeService | None = None,
        foundation_knowledge_response_service: FoundationKnowledgeResponseService | None = None,
        foundation_knowledge_dashboard_snapshot: Mapping[str, object] | None = None,
        developer_alpha_journey_evidence: AlphaJourneyEvidence | None = None,
        developer_alpha_journey_evidence_provider: Callable[[], AlphaJourneyEvidence] | None = None,
    ) -> None:
        if (
            developer_alpha_journey_evidence is not None
            and developer_alpha_journey_evidence_provider is not None
        ):
            raise ValueError("Developer Alpha journey accepts static evidence or a provider, not both.")
        self._constitution_path = Path(constitution_path or self._default_constitution_path())
        self._state = CoreState.CREATED
        self._runtime: CoreRuntime | None = None
        self._unsubscribe = None
        self._received_event_count = 0
        self._last_event: PlatformEvent | None = None
        self._decision_log = DecisionAuditLog()
        self._policy_evaluator = policy_evaluator or OperationPolicyEvaluator()
        self._identities = identity_registry or IdentityRegistry.unconfigured()
        self._security = security_foundation or SecurityFoundation.unconfigured()
        self._storage = storage_service
        self._ai_providers = ai_provider_service
        self._ai_interactions = AIInteractionService(ai_provider_service or AIProviderService())
        self._cognition = cognition_service or CognitionServiceBoundary(
            HybridCognitionService(self._ai_interactions)
        )
        self._aliz_domains = AlizDomainComposition(LocalCognitionDomain(self._cognition))
        self._skills = skill_runtime or SkillRuntime()
        self._self_model = self_model_service or SelfModelService()
        self._self_model_evidence = SelfModelEvidenceBridge()
        self._self_queries = SelfQueryService()
        self._capability_gaps = CapabilityGapAwarenessService()
        self._capability_graph = CapabilityKnowledgeGraphService()
        self._capability_maturity = capability_maturity_registry
        self._foundation_knowledge = foundation_knowledge_service
        self._foundation_knowledge_responses = foundation_knowledge_response_service
        self._foundation_knowledge_router = (
            FoundationKnowledgeCognitionRouter(foundation_knowledge_service)
            if foundation_knowledge_service is not None else None
        )
        self._foundation_knowledge_dashboard = (
            MappingProxyType(dict(foundation_knowledge_dashboard_snapshot))
            if foundation_knowledge_dashboard_snapshot is not None else None
        )
        self._developer_alpha_journey = DeveloperAlphaProductJourneyService()
        self._developer_alpha_journey_evidence = developer_alpha_journey_evidence
        self._developer_alpha_journey_evidence_provider = (
            developer_alpha_journey_evidence_provider
        )
        self._operational_capabilities = OperationalCapabilityReadinessService()
        self._potential_capabilities = PotentialCapabilityService()
        self._self_explanations = SelfExplanationService()
        self._file_write_payloads = FileWritePayloadService()
        self._integrity = integrity_service or IntegrityService.default()
        self._user_interactions = user_interaction_service or UserInteractionService()
        self._interaction_sessions = interaction_session_service or InteractionSessionService()
        self._remote_provider_security = remote_provider_security_service or RemoteProviderSecurityService()
        self._approved_actions = approved_action_service or ApprovedActionService()
        self._session_safety = session_safety_service or SessionSafetyService()
        self._task_context_reviews = task_context_review_service or TaskContextReviewService()
        self._local_platform_authentication = local_platform_authentication_service
        self._action_execution_log = ActionExecutionAuditLog()
        self._operation_contracts = operation_contract_catalog or OperationContractCatalog()
        self._integrations = integration_catalog or IntegrationCatalog()
        self._document_support = document_support_catalog or DocumentSupportCatalog()
        self._file_conflict_reviews = file_conflict_review_service or FileConflictReviewService()
        self._tasks = task_service or TaskService()
        self._user_vocabulary = user_vocabulary_service or UserVocabularyService()
        self._canonical_intents = canonical_intent_service or CanonicalIntentService()
        self._intent_resolutions = intent_resolution_service or IntentResolutionService()
        self._intent_policy = intent_policy_gate or IntentPolicyGate()
        self._intent_operation_bridge = intent_operation_bridge or IntentOperationBridge(self._operation_contracts)
        self._intent_reviews = IntentReviewService()
        self._security_settings = security_settings or SecuritySettings()
        self._security_settings_reviews = security_settings_review_service or SecuritySettingsReviewService()
        self._security_settings_storage = (
            SecuritySettingsStorageService(storage_service) if storage_service is not None else None
        )
        self._high_risk_confirmations = high_risk_confirmation_service or HighRiskConfirmationService(
            ttl=timedelta(seconds=self._security_settings.high_risk_confirmation_seconds)
        )
        self._fresh_authentication_evidence = (
            fresh_authentication_consumption_service
            or FreshAuthenticationEvidenceConsumptionService()
        )
        self._fresh_authentication_requests = (
            fresh_authentication_request_service or FreshAuthenticationRequestService(
                ttl=timedelta(seconds=self._security_settings.fresh_authentication_seconds)
            )
        )
        self._authorization_evaluator = AuthorizationEvaluator()
        self._records = RecordStore(self._identities)
        self._learning_writes = ApprovedLearningWriteService(
            self._identities, self._records, self._storage
        )
        self._canonical_learning_intake = CanonicalLearningIntakeService(self._records)
        self._canonical_source_selections = CanonicalSourceSelectionService(
            self._canonical_learning_intake
        )
        self._local_knowledge_responses = LocalKnowledgeResponseService(
            self._canonical_source_selections
        )
        self._canonical_record_lifecycle = CanonicalRecordLifecycleService(self._records)
        self._canonical_record_lifecycle_execution = CanonicalRecordLifecycleExecutionService(
            self._records, self._storage
        )
        self._canonical_knowledge_reviews = CanonicalKnowledgeReviewService(self._records)
        self._knowledge_queries = KnowledgeQueryService(self._records)
        self._local_answer_pipeline = LocalAnswerDecisionPipeline(
            self._knowledge_queries,
            self._canonical_source_selections,
            self._local_knowledge_responses,
        )
        self._risk_evaluator = RiskEvaluator()
        self._approval_evaluator = ApprovalEvaluator()
        self._lock = RLock()
        self._logger = logging.getLogger("all_is_one.core")

    @property
    def state(self) -> CoreState:
        return self._state

    @property
    def runtime(self) -> CoreRuntime:
        if self._runtime is None:
            raise RuntimeError("Core runtime is available only in READY state.")
        return self._runtime

    @property
    def telemetry(self) -> CoreTelemetry:
        with self._lock:
            decisions = self._decision_log.all()
            return CoreTelemetry(
                self._received_event_count,
                self._last_event,
                len(decisions),
                decisions[-1] if decisions else None,
            )

    @property
    def decision_log(self) -> tuple[CoreDecision, ...]:
        """Expose an immutable snapshot of this run's non-persistent decisions."""
        with self._lock:
            return self._decision_log.all()

    def describe_integrations(self, *, platform: str | None = None) -> tuple[dict[str, object], ...]:
        """Return declared technical boundaries, never an execution handle."""
        return tuple(dict(descriptor.describe()) for descriptor in self._integrations.all(platform=platform))

    def create_task(self, title: str, *, source: str, steps: tuple[str, ...] = ()) -> Task:
        """Create a local task record; it neither plans work with AI nor executes it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can create tasks only in READY state.")
        return self._tasks.create(title, source=source, steps=steps)

    def transition_task(self, task_id: str, status: TaskStatus) -> Task:
        """Apply an explicit lifecycle change to one current-lifecycle task."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can change tasks only in READY state.")
        return self._tasks.transition(task_id, status)

    def complete_task_with_outcome(self, task_id: str, *, summary: str, source: str) -> Task:
        """Close one active task with an explicit local outcome; no work is executed."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can complete tasks only in READY state.")
        return self._tasks.complete_with_outcome(task_id, summary=summary, source=source)

    def delete_task(self, task_id: str) -> Task:
        """Permanently remove one explicit task; this never invokes an Integration."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can delete tasks only in READY state.")
        return self._tasks.delete(task_id)

    def describe_tasks(self, *, locale: str = "hu-HU") -> tuple[dict[str, object], ...]:
        """Return the local task list restored from canonical Storage when available."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can describe tasks only in READY state.")
        return tuple(dict(task.describe(locale)) for task in self._tasks.all())

    def describe_dashboard(self, *, locale: str = "hu-HU") -> Mapping[str, object]:
        """Return a bounded Dashboard read model through the Core's public boundary.

        The Dashboard gets facts, never technical handles or authority to alter
        tasks, approvals, providers, Platform state or Integrations.
        """
        from Core.dashboard_gateway import DashboardGateway

        return DashboardGateway().snapshot(self, locale=locale).describe()

    def describe_foundation_knowledge(self) -> Mapping[str, object]:
        """Return readiness metadata only; knowledge payload remains behind explicit queries."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge inspection requires READY Core state.")
            if self._foundation_knowledge is None:
                return MappingProxyType({"status": "not_configured", "read_only": True})
            return self._foundation_knowledge.diagnostic()

    def foundation_knowledge_statement(self, knowledge_id: str, *, locale: str = "hu") -> str | None:
        """Return one explicit localized statement without provider or execution access."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge query requires READY Core state.")
            if self._foundation_knowledge is None:
                return None
            return self._foundation_knowledge.localized_statement(knowledge_id, locale=locale)

    def respond_from_foundation_knowledge(self, knowledge_id: str, *, locale: str = "hu"):
        """Compose one deterministic local response from exact Foundation Knowledge."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge response requires READY Core state.")
            service = self._foundation_knowledge_responses
        if service is None:
            raise RuntimeError("Foundation Knowledge response service is not configured.")
        return service.respond(knowledge_id, locale=locale)

    def route_foundation_knowledge_cognition(
        self, knowledge_id: str, *, locale: str = "hu",
        escalation_request: ProviderEscalationRequest | None = None,
        escalation_policy: ProviderEscalationPolicy | None = None,
    ) -> FoundationKnowledgeRouteResult:
        """Route one exact knowledge id through local cognition and optional handoff policy."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge cognition requires READY Core state.")
            router = self._foundation_knowledge_router
        if router is None:
            raise RuntimeError("Foundation Knowledge cognition is not configured.")
        return router.route(
            knowledge_id, locale=locale, escalation_request=escalation_request,
            escalation_policy=escalation_policy,
        )

    def describe_foundation_knowledge_dashboard(self) -> Mapping[str, object]:
        """Return the preverified payload-free Dashboard snapshot, if configured."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge Dashboard requires READY Core state.")
            if self._foundation_knowledge_dashboard is None:
                return MappingProxyType({"status": "not_configured", "contains_payload": False})
            return self._foundation_knowledge_dashboard

    @property
    def identities(self) -> IdentityRegistry:
        """Runtime identity model; it contains no credentials or biometric data."""
        return self._identities

    @property
    def records(self) -> RecordStore:
        """In-memory State, Memory and Knowledge records for the current runtime."""
        return self._records

    @property
    def security(self) -> SecurityFoundation:
        """In-memory trust model; it deliberately contains no secret material."""
        return self._security

    @property
    def storage(self) -> StorageService | None:
        """Optional Storage Service; it owns persistence, never the Core's decisions."""
        return self._storage

    @property
    def ai_providers(self) -> AIProviderService | None:
        """Optional explicit provider boundary; it never receives Core authority."""
        return self._ai_providers

    @property
    def ai_interactions(self) -> AIInteractionService:
        """One-turn interaction boundary; absent providers return a safe status."""
        return self._ai_interactions

    @property
    def skills(self) -> SkillRuntime:
        """Explicitly composed read-only Skills; no dynamic Skill loading exists yet."""
        return self._skills

    @property
    def self_model(self) -> SelfModelService:
        """Read-only, evidence-labelled runtime self-model service."""
        return self._self_model

    @property
    def integrity(self) -> IntegrityService:
        """Read-only local integrity evidence; it never repairs or remediates."""
        return self._integrity

    @property
    def user_interactions(self) -> UserInteractionService:
        """Surface-neutral request boundary; adapters have no direct lower-layer access."""
        return self._user_interactions

    @property
    def interaction_sessions(self) -> InteractionSessionService:
        """Ephemeral Core-owned sessions; they never become Memory or Storage records."""
        return self._interaction_sessions

    @property
    def remote_provider_security(self) -> RemoteProviderSecurityService:
        """Security boundary for a later explicit remote-provider adapter."""
        return self._remote_provider_security

    @property
    def approved_actions(self) -> ApprovedActionService:
        """Ephemeral Core-issued authorisations for later Integration execution."""
        return self._approved_actions

    @property
    def action_executions(self) -> tuple[ActionExecutionResult, ...]:
        """Ephemeral, verified results returned by Integration boundaries."""
        with self._lock:
            return self._action_execution_log.all()

    @property
    def session_safety(self) -> SessionSafetyService:
        """Non-persistent platform session safety state; never a user identity."""
        return self._session_safety

    @property
    def local_platform_authentication(self) -> LocalPlatformAuthenticationService | None:
        """Optional owner-bound platform context; it never contains credentials."""
        return self._local_platform_authentication

    @property
    def security_settings(self) -> SecuritySettings:
        """Return the current local settings; changing them requires owner review and confirmation."""
        return self._security_settings

    def describe_security_settings(self) -> Mapping[str, object]:
        """Expose display-safe settings facts without exposing the encrypted record."""
        return MappingProxyType({
            **self._security_settings.describe(),
            "persistence_available": self._security_settings_storage is not None
            and self._storage is not None
            and self._storage.info.status is StorageStatus.READY,
        })

    def prepare_security_settings_review(
        self, candidate: SecuritySettings, authentication: AuthenticationContext | None
    ) -> SecuritySettingsReview:
        """Prepare one owner-requested security settings change before it can be applied."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can review security settings only in READY state.")
            authorization = self._authorization_evaluator.evaluate(
                self._identities,
                authentication,
                AuthorizationRequirement(AssuranceLevel.HIGH, owner_only=True),
                True,
            )
            if authorization.status is not AuthorizationStatus.PERMITTED:
                raise PermissionError(authorization.reason)
            security = self._security.evaluate_sensitive_device(
                authentication.device_id if authentication is not None else None
            )
            if security.status is not SecurityStatus.PERMITTED:
                raise PermissionError(security.reason)
            return self._security_settings_reviews.prepare(self._security_settings, candidate)

    def apply_security_settings(
        self,
        candidate: SecuritySettings,
        authentication: AuthenticationContext | None,
        *,
        explicitly_confirmed: bool,
    ) -> SecuritySettings:
        """Persist and activate one explicitly confirmed owner settings choice.

        The caller must first present the review to the owner.  This method does
        not request native authentication, change macOS settings, or silently
        lower security.  A changed expiry window clears pending high-risk
        prompts and fresh-authentication challenges immediately.
        """
        self.prepare_security_settings_review(candidate, authentication)
        if not explicitly_confirmed:
            raise PermissionError("Security settings require explicit owner confirmation before saving.")
        with self._lock:
            if self._security_settings_storage is None or self._storage is None:
                raise RuntimeError("Saving security settings requires an encrypted local store.")
            if self._storage.info.status is not StorageStatus.READY:
                raise RuntimeError("The encrypted local store is not ready for security settings.")
            if not self._identities.is_configured:
                raise RuntimeError("Saving security settings requires a configured local owner.")
            self._security_settings_storage.save(self._identities.owner, candidate)
            self._activate_security_settings(candidate)
            return self._security_settings

    def _activate_security_settings(self, settings: SecuritySettings) -> None:
        """Apply already-validated local configuration to ephemeral guards."""
        self._security_settings = settings
        self._high_risk_confirmations.configure_ttl(
            timedelta(seconds=settings.high_risk_confirmation_seconds)
        )
        self._fresh_authentication_requests.configure_ttl(
            timedelta(seconds=settings.fresh_authentication_seconds)
        )

    def prepare_task_context_review(
        self, pack: TaskContextPack, *, provider_id: str, model: str
    ) -> TaskContextReview:
        """Prepare one local-only, expiring review before a provider can receive context."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can prepare Task Context Review only in READY state.")
        return self._task_context_reviews.prepare(pack, provider_id=provider_id, model=model)

    def prepare_workspace_context_review(
        self, workspace: str, *, provider_id: str, model: str
    ) -> TaskContextReview:
        """Run the read-only Workspace Skill, then select its allowlisted aggregate facts."""
        if not workspace.strip():
            raise ValueError("Workspace Context Review requires an explicit workspace.")
        result = self.run_skill(
            SkillRequest(
                "workspace.project_orientation",
                source="context.workspace_review",
                parameters={"workspace": workspace},
            )
        )
        pack = VerifiedContextSource.from_workspace_orientation(result)
        return self.prepare_task_context_review(pack, provider_id=provider_id, model=model)

    def approve_task_context_review(
        self, review_id: str, *, provider_id: str, model: str
    ) -> TaskContextReviewDecision:
        """Consume one exact reviewed pack; this alone never transmits data."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can approve Task Context Review only in READY state.")
        return self._task_context_reviews.approve(review_id, provider_id=provider_id, model=model)

    def pending_task_context_review_count(self) -> int:
        """Return only the count of still-valid local Context reviews."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can describe Task Context reviews only in READY state.")
        return self._task_context_reviews.pending_count()

    def restrict_local_session(self, source: str) -> None:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can restrict a local session only in READY state.")
            self._session_safety.restrict(source)

    def resume_local_session(self, source: str) -> None:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can resume a local session only in READY state.")
            self._session_safety.resume(source)

    def inspect_self(self) -> SelfModelSnapshot:
        """Build a non-persistent snapshot of the Core's currently observable state."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can inspect itself only in READY state.")
            return self._self_model.inspect(self.runtime, core_state=self._state.value)

    def inspect_self_evidence(self) -> tuple[CognitionStatement, ...]:
        """Return current Self Model facts as sourced, non-persistent Cognition input."""
        return self._self_model_evidence.statements(self.inspect_self())

    def query_self(self, query: SelfQuery) -> tuple[CognitionStatement, ...]:
        """Select one explicit Self Model domain without calling a provider."""
        return self._self_queries.select(query, self.inspect_self_evidence())

    def inspect_capability_gaps(self) -> tuple[CapabilityGap, ...]:
        return self._capability_gaps.inspect(self.inspect_self())

    def inspect_capability_knowledge_graph(self) -> CapabilityKnowledgeGraphSnapshot:
        """Return a read-only, payloadless graph from current Core catalogs."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Capability graph inspection requires READY Core state.")
            runtime = self.runtime
            model = self._self_model.inspect(runtime, core_state=self._state.value)
            return self._capability_graph.build(
                self_model=model,
                capabilities=runtime.capabilities.all(),
                skills=self._skills.descriptors(),
                integrations=self._integrations.all(),
                contracts=self._operation_contracts.all(),
                owner_scope="local_owner" if self._identities.is_configured else "local_unconfigured",
                source_revision=f"constitution:{runtime.constitution.version}",
            )

    def describe_capability_knowledge_graph(self) -> Mapping[str, object]:
        """JSON-safe graph metadata for read-only Interaction surfaces."""
        return self.inspect_capability_knowledge_graph().describe()

    def inspect_operational_capability_readiness(self) -> OperationalCapabilityReadinessSnapshot:
        """Return current operational truth without granting execution authority."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Operational capability inspection requires READY Core state.")
            runtime = self.runtime
            platform = runtime.engine_runtime.discovery_snapshot.get("platform", {})
            return self._operational_capabilities.build(
                platform_snapshot=platform if isinstance(platform, Mapping) else {},
                capabilities=runtime.capabilities.all(),
                skills=self._skills.descriptors(),
                integrations=self._integrations.all(),
                contracts=self._operation_contracts.all(),
                maturity=self._capability_maturity,
            )

    def describe_operational_capability_readiness(self) -> Mapping[str, object]:
        """JSON-safe, payloadless readiness data for authorized Interaction surfaces."""
        return self.inspect_operational_capability_readiness().describe()

    def describe_developer_alpha_product_journey(self) -> Mapping[str, object]:
        """Expose readiness only; this cannot start, approve or execute anything."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Developer Alpha journey inspection requires READY Core state.")
            evidence = self._developer_alpha_journey_evidence
            if self._developer_alpha_journey_evidence_provider is not None:
                try:
                    evidence = self._developer_alpha_journey_evidence_provider()
                except (RuntimeError, ValueError, TypeError):
                    return self._unavailable_developer_alpha_journey(
                        "evidence_provider_failed"
                    )
                if not isinstance(evidence, AlphaJourneyEvidence):
                    return self._unavailable_developer_alpha_journey(
                        "evidence_provider_invalid"
                    )
            if evidence is None:
                return self._unavailable_developer_alpha_journey(
                    "evidence_not_configured"
                )
            return self._developer_alpha_journey.evaluate(evidence).describe()

    @staticmethod
    def _unavailable_developer_alpha_journey(reason: str) -> Mapping[str, object]:
        return MappingProxyType({
            "schema": "developer_alpha_product_journey.v1",
            "status": "not_configured",
            "technical_ready": False,
            "personally_accepted": False,
            "release_ready": False,
            "blockers": (reason,),
            "pending_personal_tests": (),
            "stages": (),
            "authority": "read_only_no_execution_authority",
        })

    def inspect_document_support(self, filename: str) -> DocumentSupportAssessment:
        """Return static, non-executable document handling facts for one filename."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Document support inspection requires READY Core state.")
            return self._document_support.assess(filename)

    def prepare_file_conflict_review(
        self,
        *,
        owner_id: str,
        source_path: str,
        conflicting_target_path: str,
        item_kind: str,
        candidates: tuple[FileTargetCandidate, ...],
    ) -> FileConflictReview:
        """Prepare a non-executable no-overwrite target selection."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("File conflict review requires READY Core state.")
            return self._file_conflict_reviews.prepare(
                owner_id=owner_id,
                source_path=source_path,
                conflicting_target_path=conflicting_target_path,
                item_kind=item_kind,
                candidates=candidates,
            )

    def resolve_file_conflict_review(
        self,
        review_id: str,
        *,
        owner_id: str,
        choice: FileConflictChoice,
        selected_path: str | None = None,
    ) -> FileConflictResolution:
        """Resolve one review; selection still does not authorise a file operation."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("File conflict resolution requires READY Core state.")
            return self._file_conflict_reviews.resolve(
                review_id, owner_id=owner_id, choice=choice, selected_path=selected_path,
            )

    def assess_potential_capability(
        self,
        definition: PotentialCapabilityDefinition,
    ) -> PotentialCapabilityAssessment:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Potential capability assessment requires READY Core state.")
        available: set[tuple[CapabilityRequirementKind, str]] = set()
        for name, capability in self.runtime.capabilities.all().items():
            if capability.available:
                available.add((CapabilityRequirementKind.CAPABILITY, name))
        for descriptor in self._skills.descriptors():
            available.add((CapabilityRequirementKind.SKILL, descriptor.id))
        for descriptor in self._integrations.all():
            available.add((CapabilityRequirementKind.INTEGRATION, descriptor.integration_id))
        for contract in self._operation_contracts.all():
            available.add((CapabilityRequirementKind.OPERATION_CONTRACT, contract.action))
        platform_name = str(
            self.runtime.engine_runtime.discovery_snapshot.get("platform", {}).get("system", "")
        )
        if platform_name.casefold() == "darwin":
            available.add((CapabilityRequirementKind.PLATFORM, "macOS"))
        elif platform_name:
            available.add((CapabilityRequirementKind.PLATFORM, platform_name))
        return self._potential_capabilities.assess(definition, available=frozenset(available))

    def explain_capability_state(
        self,
        definitions: tuple[PotentialCapabilityDefinition, ...],
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> SelfCapabilityExplanation:
        current = tuple(
            name for name, capability in self.runtime.capabilities.all().items() if capability.available
        )
        assessments = tuple(self.assess_potential_capability(item) for item in definitions)
        return self._self_explanations.explain(
            current_capabilities=current,
            gaps=self.inspect_capability_gaps(),
            potentials=assessments,
            language=language,
        )

    def stage_file_write_payload(
        self,
        *,
        target_path: str,
        owner_id: str,
        text: str,
    ) -> FileWritePayloadReference:
        """Stage local text without placing it in a decision or audit record."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("File payload staging requires READY Core state.")
            return self._file_write_payloads.stage(
                target_path=target_path,
                owner_id=owner_id,
                text=text,
            )

    def consume_file_write_payload(self, approved_action: ApprovedAction) -> str:
        """Consume the payload bound to one already consumed ApprovedAction."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("File payload consumption requires READY Core state.")
            decision = next(
                (item for item in self._decision_log.all() if item.id == approved_action.decision_id),
                None,
            )
            identity = decision.authorization.identity if decision and decision.authorization else None
            if identity is None:
                raise ValueError("The approved file write has no authorised identity.")
            parameters = approved_action.parameters
            try:
                expected_bytes = int(parameters["payload_bytes"])
            except (KeyError, ValueError) as error:
                raise ValueError("The approved file write has invalid payload evidence.") from error
            return self._file_write_payloads.consume(
                parameters.get("payload_id", ""),
                owner_id=identity.id,
                target_path=parameters.get("target_path", ""),
                expected_sha256=parameters.get("payload_sha256", ""),
                expected_byte_count=expected_bytes,
            )

    def stage_clipboard_write_payload(
        self,
        *,
        expected_change_count: int,
        owner_id: str,
        text: str,
    ) -> FileWritePayloadReference:
        """Stage bounded clipboard text without copying it into Core records."""
        encoded = text.encode("utf-8")
        if expected_change_count < 0:
            raise ValueError("Clipboard payloads require a non-negative change count.")
        if len(encoded) > 65_536:
            raise ValueError("The clipboard text exceeds the 65,536-byte limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Clipboard payload staging requires READY Core state.")
            return self._file_write_payloads.stage(
                target_path=f"clipboard:general:{expected_change_count}",
                owner_id=owner_id,
                text=text,
            )

    def consume_clipboard_write_payload(self, approved_action: ApprovedAction) -> str:
        """Consume text bound to one authorised clipboard snapshot and identity."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Clipboard payload consumption requires READY Core state.")
            decision = next(
                (item for item in self._decision_log.all() if item.id == approved_action.decision_id),
                None,
            )
            identity = decision.authorization.identity if decision and decision.authorization else None
            if identity is None:
                raise ValueError("The approved clipboard write has no authorised identity.")
            parameters = approved_action.parameters
            try:
                expected_change_count = int(parameters["expected_change_count"])
                expected_bytes = int(parameters["payload_bytes"])
            except (KeyError, ValueError) as error:
                raise ValueError("The approved clipboard write has invalid payload evidence.") from error
            if not 0 <= expected_change_count or not 0 <= expected_bytes <= 65_536:
                raise ValueError("The approved clipboard write exceeds its safety bounds.")
            return self._file_write_payloads.consume(
                parameters.get("payload_id", ""),
                owner_id=identity.id,
                target_path=f"clipboard:general:{expected_change_count}",
                expected_sha256=parameters.get("payload_sha256", ""),
                expected_byte_count=expected_bytes,
            )

    def stage_notification_payload(
        self, *, owner_id: str, title: str, body: str
    ) -> FileWritePayloadReference:
        """Stage one local notification without copying its text into records."""
        if "\0" in title or "\0" in body or not title.strip():
            raise ValueError("Notification payload requires a non-empty title without NUL characters.")
        text = title + "\0" + body
        if len(text.encode("utf-8")) > 16_384:
            raise ValueError("Notification payload exceeds the 16,384-byte limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Notification payload staging requires READY Core state.")
            return self._file_write_payloads.stage(
                target_path="notification:local", owner_id=owner_id, text=text,
            )

    def consume_notification_payload(self, approved_action: ApprovedAction) -> tuple[str, str]:
        """Consume one owner-bound notification payload after action approval."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Notification payload consumption requires READY Core state.")
            decision = next((item for item in self._decision_log.all() if item.id == approved_action.decision_id), None)
            identity = decision.authorization.identity if decision and decision.authorization else None
            if identity is None:
                raise ValueError("The approved notification has no authorised identity.")
            parameters = approved_action.parameters
            try:
                expected_bytes = int(parameters["payload_bytes"])
            except (KeyError, ValueError) as error:
                raise ValueError("The approved notification has invalid payload evidence.") from error
            text = self._file_write_payloads.consume(
                parameters.get("payload_id", ""), owner_id=identity.id,
                target_path="notification:local", expected_sha256=parameters.get("payload_sha256", ""),
                expected_byte_count=expected_bytes,
            )
            title, separator, body = text.partition("\0")
            if not separator or not title.strip():
                raise ValueError("The notification payload is invalid.")
            return title, body

    def stage_calendar_event_payload(
        self,
        *,
        owner_id: str,
        event: Mapping[str, object],
        target: str = "calendar:create_event",
    ) -> FileWritePayloadReference:
        """Stage one calendar event without copying its content into Core records."""
        if target != "calendar:create_event" and not target.startswith("calendar:update_event:"):
            raise ValueError("Unsupported calendar payload target.")
        text = json.dumps(dict(event), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if len(text.encode("utf-8")) > 16_384:
            raise ValueError("Calendar event payload exceeds the 16,384-byte limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Calendar payload staging requires READY Core state.")
            return self._file_write_payloads.stage(
                target_path=target, owner_id=owner_id, text=text,
            )

    def consume_calendar_event_payload(self, approved_action: ApprovedAction) -> Mapping[str, object]:
        """Consume one owner-bound event payload for an already approved action."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Calendar payload consumption requires READY Core state.")
            decision = next(
                (item for item in self._decision_log.all() if item.id == approved_action.decision_id),
                None,
            )
            identity = decision.authorization.identity if decision and decision.authorization else None
            if identity is None:
                raise ValueError("The approved calendar write has no authorised identity.")
            parameters = approved_action.parameters
            if approved_action.action == "macos.calendar.create_event":
                target = "calendar:create_event"
            elif approved_action.action == "macos.calendar.update_event":
                event_id = parameters.get("event_id", "")
                expected_last_modified = parameters.get("expected_last_modified", "")
                if not event_id or not expected_last_modified:
                    raise ValueError("The approved calendar update has invalid target evidence.")
                target = f"calendar:update_event:{event_id}:{expected_last_modified}"
            else:
                raise ValueError("The approved action cannot consume a calendar event payload.")
            try:
                expected_bytes = int(parameters["payload_bytes"])
            except (KeyError, ValueError) as error:
                raise ValueError("The approved calendar write has invalid payload evidence.") from error
            text = self._file_write_payloads.consume(
                parameters.get("payload_id", ""), owner_id=identity.id,
                target_path=target,
                expected_sha256=parameters.get("payload_sha256", ""),
                expected_byte_count=expected_bytes,
            )
            value = json.loads(text)
            if not isinstance(value, dict):
                raise ValueError("The calendar event payload is invalid.")
            return MappingProxyType(value)

    def handle_user_interaction(self, request: UserInteractionRequest) -> UserInteractionResponse:
        """Handle an explicit surface-neutral request without granting adapter authority."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can handle user interactions only in READY state.")
        input_diagnostic = None
        if request.user_text is not None:
            prepared = self.prepare_language_input(
                request_id=request.id,
                source=request.source,
                communication_mode=request.communication_mode.value,
                text=request.user_text,
                conversation_id=request.conversation_id,
                requested_at=request.requested_at,
            )
            input_diagnostic = dict(prepared.diagnostic())
        response = self._user_interactions.handle(self, request)
        with self._lock:
            if self._state is CoreState.READY:
                plan, meaning_diff = self.prepare_language_response(
                    request_id=request.id,
                    text=response.human_message,
                    origin=str(response.diagnostic.get("route", "user_interaction")),
                )
                language_diagnostic: dict[str, object] = {
                    "response": dict(plan.diagnostic()),
                    "meaning_diff": dict(meaning_diff.diagnostic()),
                }
            else:
                # A slow provider may finish after shutdown. Preserve its existing
                # result without reopening domains or retaining the completed turn.
                self._user_interactions.clear_temporary_references()
                language_diagnostic = {
                    "response": {"status": "not_prepared", "reason": "core_not_ready"},
                    "meaning_diff": {"status": "not_evaluated", "verified": False},
                }
        if input_diagnostic is not None:
            language_diagnostic["input"] = input_diagnostic
        return replace(
            response,
            diagnostic={**response.diagnostic, "aliz_language": language_diagnostic},
        )

    def search_local_resources(
        self,
        name_query: str,
        *,
        maximum_results: int = 20,
        kind: LocalResourceKind | None = None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Request only Platform-provided local resource facts through the Core.

        This is not a permission to use an item.  Selection and every visible
        operation remain separate Core-evaluated actions.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can search local resources only in READY state.")
            platform_adapter = self.runtime.engine_runtime.platform
        return platform_adapter.search_local_resources(
            name_query, maximum_results=maximum_results, kind=kind
        )

    def find_known_applications(
        self, name_query: str, *, maximum_results: int = 10
    ) -> tuple[dict[str, str], ...]:
        """Return only Platform-discovered application facts matching one name.

        This is a read-only Core query.  It deliberately exposes neither a
        generic executable path nor an application-launch operation; a later
        Interaction request must still select an exact catalog result and use
        the existing ApprovedAction boundary.
        """
        if not name_query.strip() or maximum_results < 1:
            raise ValueError("Application lookup requires a name and a positive result limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can search known applications only in READY state.")
            capability = self.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        query = self._normalise_application_name(name_query)
        matches: list[dict[str, str]] = []
        for item in catalog:
            if not isinstance(item, Mapping):
                continue
            name, path = item.get("name"), item.get("path")
            if not isinstance(name, str) or not isinstance(path, str):
                continue
            candidate = self._normalise_application_name(name)
            bundle_id = item.get("bundle_id")
            is_vscode_alias = (
                query == "visual studio code" and bundle_id == "com.microsoft.VSCode"
            )
            is_name_match = query == candidate or (len(query) >= 5 and query in candidate)
            if is_vscode_alias or is_name_match:
                matches.append({"name": name, "path": path})
        return tuple(sorted(matches, key=lambda item: (item["name"].casefold(), item["path"])))[:maximum_results]

    def teach_user_vocabulary_alias(
        self, alias: str, canonical_name: str, target_kind: VocabularyTargetKind
    ) -> UserVocabularyEntry:
        """Accept only an explicit alias for a currently verified local target."""
        if target_kind is not VocabularyTargetKind.APPLICATION:
            raise ValueError("Only application aliases are implemented in this foundation.")
        with self._lock:
            if self._state is not CoreState.READY or self._storage is None or self._storage.info.status is not StorageStatus.READY:
                raise RuntimeError("Persistent local vocabulary requires a ready encrypted local store.")
            if not self._identities.is_configured:
                raise RuntimeError("Persistent local vocabulary requires a configured local owner.")
        existing = self._user_vocabulary.resolve(alias, target_kind)
        if existing is not None:
            if self._normalise_application_name(existing.canonical_name) != self._normalise_application_name(canonical_name):
                raise ValueError("Forget the existing alias before assigning it to another target.")
            return existing
        matches = self.find_known_applications(canonical_name)
        canonical = next(
            (item["name"] for item in matches if self._normalise_application_name(item["name"]) == self._normalise_application_name(canonical_name)),
            None,
        )
        if canonical is None:
            raise ValueError("Vocabulary aliases require an exact Platform-discovered application name.")
        record = KnowledgeRecord(
            RecordMetadata(
                RecordType.KNOWLEDGE, self._identities.owner.id, "user_vocabulary",
                Sensitivity.PERSONAL, Retention.UNTIL_DELETED,
                Provenance("explicit_user_teaching"), AccessScope.PRIVATE,
            ),
            {"schema": "user_vocabulary_alias.v1", "alias": alias.strip(),
             "canonical_name": canonical, "target_kind": target_kind.value},
            "explicit_user_teaching", datetime.now(timezone.utc),
        )
        self._records.add(record)
        try:
            self.persist_record(record)
        except Exception:
            self._records.delete(record.metadata.id, self._identities.owner.id)
            raise
        return self._user_vocabulary.teach(alias, canonical, target_kind, record_id=record.metadata.id)

    def resolve_user_vocabulary_alias(
        self, alias: str, target_kind: VocabularyTargetKind
    ) -> UserVocabularyEntry | None:
        """Return a user-confirmed alias; callers must still re-query Platform facts."""
        return self._user_vocabulary.resolve(alias, target_kind)

    def describe_user_vocabulary(
        self, target_kind: VocabularyTargetKind | None = None
    ) -> tuple[UserVocabularyEntry, ...]:
        return self._user_vocabulary.list(target_kind)

    def forget_user_vocabulary_alias(self, alias: str, target_kind: VocabularyTargetKind) -> bool:
        """Delete one owner-controlled alias from the encrypted local store."""
        entry = self._user_vocabulary.resolve(alias, target_kind)
        if entry is None:
            return False
        if self._storage is None or self._storage.info.status is not StorageStatus.READY or entry.record_id is None:
            raise RuntimeError("Persistent local vocabulary is not ready.")
        if not self._storage.delete_record(entry.record_id):
            return False
        self._records.delete(entry.record_id, self._identities.owner.id)
        self._user_vocabulary.forget_entry(alias, target_kind)
        return True

    def describe_known_applications(self, *, maximum_results: int = 30) -> tuple[dict[str, str], ...]:
        """Return bounded, read-only names of Platform-discovered applications.

        This is an orientation query only.  It intentionally does not return a
        path, ApprovedAction or launch capability; opening a named application
        still goes through the separate proposal and authorisation boundary.
        """
        if maximum_results < 1:
            raise ValueError("Application listing requires a positive result limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can list known applications only in READY state.")
            capability = self.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        applications: list[dict[str, str]] = []
        for item in catalog:
            if not isinstance(item, Mapping):
                continue
            name = item.get("name")
            if isinstance(name, str) and name.strip():
                applications.append({"name": name})
        unique = {item["name"]: item for item in applications}
        return tuple(sorted(unique.values(), key=lambda item: item["name"].casefold()))[:maximum_results]

    def describe_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        """Return only bounded, native, read-only Shortcut names through Platform."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can list Shortcuts only in READY state.")
            platform_adapter = self.runtime.engine_runtime.platform
        return platform_adapter.list_shortcuts(maximum_results=maximum_results)

    def describe_fresh_authentication_capability(self) -> Mapping[str, object]:
        """Return a read-only Platform fact; do not request authentication here."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can describe fresh authentication capability only in READY state.")
            platform_adapter = self.runtime.engine_runtime.platform
        try:
            result = platform_adapter.discover_fresh_authentication_capability()
        except NotImplementedError:
            return {
                "available": False,
                "status": "not_implemented",
                "native_ui_started": False,
                "biometric_data_read": False,
                "password_read": False,
            }
        return MappingProxyType(dict(result))

    @staticmethod
    def _normalise_application_name(value: str) -> str:
        return " ".join("".join(character if character.isalnum() else " " for character in value.casefold()).split())

    def open_interaction_session(
        self, *, provider_id: str, model: str, source: str
    ) -> InteractionSessionIntroduction:
        """Open an explicit, local session with Core-authored identity and AI attribution."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can open interaction sessions only in READY state.")
        if self.is_remote_provider(provider_id):
            raise RuntimeError("Remote providers currently support explicit one-turn interactions only.")
        return self._interaction_sessions.open(self, provider_id=provider_id, model=model, source=source)

    def continue_interaction_session(self, session_id: str, user_message: str) -> InteractionSessionTurn:
        """Obtain one attributed AI contribution for an active ephemeral session."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can continue interaction sessions only in READY state.")
        return self._interaction_sessions.respond(self, session_id, user_message)

    def close_interaction_session(self, session_id: str) -> InteractionSessionSummary:
        """Close one session and discard its temporary conversation context."""
        return self._interaction_sessions.close(session_id)

    def generate_ai(self, request: AIProviderRequest) -> AIProviderResponse:
        """Request model output as data without persisting, deciding or executing it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can use AI providers only in READY state.")
            if self._ai_providers is None:
                raise RuntimeError("Core has no AI Provider Service.")
        if self.is_remote_provider(request.provider_id):
            raise RuntimeError("Remote AI providers require an explicit Core interaction and transmission approval.")
        return self._ai_providers.generate(request)

    def interact_ai(
        self,
        request: AIInteractionRequest,
        *,
        remote_summary: RemoteRequestSummary | None = None,
        remote_approval: RemoteTransmissionApproval | None = None,
    ) -> AIInteractionResponse:
        """Return explicit AI-generated content without deciding, storing or executing it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can handle AI interactions only in READY state.")
            session_snapshot = self._session_safety.snapshot
        if session_snapshot.state is SessionSafetyState.RESTRICTED:
            return AIInteractionResponse(
                request.id,
                request.provider_id,
                request.model,
                request.purpose,
                InteractionStatus.SESSION_RESTRICTED,
                datetime.now(timezone.utc),
                reason="The ALL-is-One local session is restricted.",
            )
        if self.is_remote_provider(request.provider_id):
            summary = remote_summary or RemoteRequestSummary(
                request.provider_id,
                request.model,
                request.id,
                frozenset({RemoteDataClass.USER_MESSAGE}),
            )
            decision = self.evaluate_remote_provider_request(summary, remote_approval)
            if not decision.is_permitted:
                return AIInteractionResponse(
                    request.id,
                    request.provider_id,
                    request.model,
                    request.purpose,
                    InteractionStatus.REMOTE_TRANSMISSION_DENIED,
                    datetime.now(timezone.utc),
                    reason=decision.status.value,
                )
        return self._ai_interactions.interact(request)

    def is_remote_provider(self, provider_id: str) -> bool:
        """Reveal only whether a provider has an explicit remote security profile."""
        return any(profile.provider_id == provider_id for profile in self._remote_provider_security.profiles)

    def describe_ai_options(self) -> tuple[dict[str, object], ...]:
        """Return Core-controlled, non-secret provider choices for an Interaction adapter."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can describe AI options only in READY state.")
            providers = self._ai_providers
        if providers is None:
            return ()
        options: list[dict[str, object]] = []
        for provider_id in providers.provider_ids:
            try:
                availability = providers.availability(provider_id)
                models = tuple(model.name for model in providers.list_models(provider_id))
            except (AIProviderError, ProviderNotFoundError) as error:
                options.append(
                    {"provider_id": provider_id, "status": "error", "reason": str(error), "models": (), "data_route": "unknown"}
                )
                continue
            options.append(
                {
                    "provider_id": provider_id,
                    "status": availability.status.value,
                    "reason": availability.reason,
                    "models": models,
                    "data_route": "remote" if self.is_remote_provider(provider_id) else "local",
                }
            )
        return tuple(options)

    def build_verified_core_context(self, provider_id: str, model: str) -> VerifiedCoreContext:
        """Return bounded, Core-controlled identity and capability facts for a provider."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can build provider context only in READY state.")
        if not provider_id.strip() or not model.strip():
            raise ValueError("Provider context requires an explicit provider and model.")
        snapshot = self.inspect_self()
        capabilities = tuple(
            sorted(
                name
                for name, details in snapshot.capabilities.details.items()
                if isinstance(details, Mapping) and details.get("available") is True
            )
        )[:48]
        raw_skills = snapshot.runtime_state.details.get("skill_ids", ())
        skills = tuple(sorted(str(skill) for skill in raw_skills if str(skill).strip()))[:48]
        return VerifiedCoreContext(
            "ALL-is-One",
            "Core-governed digital assistant system",
            self.runtime.constitution.version,
            "ALL-is-One Core governs identity, rules, approvals and canonical local state.",
            provider_id,
            model,
            "remote" if self.is_remote_provider(provider_id) else "local",
            "not_shared",
            "not_shared",
            "temporary_session_not_persisted",
            verified_capabilities=capabilities,
            verified_skills=skills,
        )

    def evaluate_remote_provider_request(
        self,
        summary: RemoteRequestSummary,
        approval: RemoteTransmissionApproval | None,
    ) -> RemoteTransmissionDecision:
        """Evaluate a future remote transmission without accessing its credential or network."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can evaluate remote providers only in READY state.")
        return self._remote_provider_security.evaluate(summary, approval)

    def run_skill(self, request: SkillRequest) -> SkillResult:
        """Run an explicit, capability-checked read-only Skill without side effects."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can run Skills only in READY state.")
            runtime = self.runtime
        return self._skills.execute(runtime, request)

    def approve_action(
        self, decision_id: str, approval: ExplicitActionApproval
    ) -> ActionAuthorizationResult:
        """Turn one proposed Core decision into a one-use execution authorisation.

        This method does not execute an application or file operation.  A
        future Integration must consume the resulting authorisation separately.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can approve actions only in READY state.")
            decision = next((item for item in self._decision_log.all() if item.id == decision_id), None)
            if decision is None:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.NOT_FOUND,
                    "No current Core decision has this identifier.",
                )
            requirements = decision.policy_requirements
            if requirements is not None and requirements.requires_high_risk_confirmation:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.HIGH_RISK_CONFIRMATION_REQUIRED,
                    "This high-risk action needs a short-lived explicit confirmation and fresh platform authentication.",
                )
            return self._approved_actions.issue(decision, approval)

    def approve_high_risk_action(
        self,
        decision_id: str,
        confirmation_id: str,
        approval: ExplicitActionApproval,
        fresh_authentication: FreshPlatformAuthenticationEvidence,
    ) -> ActionAuthorizationResult:
        """Bind one clear confirmation and fresh native evidence to one high-risk action.

        The platform is responsible for producing the opaque evidence.  This
        Core method neither shows a biometric prompt nor receives a password.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can approve high-risk actions only in READY state.")
            decision = next((item for item in self._decision_log.all() if item.id == decision_id), None)
            if decision is None:
                return ActionAuthorizationResult(ActionAuthorizationStatus.NOT_FOUND, "No current Core decision has this identifier.")
            requirements = decision.policy_requirements
            identity = decision.authorization.identity if decision.authorization is not None else None
            if (
                requirements is None
                or not requirements.requires_high_risk_confirmation
                or identity is None
            ):
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.SESSION_SCOPE_NOT_APPLICABLE,
                    "This approval path is reserved for a high-risk owner decision.",
                )
            confirmation = self._high_risk_confirmations.validate(confirmation_id, decision_id)
            if confirmation.status is not HighRiskConfirmationStatus.READY:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.HIGH_RISK_CONFIRMATION_REQUIRED,
                    confirmation.reason,
                )
            if fresh_authentication.subject_id != identity.id:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED,
                    "The fresh platform authentication does not belong to the authorised owner.",
                )
            if fresh_authentication.operation_id != decision.id:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED,
                    "The fresh platform authentication is not bound to this exact high-risk operation.",
                )
            if not self._fresh_authentication_requests.validate_evidence(
                fresh_authentication,
                operation_id=decision.id,
                subject_id=identity.id,
            ):
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED,
                    "The fresh platform authentication does not match a current Core-issued authentication request.",
                )
            if fresh_authentication.expires_at - fresh_authentication.issued_at > timedelta(
                seconds=self._security_settings.fresh_authentication_seconds
            ):
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED,
                    "The fresh platform authentication window exceeds the current owner-selected limit.",
                )
            evidence_status = self._fresh_authentication_evidence.consume(
                fresh_authentication,
                expected_platform=fresh_authentication.platform_id,
                expected_subject=identity.id,
            )
            if evidence_status is not EvidenceConsumptionStatus.ACCEPTED:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.FRESH_AUTHENTICATION_REQUIRED,
                    f"Fresh platform authentication is not usable: {evidence_status.value}.",
                )
            return self._approved_actions.issue(decision, approval)

    def authorize_active_owner_session_action(self, decision_id: str) -> ActionAuthorizationResult:
        """Issue one medium-risk authorisation only for the current active local owner session.

        This is deliberately not a persistent permission and never runs an
        Integration.  Locking, pausing, owner mismatch or any high-risk policy
        prevents issuance.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can authorise actions only in READY state.")
            decision = next((item for item in self._decision_log.all() if item.id == decision_id), None)
            if decision is None:
                return ActionAuthorizationResult(ActionAuthorizationStatus.NOT_FOUND, "No current Core decision has this identifier.")
            requirements = decision.policy_requirements
            if (
                requirements is None
                or not requirements.allows_active_owner_session_authorization
                or decision.status is not DecisionStatus.PROPOSED
            ):
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.SESSION_SCOPE_NOT_APPLICABLE,
                    "Only a medium-risk proposal explicitly covered by the active owner session can use this path.",
                )
            authentication = self._active_owner_session_authentication(decision)
            if authentication is None:
                return ActionAuthorizationResult(
                    ActionAuthorizationStatus.OWNER_SESSION_UNAVAILABLE,
                    "The bound local owner session is not currently verified as active and unlocked.",
                )
            return self._approved_actions.issue(
                decision,
                ExplicitActionApproval(decision.id, authentication.identity_id, "core.active_owner_session"),
            )

    def prepare_high_risk_confirmation(self, decision_id: str) -> HighRiskConfirmationResult:
        """Give an Interaction surface the exact short-lived question for one high-risk decision."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can prepare high-risk confirmation only in READY state.")
            decision = next((item for item in self._decision_log.all() if item.id == decision_id), None)
            if decision is None:
                return HighRiskConfirmationResult(
                    HighRiskConfirmationStatus.NOT_FOUND,
                    "No current Core decision has this identifier.",
                )
            return self._high_risk_confirmations.prepare(decision)

    def prepare_fresh_authentication_request(
        self, decision_id: str, confirmation_id: str
    ) -> FreshPlatformAuthenticationRequest:
        """Prepare one opaque native-authentication request after explicit high-risk confirmation.

        This only describes what a future Platform adapter may ask the OS to
        confirm.  It does not display a prompt or access passwords/biometrics.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can prepare fresh authentication only in READY state.")
            decision = next((item for item in self._decision_log.all() if item.id == decision_id), None)
            if decision is None or decision.authorization is None or decision.authorization.identity is None:
                raise ValueError("Fresh authentication requires a current authorised high-risk decision.")
            requirements = decision.policy_requirements
            if requirements is None or not requirements.requires_fresh_authentication:
                raise ValueError("This decision does not require fresh authentication.")
            confirmation = self._high_risk_confirmations.validate(confirmation_id, decision_id)
            if confirmation.status is not HighRiskConfirmationStatus.READY:
                raise ValueError(confirmation.reason)
            device_id = decision.authentication_device_id
            if not device_id or ":" not in device_id:
                raise ValueError(
                    "Fresh authentication requires a platform-qualified trusted device context."
                )
            platform_id = device_id.partition(":")[0]
            return self._fresh_authentication_requests.prepare(
                platform_id=platform_id,
                subject_id=decision.authorization.identity.id,
                operation_id=decision.id,
                purpose="high_risk_operation_confirmation",
            )

    def collect_fresh_authentication_evidence(
        self, request: FreshPlatformAuthenticationRequest
    ) -> FreshPlatformAuthenticationEvidence:
        """Ask the active Platform to show native UI for one exact Core challenge."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can request native authentication only in READY state.")
            if not self._fresh_authentication_requests.is_pending(request):
                raise ValueError("Fresh authentication requires an exact, current Core challenge.")
            platform_adapter = self.runtime.engine_runtime.platform
        evidence = platform_adapter.collect_fresh_authentication_evidence(request)
        if (
            evidence.challenge_id != request.challenge_id
            or evidence.operation_id != request.operation_id
            or evidence.subject_id != request.subject_id
            or evidence.platform_id != request.platform_id
        ):
            raise ValueError("Native authentication evidence does not match the Core challenge.")
        return evidence

    def consume_approved_action(self, action_id: str) -> ActionAuthorizationResult:
        """Validate one authorisation before a later Integration performs its one attempt."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can validate actions only in READY state.")
            return self._approved_actions.consume(action_id)

    def record_action_execution(self, result: ActionExecutionResult) -> None:
        """Accept only a result that exactly matches a consumed Core authorisation."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can record action execution only in READY state.")
            action = self._approved_actions.get(result.approved_action_id)
            if action is None or not self._approved_actions.is_consumed(action.id):
                raise ValueError("Execution results require a consumed Core authorisation.")
            if (
                result.action != action.action
                or result.capability != action.capability
                or dict(result.parameters) != dict(action.parameters)
            ):
                raise ValueError("Execution result does not match its approved action target.")
            self._action_execution_log.append(result)

    def initialize_storage(self) -> StorageInfo:
        """Explicitly create an empty store; first-user setup remains a later workflow."""
        if self._storage is None:
            raise RuntimeError("Core has no Storage Service.")
        return self._storage.open(create=True)

    def persist_record(self, record: CoreRecord) -> None:
        """Persist an already-authorised business record through the Storage boundary."""
        if self._storage is None:
            raise RuntimeError("Core has no Storage Service.")
        self._storage.save_record(record)

    @property
    def cognition_status(self) -> CognitionServiceSnapshot:
        return self._cognition.snapshot

    @property
    def aliz_domain_snapshot(self) -> AlizDomainSnapshot:
        """Expose display-safe Alíz lifecycle facts, never domain service handles."""
        return self._aliz_domains.snapshot

    def prepare_language_input(
        self,
        *,
        request_id: str,
        source: str,
        communication_mode: str,
        text: str,
        conversation_id: str | None = None,
        requested_at: datetime | None = None,
    ) -> LanguagePreparation:
        """Create one transient, uninterpreted Language envelope."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Language preparation requires READY Core state.")
        return self._aliz_domains.prepare_language_input(
            request_id=request_id,
            source=source,
            communication_mode=communication_mode,
            text=text,
            conversation_id=conversation_id,
            requested_at=requested_at,
        )

    def prepare_language_response(
        self, *, request_id: str, text: str, origin: str
    ) -> tuple[ResponsePlan, MeaningDiff]:
        """Describe one existing response without rewriting or interpreting it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Language response preparation requires READY Core state.")
        return self._aliz_domains.prepare_language_response(
            request_id=request_id, text=text, origin=origin
        )

    def respond_with_local_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        """Use the deterministic Cognition path without provider escalation access."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Local cognition requests require READY Core state.")
        return self._aliz_domains.respond_with_local_cognition(
            statements, language=language
        )

    def respond_with_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        escalation_request: ProviderEscalationRequest | None = None,
        policy: ProviderEscalationPolicy | None = None,
        ai_request: AIInteractionRequest | None = None,
        model_version: str | None = None,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core cognition requests require READY state.")
        return self._cognition.respond(
            statements,
            escalation_request=escalation_request,
            policy=policy,
            ai_request=ai_request,
            model_version=model_version,
            language=language,
        )

    def write_approved_learning(
        self,
        proposal: LearningProposal,
        review: LearningProposalReview,
        *,
        target: LearningRecordTarget,
    ) -> MemoryRecord | KnowledgeRecord:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical learning writes require READY Core state.")
        return self._learning_writes.write(proposal, review, target=target)

    def read_canonical_learning(
        self,
        record_ids: tuple[str, ...],
        *,
        requester_id: str,
    ) -> tuple[CognitionStatement, ...]:
        """Read explicitly selected, reviewed canonical learning into Cognition."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical learning reads require READY Core state.")
        return self._canonical_learning_intake.read(
            record_ids,
            requester_id=requester_id,
        )

    def respond_from_canonical_sources(
        self,
        selection: CanonicalSourceSelection,
        *,
        subject_id: str,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> CognitionOrchestrationResult:
        """Compose a provider-free answer from explicitly selected local records."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Local knowledge responses require READY Core state.")
        return self._local_knowledge_responses.respond(
            selection,
            subject_id=subject_id,
            language=language,
        )

    def propose_canonical_record_lifecycle(
        self,
        *,
        record_id: str,
        requester_id: str,
        action: CanonicalLifecycleAction,
        replacement_value: object | None = None,
        expires_at: datetime | None = None,
    ) -> CanonicalRecordLifecycleProposal:
        """Prepare a visible lifecycle proposal; this does not mutate Storage."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical lifecycle review requires READY Core state.")
        return self._canonical_record_lifecycle.propose(
            record_id=record_id,
            requester_id=requester_id,
            action=action,
            replacement_value=replacement_value,
            expires_at=expires_at,
        )

    def approve_canonical_record_lifecycle(
        self,
        proposal: CanonicalRecordLifecycleProposal,
        *,
        reviewer_id: str,
    ) -> CanonicalRecordLifecycleProposal:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical lifecycle approval requires READY Core state.")
        return self._canonical_record_lifecycle.approve(
            proposal,
            reviewer_id=reviewer_id,
        )

    def execute_canonical_record_lifecycle(
        self,
        proposal: CanonicalRecordLifecycleProposal,
    ) -> CanonicalLifecycleExecutionResult:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical lifecycle execution requires READY Core state.")
        return self._canonical_record_lifecycle_execution.execute(proposal)

    def describe_canonical_knowledge(
        self,
        record_id: str,
        *,
        requester_id: str,
    ) -> CanonicalKnowledgeReviewView:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical knowledge review requires READY Core state.")
        return self._canonical_knowledge_reviews.view(record_id, requester_id=requester_id)

    def answer_knowledge_query(
        self,
        query: KnowledgeQuery,
        *,
        confidence_policy: LocalResponseConfidencePolicy = LocalResponseConfidencePolicy(),
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> LocalAnswerPipelineResult:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Knowledge queries require READY Core state.")
        return self._local_answer_pipeline.run(
            query,
            confidence_policy=confidence_policy,
            language=language,
        )

    def start(self, engine_runtime: EngineRuntime) -> CoreRuntime:
        """Build CoreRuntime and subscribe to platform-neutral events."""
        with self._lock:
            if self._state is CoreState.READY:
                return self.runtime
            if self._state not in (CoreState.CREATED, CoreState.STOPPED):
                raise RuntimeError(f"Cannot start Core from state: {self._state.value}")
            self._state = CoreState.STARTING
            self._received_event_count = 0
            self._last_event = None
            self._decision_log.clear()
            self._action_execution_log.clear()
            unsubscribe = None
            try:
                if self._security.is_configured:
                    if not self._identities.is_configured:
                        raise RuntimeError("A configured Security Foundation requires an owner identity.")
                    if self._security.owner_ids != (self._identities.owner.id,):
                        raise RuntimeError(
                            "Security Foundation ownership must match the active owner identity."
                        )
                constitution = ConstitutionReference.load(self._constitution_path)
                capabilities = CapabilityRegistry.from_discovery(engine_runtime.discovery_snapshot)
                self._tasks.unbind_persistent_storage()
                self._tasks.clear()
                if self._storage is not None:
                    storage_info = self._storage.open(create=False)
                    if storage_info.status is StorageStatus.READY and self._identities.is_configured:
                        if self._security_settings_storage is not None:
                            stored_settings = self._security_settings_storage.load(self._identities.owner)
                            if stored_settings is not None:
                                self._activate_security_settings(stored_settings)
                        restored_records = self._storage.restore_records()
                        for record in restored_records:
                            self._records.add(record)
                        self._tasks.bind_persistent_storage(
                            self._storage, owner_id=self._identities.owner.id
                        )
                        self._tasks.restore_from_records(restored_records)
                        self._user_vocabulary.restore(
                            record
                            for record in self._records.query(
                                self._identities.owner.id, record_type=RecordType.KNOWLEDGE
                            )
                            if isinstance(record, KnowledgeRecord)
                        )
                unsubscribe = engine_runtime.subscribe_events(self._receive_event)
                aliz_snapshot = self._aliz_domains.start(
                    memory_persistence_available=(
                        self._storage is not None
                        and self._storage.info.status is StorageStatus.READY
                    )
                )
                if aliz_snapshot.cognition.get("state") not in {"ready", "degraded"}:
                    raise RuntimeError("Cognition service failed to enter a runtime state.")
                self._runtime = CoreRuntime(
                    engine_runtime,
                    constitution,
                    capabilities,
                    self._identities,
                    self._security,
                    self._records,
                    self._storage,
                    self._ai_providers,
                    self._ai_interactions,
                    self._skills,
                    self._self_model,
                    self._integrity,
                    self._session_safety,
                    self._local_platform_authentication,
                    self._cognition,
                )
                self._unsubscribe = unsubscribe
                self._state = CoreState.READY
                self._logger.info("ALL-is-One Core is ready with Constitution v%s.", constitution.version)
                return self._runtime
            except Exception:
                if unsubscribe is not None:
                    unsubscribe()
                self._aliz_domains.stop()
                self._runtime = None
                self._unsubscribe = None
                self._state = CoreState.FAILED
                self._logger.exception("ALL-is-One Core startup failed.")
                raise

    def evaluate(self, request: EvaluationRequest) -> CoreDecision:
        """Prepare an explainable action proposal without executing anything."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can evaluate requests only in READY state.")

            decision = self._evaluate_request(request)
            self._decision_log.append(decision)

        self._logger.info("Core decision %s for request %s.", decision.status, request.id)
        return decision

    def propose_operation(self, request: OperationRequest) -> CoreDecision:
        """Apply Core-owned operation semantics before evaluating one user action.

        Skills may validate that a platform target exists, but cannot declare a
        new capability, impact or arbitrary parameter shape for a registered
        operation. This method still only returns a Core decision; it never
        authorises or executes the action.
        """
        contract, capability = self._operation_contracts.resolve(request)
        return self.evaluate(
            EvaluationRequest.from_user_request(
                source=request.source,
                requested_action=contract.action,
                capability=capability,
                impact=contract.impact,
                action_parameters=request.parameters,
                operation_kind=contract.kind.value,
                authentication=request.authentication,
            )
        )

    def canonicalize_provider_intent(
        self, claim: TranslatedLocalIntent, *, provider_id: str, model_id: str
    ) -> CanonicalIntent:
        """Normalize one provider claim without resolving, approving or executing it.

        The returned CanonicalIntent is an ephemeral Core object.  It has no
        path, capability, policy result or ApprovedAction.  A later layer must
        still resolve its label through Platform facts and request a registered
        Operation Contract before the normal policy/approval path can begin.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can canonicalize intent claims only in READY state.")
        return self._canonical_intents.from_provider_claim(
            claim, provider_id=provider_id, model_id=model_id
        )

    def resolve_canonical_intent(self, intent: CanonicalIntent) -> IntentResolution:
        """Resolve a bounded intent only from current, read-only Platform facts.

        The result may report no target, one target or an ambiguity.  It does
        not select an ambiguous target, construct an operation, evaluate a
        Policy or call an Integration.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can resolve canonical intents only in READY state.")
        if intent.kind in {
            CanonicalIntentKind.REVEAL_LOCAL_RESOURCE,
            CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE,
        }:
            resource_kind = (
                LocalResourceKind.DIRECTORY
                if intent.kind is CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE
                else None
            )
            return self._intent_resolutions.resolve(
                intent,
                resource_candidates=self.search_local_resources(
                    intent.target_label or "", maximum_results=10, kind=resource_kind
                ),
            )
        if intent.kind is CanonicalIntentKind.OPEN_VERIFIED_APPLICATION:
            return self._intent_resolutions.resolve(
                intent,
                application_candidates=self.find_known_applications(intent.target_label or "", maximum_results=10),
            )
        return self._intent_resolutions.resolve(intent)

    def assess_resolved_intent(self, resolution: IntentResolution) -> IntentPolicyAssessment:
        """Classify a resolved intent before any Operation Contract is selected.

        This pre-gate never consumes an approval and cannot create an
        executable request.  It only prevents an unresolved or unsupported
        intent from reaching the later contract bridge.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can assess resolved intents only in READY state.")
        return self._intent_policy.assess(resolution)

    def build_intent_operation_draft(
        self, resolution: IntentResolution, assessment: IntentPolicyAssessment
    ) -> IntentOperationDraft:
        """Build a contract-valid draft without evaluating or executing it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can build intent operation drafts only in READY state.")
            platform_details = self.runtime.engine_runtime.discovery_snapshot.get("platform", {})
        system = platform_details.get("system", "") if isinstance(platform_details, Mapping) else ""
        vscode_path = None
        if resolution.intent.kind is CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE:
            vscode_matches = self.find_known_applications("Visual Studio Code", maximum_results=2)
            if len(vscode_matches) == 1:
                vscode_path = vscode_matches[0]["path"]
        return self._intent_operation_bridge.build(
            resolution, assessment, platform_system=system, vscode_application_path=vscode_path
        )

    def prepare_intent_decision(self, intent: CanonicalIntent) -> IntentDecisionPreparation:
        """Prepare the whole intent chain without proposing or executing work."""
        resolution = self.resolve_canonical_intent(intent)
        assessment = self.assess_resolved_intent(resolution)
        draft = self.build_intent_operation_draft(resolution, assessment)
        return IntentDecisionPreparation(
            intent,
            resolution,
            assessment,
            draft,
            self._intent_reviews.build(resolution, assessment, draft),
        )

    def propose_prepared_intent(self, preparation: IntentDecisionPreparation) -> CoreDecision:
        """Explicitly turn one ready prepared intent into the normal Core proposal.

        This consumes no approval and never invokes an Integration; callers
        still need the existing ApprovedAction path after the returned decision.
        """
        if preparation.operation_draft.request is None:
            raise ValueError("Only a contract-ready intent preparation can be proposed.")
        return self.propose_operation(preparation.operation_draft.request)

    def stop(self) -> None:
        """Remove the event subscription and release runtime references."""
        with self._lock:
            if self._state is CoreState.STOPPED:
                return
            if self._state is CoreState.CREATED:
                self._aliz_domains.stop()
                self._user_interactions.clear_temporary_references()
                self._state = CoreState.STOPPED
                return
            self._state = CoreState.STOPPING
            unsubscribe = self._unsubscribe
            self._unsubscribe = None
            self._runtime = None
            try:
                if unsubscribe is not None:
                    unsubscribe()
            finally:
                self._aliz_domains.stop()
                self._interaction_sessions.clear()
                self._user_interactions.clear_temporary_references()
                self._task_context_reviews.clear()
                self._tasks.clear()
                self._approved_actions.clear()
                self._high_risk_confirmations.clear()
                self._fresh_authentication_evidence.clear()
                self._fresh_authentication_requests.clear()
                self._action_execution_log.clear()
                self._records.clear_session()
                if self._storage is not None:
                    self._storage.close()
                self._state = CoreState.STOPPED
                self._logger.info("ALL-is-One Core stopped.")

    def _receive_event(self, event: PlatformEvent) -> None:
        """Record receipt transparently; interpretation belongs to later work."""
        with self._lock:
            accepts_ready_event = self._state is CoreState.READY
            accepts_startup_session_boundary = (
                self._state is CoreState.STARTING
                and event.category is EventCategory.SESSION
            )
            if not accepts_ready_event and not accepts_startup_session_boundary:
                return
            self._received_event_count += 1
            self._last_event = event
            self._session_safety.observe(event)
        self._logger.info("Platform event received: %s from %s.", event.type, event.source)

    def _evaluate_request(self, request: EvaluationRequest) -> CoreDecision:
        if not request.source.strip():
            return self._decision(
                request,
                DecisionStatus.INSUFFICIENT_INFORMATION,
                "The request source is required for an explainable decision.",
            )
        if request.requested_action is None:
            return self._decision(
                request,
                DecisionStatus.NO_ACTION,
                "The request contains an observation but no proposed action.",
            )
        if not request.requested_action.strip() or not request.capability:
            return self._decision(
                request,
                DecisionStatus.INSUFFICIENT_INFORMATION,
                "A requested action and capability are required for evaluation.",
            )
        if not self.runtime.capabilities.is_available(request.capability):
            return self._decision(
                request,
                DecisionStatus.UNSUPPORTED,
                f"The capability '{request.capability}' is unavailable.",
            )

        policy = self._policy_evaluator.evaluate(request)
        if not policy.allowed:
            return self._decision(
                request,
                (
                    DecisionStatus.CONSTITUTIONAL_CONFLICT
                    if policy.constitutional_conflict
                    else DecisionStatus.REJECTED
                ),
                policy.reason,
                constitutional_references=policy.constitutional_references,
                policy_requirements=policy.requirements,
            )
        policy_requirements = policy.requirements
        if (
            policy_requirements is not None
            and policy_requirements.requires_active_local_session
            and self._session_safety.snapshot.state is not SessionSafetyState.ACTIVE
        ):
            return self._decision(
                request,
                DecisionStatus.SESSION_RESTRICTED,
                "This operation policy requires an active local ALL-is-One session.",
                policy_requirements=policy_requirements,
            )

        risk = self._risk_evaluator.evaluate(request)
        authorization_requirement = self._combined_authorization_requirement(
            request.authorization_requirement,
            policy_requirements.authorization_requirement if policy_requirements is not None else None,
        )
        policy_is_high = policy_requirements is not None and policy_requirements.level.value == "high"
        authorization = self._authorization_evaluator.evaluate(
            self._identities,
            request.authentication,
            authorization_requirement,
            risk is RiskLevel.SIGNIFICANT or policy_is_high,
        )
        if authorization.status is not AuthorizationStatus.PERMITTED:
            return self._decision(
                request,
                DecisionStatus(authorization.status.value),
                authorization.reason,
                risk=risk,
                constitutional_references=("ALL_IS_ONE_ALKOTMANY.md#5", "ALL_IS_ONE_ALKOTMANY.md#19"),
                authorization=authorization,
                policy_requirements=policy_requirements,
            )

        security: SecurityDecision | None = None
        if risk is RiskLevel.SIGNIFICANT or policy_is_high:
            security = self._security.evaluate_sensitive_device(
                request.authentication.device_id if request.authentication else None
            )
            if security.status is not SecurityStatus.PERMITTED:
                return self._decision(
                    request,
                    DecisionStatus(security.status.value),
                    security.reason,
                    risk=risk,
                    constitutional_references=(
                        "ALL_IS_ONE_ALKOTMANY.md#13",
                        "ALL_IS_ONE_ALKOTMANY.md#19",
                    ),
                    authorization=authorization,
                    security=security,
                    policy_requirements=policy_requirements,
                )

        approval = (
            policy_requirements.approval_status
            if policy_requirements is not None
            else self._approval_evaluator.evaluate(risk)
        )
        if (
            policy_requirements is not None
            and policy_requirements.allows_active_owner_session_authorization
            and self._security_settings.allow_active_owner_session_for_medium
            and self._active_owner_session_authentication_for_request(request, authorization) is not None
        ):
            approval = ApprovalStatus.NOT_REQUIRED
        proposal = ActionProposal(
            request.id,
            request.requested_action,
            request.capability,
            approval,
            request.action_parameters,
        )
        if approval is ApprovalStatus.REQUIRED:
            return self._decision(
                request,
                DecisionStatus.APPROVAL_REQUIRED,
                "The proposed action requires explicit approval under the registered operation policy.",
                risk=risk,
                approval_status=approval,
                constitutional_references=("ALL_IS_ONE_ALKOTMANY.md#19",),
                action_proposal=proposal,
                authorization=authorization,
                security=security,
                policy_requirements=policy_requirements,
            )
        return self._decision(
            request,
            DecisionStatus.PROPOSED,
            "The action is a non-executable proposal under the registered operation policy.",
            risk=risk,
            approval_status=approval,
            constitutional_references=("ALL_IS_ONE_ALKOTMANY.md#11", "ALL_IS_ONE_ALKOTMANY.md#13"),
            action_proposal=proposal,
            authorization=authorization,
            security=security,
            policy_requirements=policy_requirements,
        )

    def _active_owner_session_authentication_for_request(
        self, request: EvaluationRequest, authorization: AuthorizationDecision
    ) -> AuthenticationContext | None:
        """Return only a matching, currently unlocked, explicitly bound owner context."""
        if self._local_platform_authentication is None or authorization.identity is None:
            return None
        snapshot = self._local_platform_authentication.inspect()
        authentication = snapshot.authentication
        if authentication is None or request.authentication is None:
            return None
        if authorization.identity.role.value != "owner":
            return None
        if authentication.identity_id != request.authentication.identity_id:
            return None
        if authentication.device_id != request.authentication.device_id:
            return None
        return authentication

    def _active_owner_session_authentication(self, decision: CoreDecision) -> AuthenticationContext | None:
        """Re-check the live local session immediately before session-scoped issuance."""
        if self._local_platform_authentication is None or decision.authorization is None:
            return None
        identity = decision.authorization.identity
        if identity is None or identity.role.value != "owner":
            return None
        snapshot = self._local_platform_authentication.inspect()
        authentication = snapshot.authentication
        if authentication is None or authentication.identity_id != identity.id:
            return None
        return authentication

    @staticmethod
    def _decision(
        request: EvaluationRequest,
        status: DecisionStatus,
        reason: str,
        *,
        risk: RiskLevel = RiskLevel.NONE,
        approval_status: ApprovalStatus = ApprovalStatus.NOT_REQUIRED,
        constitutional_references: tuple[str, ...] = (),
        action_proposal: ActionProposal | None = None,
        authorization: AuthorizationDecision | None = None,
        security: SecurityDecision | None = None,
        policy_requirements: OperationPolicyRequirements | None = None,
    ) -> CoreDecision:
        return CoreDecision(
            request_id=request.id,
            status=status,
            reason=reason,
            risk=risk,
            approval_status=approval_status,
            constitutional_references=constitutional_references,
            action_proposal=action_proposal,
            authorization=authorization,
            security=security,
            policy_requirements=policy_requirements,
            authentication_device_id=(
                request.authentication.device_id if request.authentication is not None else None
            ),
        )

    @staticmethod
    def _combined_authorization_requirement(
        requested: AuthorizationRequirement,
        policy: AuthorizationRequirement | None,
    ) -> AuthorizationRequirement:
        """Apply the stricter policy minimum without weakening a request rule."""
        if policy is None:
            return requested
        return AuthorizationRequirement(
            minimum_assurance=max(requested.minimum_assurance, policy.minimum_assurance),
            owner_only=requested.owner_only or policy.owner_only,
        )

    @staticmethod
    def _default_constitution_path() -> Path:
        return Path(__file__).resolve().parents[2] / "Docs" / "Constitution" / "ALL_IS_ONE_ALKOTMANY.md"
