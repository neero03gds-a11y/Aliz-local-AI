from pathlib import Path
from dataclasses import replace
from datetime import datetime, timezone

import pytest

from Capabilities.ExternalRuntime import DisabledExternalRuntime, ExternalRuntimeDisabledError
from Core.core import Core
from Core.ai_provider import AIProviderService
from Core.remote_provider_security import RemoteProviderProfile, RemoteProviderSecurityService
from Core.user_interaction import UserCommunicationMode, UserInteractionKind, UserInteractionRequest
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Language import InputModality, ResponsePlan, StructuredLanguageInput
from Neural import NeuralRuntime, NeuralRuntimeDisabledError
from Platform.adapter import PlatformAdapter
from Platform.event_bus import EventBus
from test_core import FakeRemoteCredentialPresence, RecordingRemoteProvider
from test_cognition_core_integration import statement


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


def runtime() -> EngineRuntime:
    return EngineRuntime(
        EngineConfig("INFO", None),
        FakePlatform(),
        {"platform": {"system": "Darwin"}},
    )


def constitution(tmp_path: Path) -> Path:
    path = tmp_path / "Constitution.md"
    path.write_text("# Test Constitution\n\n**Verzió:** 1.0\n", encoding="utf-8")
    return path


def test_language_contracts_preserve_original_text_and_reject_unknown_mode() -> None:
    text = "  Eredeti bemenet.  "
    item = StructuredLanguageInput("request", "test", InputModality.TEXT, text)
    plan = ResponsePlan("request", text, "test")
    assert item.text == text
    assert plan.text == text
    with pytest.raises(ValueError, match="Unsupported communication mode"):
        InputModality.from_communication_mode("unknown")


def test_core_owns_passive_aliz_lifecycle_and_wraps_local_messages(tmp_path: Path) -> None:
    core = Core(constitution(tmp_path))
    assert core.aliz_domain_snapshot.state.value == "created"
    with pytest.raises(RuntimeError, match="READY Core"):
        core.prepare_language_input(
            request_id="before", source="test", communication_mode="write", text="x"
        )

    core.start(runtime())
    response = core.handle_user_interaction(
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Milyen provider modellek vannak az ALL-is-One rendszerben?",
            source="test",
            conversation_id="conversation_123",
        )
    )

    snapshot = core.aliz_domain_snapshot
    assert snapshot.state.value == "ready"
    assert snapshot.language["prepared_input_count"] == 1
    assert snapshot.language["prepared_response_count"] == 1
    assert snapshot.cognition["provider_access_exposed"] is False
    assert snapshot.neural["status"] == "disabled"
    assert snapshot.external_runtime["execution_enabled"] is False
    assert response.diagnostic["aliz_language"]["input"]["meaning"]["status"] == "not_interpreted"
    assert core.telemetry.decision_count == 0
    assert core.records.query(None) == ()

    core.stop()
    assert core.aliz_domain_snapshot.state.value == "stopped"


def test_disabled_future_runtimes_fail_closed() -> None:
    neural = NeuralRuntime()
    assert neural.snapshot.inference_enabled is False
    with pytest.raises(NeuralRuntimeDisabledError):
        neural.infer("text")

    runtime_boundary = DisabledExternalRuntime()
    assert runtime_boundary.discover() == ()
    with pytest.raises(ExternalRuntimeDisabledError):
        runtime_boundary.submit("task")


@pytest.mark.parametrize("mode", tuple(UserCommunicationMode))
def test_language_preserves_turn_provenance_without_claiming_understanding_or_delivery(
    tmp_path: Path, mode: UserCommunicationMode
) -> None:
    core = Core(constitution(tmp_path))
    core.start(runtime())
    original = "  Árvíztűrő: ne töröld az Alíz_01 mappát!\n"
    requested_at = datetime(2026, 9, 18, tzinfo=timezone.utc)
    prepared = core.prepare_language_input(
        request_id="turn-1", source="test", communication_mode=mode.value,
        text=original, conversation_id="conversation_123", requested_at=requested_at,
    )
    assert prepared.input.text == original
    assert prepared.input.requested_at == requested_at
    assert prepared.input.request_id == "turn-1"
    assert prepared.input.conversation_id == "conversation_123"
    assert prepared.meaning.input_id == prepared.input.input_id
    diagnostic = prepared.diagnostic()
    assert original not in repr(diagnostic)
    assert diagnostic["input"]["asr_verified"] is False
    assert diagnostic["input"]["transcript_finality"] == (
        "not_applicable" if mode is UserCommunicationMode.WRITE else "unknown"
    )
    assert diagnostic["meaning"]["actionable"] is False
    plan, diff = core.prepare_language_response(
        request_id="turn-1", text="  Nem hajtottam végre műveletet.  ", origin="test"
    )
    assert plan.text == "  Nem hajtottam végre műveletet.  "
    assert plan.diagnostic()["delivery_status"] == "not_tracked"
    assert diff.diagnostic()["verified"] is False
    assert core.records.query(None) == ()
    assert core.decision_log == ()
    core.stop()


def test_new_ingress_preserves_remote_consent_and_calls_provider_once(tmp_path: Path) -> None:
    provider = RecordingRemoteProvider()
    security = RemoteProviderSecurityService(
        (RemoteProviderProfile("openai", "https://api.openai.com/v1", permitted_models=("model-a",)),),
        credential_presence=FakeRemoteCredentialPresence(),
    )
    core = Core(
        constitution(tmp_path), ai_provider_service=AIProviderService((provider,)),
        remote_provider_security_service=security,
    )
    core.start(runtime())
    request = UserInteractionRequest(
        UserInteractionKind.AI, provider_id="openai", model="model-a",
        user_text="Mesélj egy rövid történetet.", source="test",
    )
    denied = core.handle_user_interaction(request)
    assert denied.status.value == "failed"
    assert provider.generate_calls == 0
    allowed = core.handle_user_interaction(replace(request, id="approved-turn", approve_remote_transmission=True))
    assert allowed.status.value == "success"
    assert allowed.human_message == "remote provider output"
    assert provider.generate_calls == 1
    assert allowed.diagnostic["aliz_language"]["input"]["input"]["requested_at"] == request.requested_at.isoformat()
    assert core.aliz_domain_snapshot.language["prepared_input_count"] == 2
    assert core.aliz_domain_snapshot.language["prepared_response_count"] == 2
    assert core.records.query(None) == ()
    assert core.decision_log == ()
    core.stop()


def test_local_cognition_does_not_escalate_even_when_provider_is_registered(tmp_path: Path) -> None:
    provider = RecordingRemoteProvider()
    core = Core(constitution(tmp_path), ai_provider_service=AIProviderService((provider,)))
    core.start(runtime())
    result = core.respond_with_local_cognition((statement(),))
    assert result.status.value == "local_response"
    assert result.provider_was_called is False
    core.respond_with_local_cognition(())
    assert provider.generate_calls == 0
    assert core.records.query(None) == ()
    with pytest.raises(TypeError):
        core.respond_with_local_cognition((), ai_request=object())
    core.stop()
    with pytest.raises(RuntimeError, match="READY Core"):
        core.respond_with_local_cognition(())


def test_provider_completion_after_shutdown_preserves_response_without_reopening_domains(tmp_path: Path) -> None:
    from Core.user_interaction import UserInteractionService
    from test_core import FakeAIProvider

    class StoppingProvider(FakeAIProvider):
        def generate(self, request):
            core.stop()
            return super().generate(request)

    interactions = UserInteractionService()
    core = Core(
        constitution(tmp_path), ai_provider_service=AIProviderService((StoppingProvider(),)),
        user_interaction_service=interactions,
    )
    core.start(runtime())
    response = core.handle_user_interaction(UserInteractionRequest(
        UserInteractionKind.AI, provider_id="fake-ai", model="test-model",
        user_text="Mesélj egy történetet.", conversation_id="conversation_123",
    ))
    assert response.human_message == "provider output"
    assert response.diagnostic["aliz_language"]["response"]["reason"] == "core_not_ready"
    assert core.aliz_domain_snapshot.state.value == "stopped"
    assert core.aliz_domain_snapshot.language["prepared_response_count"] == 0
    assert interactions._temporary_conversations == {}


def test_restart_resets_envelope_counts_and_failure_stops_domains(tmp_path: Path, monkeypatch) -> None:
    from Core.cognition_service import CognitionServiceBoundary

    cognition = CognitionServiceBoundary(None)
    core = Core(constitution(tmp_path), cognition_service=cognition)
    core.start(runtime())
    core.prepare_language_input(request_id="one", source="test", communication_mode="write", text="hello")
    core.stop()
    core.start(runtime())
    assert core.aliz_domain_snapshot.language["prepared_input_count"] == 0
    assert core.aliz_domain_snapshot.neural["status"] == "disabled"
    core.stop()

    def fail_start():
        raise RuntimeError("test startup failure")

    monkeypatch.setattr(cognition, "start", fail_start)
    with pytest.raises(RuntimeError, match="test startup failure"):
        core.start(runtime())
    snapshot = core.aliz_domain_snapshot
    assert snapshot.state.value == "stopped"
    assert snapshot.language["state"] == "stopped"
    assert snapshot.memory["state"] == "stopped"
    assert snapshot.neural["status"] == "disabled"


def test_contracts_cannot_promote_candidates_or_mutate_empty_semantics() -> None:
    from Language.contracts import StructuredMeaning, MeaningDiff
    from Memory import MemoryDomain, MemoryKind
    from Learning import LearningCandidateEnvelope

    mutable_claims = []
    meaning = StructuredMeaning("input", claims=mutable_claims)
    mutable_claims.append("execute")
    assert meaning.claims == ()
    with pytest.raises(ValueError):
        replace(meaning, actionable=True)
    with pytest.raises(ValueError):
        MeaningDiff("plan", status="verified")
    memory = MemoryDomain()
    memory.start(persistence_available=True)
    with pytest.raises(ValueError):
        memory.propose_candidate(kind=MemoryKind.PERSONAL, owner_id="", source_reference="input", summary="hello")
    assert memory.snapshot.proposed_candidate_count == 0
    candidate = memory.propose_candidate(
        kind=MemoryKind.PERSONAL, owner_id="owner", source_reference="input", summary="hello"
    )
    with pytest.raises(ValueError):
        replace(candidate, persistent=True)
    with pytest.raises(ValueError):
        LearningCandidateEnvelope("owner", "language", "hu", "input", "user", review_required=False)
