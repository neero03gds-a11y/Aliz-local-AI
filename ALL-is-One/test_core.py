from __future__ import annotations

import platform
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core, CoreState
from Core.ai_provider import AIModel, AIProviderRequest, AIProviderResponse, AIProviderService, ProviderAvailability, ProviderStatus
from Core.ai_interaction import AIInteractionRequest, InteractionStatus
from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityEntry,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)
from Core.remote_provider_security import (
    RemoteAuthorizationStatus,
    RemoteDataClass,
    RemoteProviderProfile,
    RemoteProviderSecurityService,
    RemoteRequestSummary,
    RemoteTransmissionApproval,
)
from Core.skill_runtime import SkillDescriptor, SkillRequest, SkillResult, SkillRuntime, SkillStatus
from Core.Identity.identity import (
    AssuranceLevel,
    AuthenticationContext,
    AuthorizationRequirement,
    AuthorizationStatus,
    IdentityRegistry,
    RecoveryPlanState,
    UserRole,
)
from Core.Identity.security import SecurityFoundation, SecurityStatus
from Core.records import (
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.storage import StorageService, StorageStatus
from Core.integrity import IntegrityService
from Core.self_model import SelfModelStatus
from Core.task_service import TaskStatus
from Core.user_interaction import UserInteractionKind, UserInteractionRequest, UserInteractionStatus
from Core.decision import (
    ActionImpact,
    ApprovalStatus,
    DecisionStatus,
    EvaluationRequest,
    PolicyResult,
)
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter
from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Skills.system_orientation import SystemOrientationSkill
from Skills.platform_environment_orientation import PlatformEnvironmentOrientationSkill


class FakePlatform(PlatformAdapter):
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self) -> None:
        pass

    def stop_monitor(self) -> None:
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True


def _engine_runtime(platform: FakePlatform) -> EngineRuntime:
    return EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None),
        platform=platform,
        discovery_snapshot={
            "platform": {"system": "Darwin"},
            "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}},
            "ai": {"ollama": {"command_available": True, "service_available": False}},
            "voice": {
                "speech_output": {"available": True, "status": "discovered_only"},
                "speech_input": {"available": False, "status": "not_integrated"},
            },
            "software": {
                "application_catalog": ({"name": "Finder", "bundle_id": "com.apple.finder"},),
                "tool_catalog": {"git": {"available": True}, "vscode": {"available": False}},
            },
        },
    )


def _constitution(path: Path) -> Path:
    path.write_text("# Test Constitution\n\n**Verzió:** 1.0\n", encoding="utf-8")
    return path


def _test_integrity(directory: str) -> IntegrityService:
    """Test a known fixture baseline, not the developer's mutable checkout."""
    root = Path(directory) / "integrity-fixture"
    for name, content in {
        "ALL-is-One/Core/example.py": "# fixture\n",
        "ALL-is-One/main.py": "# fixture\n",
        "ALL-is-One/config/engine.example.json": "{}\n",
        "requirements.txt": "# fixture\n",
        "Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md": "# Test Constitution\n",
    }.items():
        source = root / name
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text(content, encoding="utf-8")
    service = IntegrityService(root)
    service.write_local_manifest()
    return service


def _configured_identity() -> tuple[IdentityRegistry, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    return identities, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)


def _configured_security(identities: IdentityRegistry) -> tuple[SecurityFoundation, str]:
    security = SecurityFoundation.initialize(identities.owner.id)
    return security, security.register_device("test-device").id


def test_core_builds_constitution_aligned_runtime_and_capabilities() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))

        runtime = core.start(_engine_runtime(platform))

        assert core.state is CoreState.READY
        assert runtime.constitution.version == "1.0"
        assert runtime.capabilities.is_available("platform")
        assert runtime.capabilities.is_available("filesystem")
        assert runtime.capabilities.is_available("network")
        assert runtime.capabilities.is_available("ollama")
        assert runtime.capabilities.is_available("applications")
        assert runtime.capabilities.is_available("developer_tools")
        assert runtime.capabilities.is_available("speech_output")
        assert runtime.capabilities.is_available("speech_input") is False
        core.stop()


def test_core_accepts_replayed_session_boundary_during_startup() -> None:
    class ReplayingPlatform(FakePlatform):
        def subscribe_events(self, handler):
            unsubscribe = super().subscribe_events(handler)
            handler(
                PlatformEvent(
                    source="test.session",
                    category=EventCategory.SESSION,
                    type="session.unlocked",
                    metadata={"scope": "read_only"},
                )
            )
            return unsubscribe

    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))

        core.start(_engine_runtime(ReplayingPlatform()))

        assert core.session_safety.snapshot.state.value == "active"
        core.stop()


def test_core_owns_ephemeral_task_lifecycle_and_clears_it_on_stop() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        task = core.create_task("Helyi ellenőrzés", source="test")

        assert core.describe_tasks()[0]["status"] == "planned"
        core.transition_task(task.id, TaskStatus.ACTIVE)
        assert core.describe_tasks()[0]["status"] == "active"
        core.stop()

        core.start(_engine_runtime(FakePlatform()))
        assert core.describe_tasks() == ()
        core.stop()
        assert core.state is CoreState.STOPPED


def test_core_restores_tasks_only_from_its_configured_persistent_storage() -> None:
    class MemoryStorageBackend:
        def __init__(self) -> None:
            self.payload: bytes | None = None
            self._info = None

        @property
        def info(self):
            return self._info

        def open(self, *, create: bool):
            from Core.storage import StorageInfo

            if self.payload is None:
                if not create:
                    return StorageInfo(StorageStatus.UNINITIALIZED)
                self.payload = b'{"records":[]}'
                self._info = StorageInfo(StorageStatus.READY, "task-core-test", created=True)
                return self._info
            self._info = StorageInfo(StorageStatus.READY, "task-core-test")
            return self._info

        def load_payload(self) -> bytes:
            assert self.payload is not None
            return self.payload

        def save_payload(self, payload: bytes) -> None:
            self.payload = payload

        def close(self) -> None:
            from Core.storage import StorageInfo

            self._info = StorageInfo(StorageStatus.CLOSED, "task-core-test")

    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        backend = MemoryStorageBackend()
        first = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
            storage_service=StorageService(backend),
        )
        assert first.initialize_storage().status is StorageStatus.READY
        first.start(_engine_runtime(FakePlatform()))
        created = first.create_task("Tartós helyi feladat", source="test")
        active = first.transition_task(created.id, TaskStatus.ACTIVE)
        first.stop()

        restored = Core(
            constitution_path=_constitution(Path(directory) / "constitution-restored.md"),
            identity_registry=identities,
            storage_service=StorageService(backend),
        )
        restored.start(_engine_runtime(FakePlatform()))
        tasks = restored.describe_tasks()
        assert len(tasks) == 1
        assert tasks[0]["task_id"] == created.id
        assert tasks[0]["status"] == "active"
        assert tasks[0]["created_at"] == created.created_at.isoformat()
        assert tasks[0]["updated_at"] == active.updated_at.isoformat()
        restored.stop()


class FakeAIProvider:
    provider_id = "fake-ai"

    def availability(self) -> ProviderAvailability:
        return ProviderAvailability(self.provider_id, ProviderStatus.AVAILABLE)

    def list_models(self):
        return (AIModel(self.provider_id, "test-model"),)

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        return AIProviderResponse(
            request.id,
            self.provider_id,
            request.model,
            "provider output",
            datetime.now(timezone.utc),
        )


class FakeRemoteCredentialPresence:
    def has_credential(self, provider_id: str) -> bool:
        return provider_id == "openai"


class RecordingRemoteProvider:
    provider_id = "openai"

    def __init__(self) -> None:
        self.generate_calls = 0

    def availability(self) -> ProviderAvailability:
        return ProviderAvailability(self.provider_id, ProviderStatus.AVAILABLE)

    def list_models(self):
        return (AIModel(self.provider_id, "model-a"),)

    def generate(self, request: AIProviderRequest) -> AIProviderResponse:
        self.generate_calls += 1
        return AIProviderResponse(
            request.id,
            self.provider_id,
            request.model,
            "remote provider output",
            datetime.now(timezone.utc),
        )


def test_core_exposes_ai_output_as_ephemeral_data_without_decision_or_persistence() -> None:
    with TemporaryDirectory() as directory:
        providers = AIProviderService((FakeAIProvider(),))
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=providers,
        )
        runtime = core.start(_engine_runtime(FakePlatform()))

        response = core.generate_ai(AIProviderRequest("fake-ai", "test-model", "Hello"))

        assert runtime.ai_providers is providers
        assert response.content == "provider output"
        assert core.decision_log == ()
        assert core.records.query(requester_id="no-record-owner") == ()
        core.stop()


def test_core_interaction_returns_ephemeral_ai_content_without_a_decision_or_record() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=AIProviderService((FakeAIProvider(),)),
        )
        core.start(_engine_runtime(FakePlatform()))

        response = core.interact_ai(AIInteractionRequest("fake-ai", "test-model", "Hello"))

        assert response.status is InteractionStatus.SUCCESS
        assert response.content == "provider output"
        assert core.decision_log == ()
        assert core.records.query(requester_id="no-record-owner") == ()
        core.stop()


def test_core_does_not_send_ai_requests_while_its_local_session_is_restricted() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=AIProviderService((FakeAIProvider(),)),
        )
        core.start(_engine_runtime(FakePlatform()))
        core.restrict_local_session("test")

        response = core.interact_ai(AIInteractionRequest("fake-ai", "test-model", "Hello"))

        assert response.status is InteractionStatus.SESSION_RESTRICTED
        assert response.reason == "The ALL-is-One local session is restricted."
        core.stop()


def test_core_builds_minimal_verified_context_without_personal_or_workspace_data() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        context = core.build_verified_core_context("openai", "model-a")

        assert context.system_facts() == {
            "host_system": "ALL-is-One",
            "system_role": "Core-governed digital assistant system",
            "constitution_version": "1.0",
            "authority": "ALL-is-One Core governs identity, rules, approvals and canonical local state.",
            "system_value": "verified local state, policy-governed actions, skills and supervised AI collaboration in one user-controlled system",
            "verified_capabilities": "applications, developer_tools, filesystem, network, ollama, platform, speech_output",
            "verified_skills": "none_verified",
        }
        assert context.session_facts()["data_route"] == "local"
        assert context.session_facts()["memory"] == "not_shared"
        assert context.session_facts()["workspace"] == "not_shared"
        rendered = context.provider_text("Who is ALL-is-One?")
        assert "Verified System Facts" in rendered
        assert "User request:\nWho is ALL-is-One?" in rendered
        core.stop()


def test_core_reports_an_unconfigured_provider_as_an_interaction_status() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        response = core.interact_ai(AIInteractionRequest("missing", "test-model", "Hello"))

        assert response.status is InteractionStatus.PROVIDER_UNAVAILABLE
        assert core.decision_log == ()
        core.stop()


def test_core_evaluates_remote_provider_security_without_exposing_a_credential() -> None:
    with TemporaryDirectory() as directory:
        remote_security = RemoteProviderSecurityService(
            (RemoteProviderProfile("openai", "https://api.openai.com/v1", permitted_models=("model-a",)),),
            credential_presence=FakeRemoteCredentialPresence(),
        )
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            remote_provider_security_service=remote_security,
        )
        core.start(_engine_runtime(FakePlatform()))
        summary = RemoteRequestSummary(
            "openai",
            "model-a",
            "request-1",
            frozenset({RemoteDataClass.USER_MESSAGE}),
        )

        required = core.evaluate_remote_provider_request(summary, None)
        allowed = core.evaluate_remote_provider_request(
            summary,
            RemoteTransmissionApproval("openai", "request-1", summary.data_classes),
        )

        assert required.status is RemoteAuthorizationStatus.CONSENT_REQUIRED
        assert allowed.status is RemoteAuthorizationStatus.PERMITTED
        assert allowed.diagnostic()["route"] == "remote"
        assert core.decision_log == ()
        core.stop()


def test_core_blocks_remote_interaction_until_the_matching_transmission_is_approved() -> None:
    with TemporaryDirectory() as directory:
        provider = RecordingRemoteProvider()
        remote_security = RemoteProviderSecurityService(
            (RemoteProviderProfile("openai", "https://api.openai.com/v1", permitted_models=("model-a",)),),
            credential_presence=FakeRemoteCredentialPresence(),
        )
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=AIProviderService((provider,)),
            remote_provider_security_service=remote_security,
        )
        core.start(_engine_runtime(FakePlatform()))
        request = AIInteractionRequest("openai", "model-a", "Hello", id="request-remote")

        denied = core.interact_ai(request)
        assert denied.status is InteractionStatus.REMOTE_TRANSMISSION_DENIED
        assert denied.reason == RemoteAuthorizationStatus.CONSENT_REQUIRED.value
        assert provider.generate_calls == 0

        summary = RemoteRequestSummary(
            "openai", "model-a", request.id, frozenset({RemoteDataClass.USER_MESSAGE})
        )
        allowed = core.interact_ai(
            request,
            remote_summary=summary,
            remote_approval=RemoteTransmissionApproval("openai", request.id, summary.data_classes),
        )
        assert allowed.status is InteractionStatus.SUCCESS
        assert provider.generate_calls == 1
        core.stop()


def test_system_orientation_skill_reports_only_verified_runtime_state() -> None:
    with TemporaryDirectory() as directory:
        skill_runtime = SkillRuntime((SystemOrientationSkill(),))
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            skill_runtime=skill_runtime,
            integrity_service=_test_integrity(directory),
        )
        core.start(_engine_runtime(FakePlatform()))

        result = core.run_skill(SkillRequest("system.orientation"))

        assert result.status is SkillStatus.SUCCESS
        assert result.payload["platform"] == {"system": "Darwin"}
        assert result.payload["storage"] == "not_configured"
        assert result.payload["security"] == "not_configured"
        assert result.payload["integrity"]["technical_status"] == "baseline_match"
        assert result.payload["integrity"]["trust_status"] == "local"
        assert result.payload["skills"] == ("system.orientation",)
        assert result.payload["ai"] == {
            "installed": True,
            "provider_status": "not_configured",
            "models": (),
        }
        assert result.payload["self_model_created_at"].endswith("+00:00")
        assert core.decision_log == ()
        assert core.records.query(requester_id="no-record-owner") == ()
        core.stop()


def test_system_orientation_separates_discovered_capabilities_from_product_maturity() -> None:
    registry = CapabilityMaturityRegistry(
        (
            CapabilityMaturityEntry(
                "feature.operational", "Működő funkció", CapabilityReadiness.OPERATIONAL,
                CapabilityEvidenceStatus.PERSONALLY_EXPERIENCED,
                ("acceptance",), True, "Személyesen ellenőrzött.",
            ),
            CapabilityMaturityEntry(
                "feature.integrated", "Bekötött funkció", CapabilityReadiness.INTEGRATED,
                CapabilityEvidenceStatus.SELF_TESTED,
                ("contract test",), True, "Még Alpha-elfogadást igényel.",
            ),
        )
    )
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            skill_runtime=SkillRuntime((SystemOrientationSkill(registry),)),
        )
        core.start(_engine_runtime(FakePlatform()))

        result = core.run_skill(SkillRequest("system.orientation"))

        assert result.payload["readiness_summary"]["operational"] == ("feature.operational",)
        assert result.payload["readiness_summary"]["integrated"] == ("feature.integrated",)
        assert result.payload["evidence_summary"]["personally_experienced"] == ("feature.operational",)
        assert "Működőképes: Működő funkció" in result.payload["human_summary"]
        assert "A platformadottság felismerése önmagában nem jelenti" in result.payload["human_summary"]
        core.stop()


def test_platform_environment_orientation_reads_only_self_model_capabilities() -> None:
    with TemporaryDirectory() as directory:
        skill = PlatformEnvironmentOrientationSkill()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            skill_runtime=SkillRuntime((skill,)),
        )
        core.start(_engine_runtime(FakePlatform()))

        result = core.run_skill(SkillRequest(skill.descriptor.id))

        assert result.status is SkillStatus.SUCCESS
        assert result.payload["platform"] == {"system": "Darwin"}
        assert result.payload["installed_application_count"] == 1
        assert result.payload["applications"] == (
            {"name": "Finder", "bundle_id": "com.apple.finder", "version": None},
        )
        assert result.payload["available_tools"] == (
            {"id": "git", "command": "git", "role": "unknown"},
        )
        assert "nem indított" in result.payload["human_summary"]
        assert core.decision_log == ()
        core.stop()


def test_core_user_interaction_status_uses_self_model_without_a_decision_or_record() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            integrity_service=_test_integrity(directory),
        )
        core.start(_engine_runtime(FakePlatform()))

        response = core.handle_user_interaction(UserInteractionRequest(UserInteractionKind.STATUS))

        assert response.status is UserInteractionStatus.SUCCESS
        assert response.diagnostic["core_state"] == "ready"
        assert response.diagnostic["integrity"]["technical_status"] == "baseline_match"
        assert core.decision_log == ()
        assert core.records.query(requester_id="no-record-owner") == ()
        core.stop()


def test_core_self_model_labels_sources_and_does_not_claim_integrity() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            integrity_service=_test_integrity(directory),
        )
        core.start(_engine_runtime(FakePlatform()))

        snapshot = core.inspect_self()

        assert snapshot.created_at.tzinfo is not None
        assert snapshot.identity.status is SelfModelStatus.NOT_CONFIGURED
        assert snapshot.identity.source == "identity_registry"
        assert snapshot.configuration.status is SelfModelStatus.OBSERVED
        assert snapshot.configuration.details == {
            "log_level": "INFO",
            "log_file_configured": False,
            "filesystem_watch_enabled": False,
            "filesystem_watch_path_count": 0,
            "local_ollama_enabled": False,
            "local_ollama_loopback": False,
        }
        assert snapshot.capabilities.details["platform"]["available"] is True
        assert snapshot.runtime_state.details["core_state"] == "ready"
        assert snapshot.integrity.status is SelfModelStatus.OBSERVED
        assert snapshot.integrity.details["technical_status"] == "baseline_match"
        assert snapshot.integrity.details["trust_status"] == "local"
        assert {entry.name for entry in snapshot.components} >= {
            "engine",
            "core",
            "platform",
            "storage",
            "security",
            "ai_provider",
            "skill_runtime",
        }
        assert core.decision_log == ()
        assert core.records.query(requester_id="no-record-owner") == ()
        core.stop()


def test_self_model_reports_an_unavailable_configured_ai_provider() -> None:
    class UnavailableOllamaProvider:
        provider_id = "ollama"

        def availability(self) -> ProviderAvailability:
            return ProviderAvailability(self.provider_id, ProviderStatus.UNAVAILABLE, "not running")

        def list_models(self):
            raise AssertionError("Unavailable provider models must not be listed.")

        def generate(self, request: AIProviderRequest) -> AIProviderResponse:
            raise AssertionError(f"Unavailable provider must not generate: {request.id}")

    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=AIProviderService((UnavailableOllamaProvider(),)),
        )
        core.start(_engine_runtime(FakePlatform()))

        snapshot = core.inspect_self()

        assert snapshot.runtime_state.details["ai"] == {
            "provider_status": "unavailable",
            "models": (),
            "installed": True,
        }
        ai_component = next(entry for entry in snapshot.components if entry.name == "ai_provider")
        assert ai_component.status is SelfModelStatus.UNAVAILABLE
        core.stop()


class MissingCapabilitySkill:
    descriptor = SkillDescriptor(
        "test.unavailable",
        "Unavailable test Skill",
        "Requires a capability that this test platform does not have.",
        required_capabilities=("not_available",),
    )

    def execute(self, _runtime, request: SkillRequest) -> SkillResult:
        raise AssertionError(f"The unavailable Skill must not execute: {request.id}")


class FakeOllamaProvider(FakeAIProvider):
    provider_id = "ollama"

    def list_models(self):
        return (AIModel(self.provider_id, "local-test-model"),)


def test_skill_runtime_rejects_missing_skills_and_unavailable_capabilities() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            skill_runtime=SkillRuntime((MissingCapabilitySkill(),)),
        )
        core.start(_engine_runtime(FakePlatform()))

        assert core.run_skill(SkillRequest("missing")).status is SkillStatus.SKILL_NOT_FOUND
        unavailable = core.run_skill(SkillRequest("test.unavailable"))
        assert unavailable.status is SkillStatus.CAPABILITY_UNAVAILABLE
        assert unavailable.payload == {"unavailable_capabilities": ("not_available",)}
        core.stop()


def test_system_orientation_reads_configured_provider_inventory_through_core_boundary() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            ai_provider_service=AIProviderService((FakeOllamaProvider(),)),
            skill_runtime=SkillRuntime((SystemOrientationSkill(),)),
        )
        core.start(_engine_runtime(FakePlatform()))

        result = core.run_skill(SkillRequest("system.orientation"))

        assert result.status is SkillStatus.SUCCESS
        assert result.payload["ai"] == {
            "installed": True,
            "provider_status": "available",
            "models": ("local-test-model",),
        }
        core.stop()


def test_core_receives_events_without_interpreting_or_persisting_them() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(platform))
        event = PlatformEvent(
            source="test.platform",
            category=EventCategory.CUSTOM,
            type="test.event",
        )

        platform.events.publish(event)

        assert core.telemetry.received_event_count == 1
        assert core.telemetry.last_event == event
        core.stop()
        platform.events.publish(event)
        assert core.telemetry.received_event_count == 1


def test_core_fails_cleanly_when_constitution_is_unavailable() -> None:
    core = Core(constitution_path="/not/a/real/constitution.md")

    try:
        core.start(_engine_runtime(FakePlatform()))
    except RuntimeError:
        pass
    else:
        raise AssertionError("Core startup should fail without a Constitution.")

    assert core.state is CoreState.FAILED


def test_platform_event_requires_explicit_evaluation_before_any_decision() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(platform))
        event = PlatformEvent(
            source="test.platform",
            category=EventCategory.CUSTOM,
            type="test.observation",
        )

        platform.events.publish(event)

        assert core.telemetry.decision_count == 0
        decision = core.evaluate(EvaluationRequest.from_platform_event(event))
        assert decision.status is DecisionStatus.NO_ACTION
        assert decision.action_proposal is None
        assert core.telemetry.decision_count == 1
        core.stop()


def test_significant_request_requires_approval_and_never_becomes_a_command() -> None:
    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        security, device_id = _configured_security(identities)
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
            security_foundation=security,
        )
        core.start(_engine_runtime(FakePlatform()))
        request = EvaluationRequest.from_user_request(
            source="test.user",
            requested_action="send_data",
            capability="network",
            impact=ActionImpact.EXTERNAL_SYSTEM,
            authentication=AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, device_id),
        )

        decision = core.evaluate(request)

        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.approval_status is ApprovalStatus.REQUIRED
        assert decision.action_proposal is not None
        assert decision.action_proposal.approval_status is ApprovalStatus.REQUIRED
        assert decision.security is not None
        assert decision.security.status is SecurityStatus.PERMITTED
        assert "ALL_IS_ONE_ALKOTMANY.md#19" in decision.constitutional_references
        core.stop()


def test_missing_capability_returns_explainable_unsupported_decision() -> None:
    with TemporaryDirectory() as directory:
        identities, authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="use_unknown_capability",
                capability="unknown",
                authentication=authentication,
            )
        )

        assert decision.status is DecisionStatus.UNSUPPORTED
        assert decision.action_proposal is None
        core.stop()


class RejectingPolicyEvaluator:
    def evaluate(self, _request: EvaluationRequest) -> PolicyResult:
        return PolicyResult(
            allowed=False,
            reason="The request conflicts with the adopted policy.",
            constitutional_references=("ALL_IS_ONE_ALKOTMANY.md#4",),
            constitutional_conflict=True,
        )


def test_policy_conflict_is_explainable_and_has_no_action_proposal() -> None:
    with TemporaryDirectory() as directory:
        identities, authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            policy_evaluator=RejectingPolicyEvaluator(),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="blocked_action",
                capability="network",
                authentication=authentication,
            )
        )

        assert decision.status is DecisionStatus.CONSTITUTIONAL_CONFLICT
        assert decision.action_proposal is None
        assert decision.constitutional_references == ("ALL_IS_ONE_ALKOTMANY.md#4",)
        core.stop()


class RejectingNonConstitutionalPolicyEvaluator:
    def evaluate(self, _request: EvaluationRequest) -> PolicyResult:
        return PolicyResult(False, "The request is rejected by the active policy.")


def test_policy_rejection_is_distinct_from_a_constitutional_conflict() -> None:
    with TemporaryDirectory() as directory:
        identities, authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            policy_evaluator=RejectingNonConstitutionalPolicyEvaluator(),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="disallowed_action",
                capability="network",
                authentication=authentication,
            )
        )

        assert decision.status is DecisionStatus.REJECTED
        assert decision.action_proposal is None
        core.stop()


def test_unconfigured_identity_blocks_user_action_before_policy_evaluation() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="local_action",
                capability="network",
            )
        )

        assert decision.status is DecisionStatus.IDENTITY_SETUP_REQUIRED
        assert decision.authorization is not None
        assert decision.authorization.status is AuthorizationStatus.IDENTITY_SETUP_REQUIRED
        core.stop()


def test_significant_action_requires_high_authentication_assurance() -> None:
    with TemporaryDirectory() as directory:
        identities, _owner_authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.owner",
                requested_action="send_data",
                capability="network",
                impact=ActionImpact.EXTERNAL_SYSTEM,
                authentication=AuthenticationContext(identities.owner.id, AssuranceLevel.LOW),
            )
        )

        assert decision.status is DecisionStatus.AUTHENTICATION_REQUIRED
        assert decision.action_proposal is None
        core.stop()


def test_significant_action_requires_security_setup_and_a_trusted_device() -> None:
    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))
        request = EvaluationRequest.from_user_request(
            source="test.owner",
            requested_action="send_data",
            capability="network",
            impact=ActionImpact.EXTERNAL_SYSTEM,
            authentication=AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH),
        )

        decision = core.evaluate(request)
        assert decision.status is DecisionStatus.SECURITY_SETUP_REQUIRED
        assert decision.action_proposal is None
        assert decision.security is not None
        assert decision.security.status is SecurityStatus.SECURITY_SETUP_REQUIRED
        core.stop()

    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        security, device_id = _configured_security(identities)
        security.protect_device(device_id, "Test trust review.")
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
            security_foundation=security,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.owner",
                requested_action="send_data",
                capability="network",
                impact=ActionImpact.EXTERNAL_SYSTEM,
                authentication=AuthenticationContext(
                    identities.owner.id, AssuranceLevel.HIGH, device_id
                ),
            )
        )
        assert decision.status is DecisionStatus.DEVICE_NOT_TRUSTED
        assert decision.action_proposal is None
        assert decision.security is not None
        assert decision.security.status is SecurityStatus.DEVICE_NOT_TRUSTED
        core.stop()


def test_minor_significant_request_requires_an_authorised_adult() -> None:
    with TemporaryDirectory() as directory:
        identities, _owner_authentication = _configured_identity()
        minor = identities.register_user("Test minor", UserRole.MINOR)
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.minor",
                requested_action="purchase",
                capability="network",
                impact=ActionImpact.FINANCIAL,
                authentication=AuthenticationContext(minor.id, AssuranceLevel.HIGH),
            )
        )

        assert decision.status is DecisionStatus.ADULT_APPROVAL_REQUIRED
        assert decision.action_proposal is None
        core.stop()


def test_owner_only_requirement_rejects_an_authorised_adult() -> None:
    with TemporaryDirectory() as directory:
        identities, _owner_authentication = _configured_identity()
        adult = identities.register_user("Test adult", UserRole.AUTHORIZED_ADULT)
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.adult",
                requested_action="change_constitution",
                capability="network",
                authentication=AuthenticationContext(adult.id, AssuranceLevel.HIGH),
                authorization_requirement=AuthorizationRequirement(owner_only=True),
            )
        )

        assert decision.status is DecisionStatus.NOT_AUTHORIZED
        assert decision.action_proposal is None
        core.stop()


def test_recovery_plan_state_is_visible_without_implementing_recovery() -> None:
    identities, _authentication = _configured_identity()

    assert identities.recovery_plan_state is RecoveryPlanState.NOT_CONFIGURED
    identities.set_recovery_plan_configured()
    assert identities.recovery_plan_state is RecoveryPlanState.CONFIGURED


def test_user_registration_requires_an_initial_owner() -> None:
    identities = IdentityRegistry.unconfigured()

    try:
        identities.register_user("No owner yet", UserRole.AUTHORIZED_ADULT)
    except RuntimeError:
        pass
    else:
        raise AssertionError("Users must not be registered before owner initialisation.")


def test_core_runtime_exposes_records_and_clears_session_records_on_shutdown() -> None:
    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
        )
        runtime = core.start(_engine_runtime(FakePlatform()))
        record = StateRecord(
            RecordMetadata(
                record_type=RecordType.STATE,
                owner_id=identities.owner.id,
                source="test.platform",
                sensitivity=Sensitivity.NORMAL,
                retention=Retention.SESSION,
                provenance=Provenance("test.platform"),
            ),
            {"state": "temporary"},
            observed_at=datetime.now(timezone.utc),
        )
        core.records.add(record)

        assert runtime.records.get(record.metadata.id, identities.owner.id) == record
        core.stop()
        assert core.records.get(record.metadata.id, identities.owner.id) is None


@unittest.skipUnless(platform.system() == "Darwin", "MacOS encrypted storage requires macOS.")
def test_core_restores_persistent_records_only_through_the_storage_service() -> None:
    from Platform.macOS.storage import MacOSEncryptedStoreBackend

    class InMemoryKeyStore:
        def __init__(self) -> None:
            self.keys: dict[str, bytes] = {}

        def get(self, store_id: str) -> bytes | None:
            return self.keys.get(store_id)

        def set(self, store_id: str, key: bytes) -> None:
            self.keys[store_id] = key

        def delete(self, store_id: str) -> None:
            self.keys.pop(store_id, None)

    with TemporaryDirectory() as directory:
        identities, _authentication = _configured_identity()
        storage = StorageService(
            MacOSEncryptedStoreBackend(Path(directory) / "store.allis", InMemoryKeyStore())
        )
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
            storage_service=storage,
        )
        assert core.initialize_storage().status is StorageStatus.READY
        record = StateRecord(
            RecordMetadata(
                record_type=RecordType.STATE,
                owner_id=identities.owner.id,
                source="test.platform",
                sensitivity=Sensitivity.NORMAL,
                retention=Retention.PERSISTENT,
                provenance=Provenance("test.platform"),
            ),
            {"state": "persistent"},
            observed_at=datetime.now(timezone.utc),
        )
        core.persist_record(record)

        runtime = core.start(_engine_runtime(FakePlatform()))
        assert runtime.storage is storage
        assert core.records.get(record.metadata.id, identities.owner.id) == record
        core.stop()
