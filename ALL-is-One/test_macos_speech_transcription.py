from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.speech_transcription_integration import (
    MacOSSpeechTranscriptionIntegration,
    SpeechTranscriptionResult,
)
from Platform.event_bus import EventBus
from Skills.macos_speech_transcription import (
    MacOSSpeechTranscriptionRequest,
    MacOSSpeechTranscriptionSkill,
)
from test_core import _constitution


class _Platform:
    def __init__(self) -> None: self.events = EventBus()
    def discover(self): return {}
    def start_monitor(self) -> None: pass
    def stop_monitor(self) -> None: pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self) -> bool: return True


def _core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    context = AuthenticationContext(identities.owner.id, AssuranceLevel.LOW)
    core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"), identity_registry=identities)
    core.start(EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(),
        discovery_snapshot={
            "platform": {"system": "Darwin"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}}, "ai": {"ollama": {}},
            "software": {"application_catalog": (), "tool_catalog": {}},
            "voice": {"speech_input": {"available": True, "status": "ready_for_explicit_integration", "supported_locales": ("hu_HU",)}},
        },
    ))
    core.resume_local_session("test")
    return core, context


def test_transcription_is_medium_policy_and_transcript_is_excluded_from_execution_audit() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        decision = MacOSSpeechTranscriptionSkill().propose(core, MacOSSpeechTranscriptionRequest(authentication=context))
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None and decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.approve_action(decision.id, ExplicitActionApproval(decision.id, context.identity_id, "test"))
        assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action is not None
        consumed, execution, transcript = MacOSSpeechTranscriptionSkill.execute(
            core,
            issued.approved_action.id,
            MacOSSpeechTranscriptionIntegration(
                platform_name="Darwin", attempt=lambda locale: SpeechTranscriptionResult(transcript="Szia, ez csak átmeneti átirat."),
            ),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert transcript is not None and transcript.transcript == "Szia, ez csak átmeneti átirat."
        audit = core.action_executions
        assert len(audit) == 1
        assert "átmeneti átirat" not in repr(audit[0])
        core.stop()


def test_transcription_refuses_an_unavailable_locale_before_execution() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        try:
            MacOSSpeechTranscriptionSkill().propose(
                core, MacOSSpeechTranscriptionRequest(locale="en_US", authentication=context)
            )
        except ValueError as error:
            assert "not supported" in str(error)
        else:
            raise AssertionError("Unsupported speech locale must not reach an Integration.")
        core.stop()
