from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.local_platform_authentication import (
    LocalPlatformAuthenticationSnapshot,
    LocalPlatformAuthenticationStatus,
)
from Core.Identity.security import SecurityFoundation
from Core.core import Core
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.speech_transcription_integration import (
    MacOSSpeechTranscriptionIntegration,
    SpeechTranscriptionResult,
)
from Interaction.action_review import ActionReviewStatus
from Interaction.dictation_review import MacOSDictationReviewService
from Platform.event_bus import EventBus
from test_core import _constitution


class _Platform:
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


class _AuthenticationService:
    def __init__(self, authentication: AuthenticationContext) -> None:
        self._authentication = authentication

    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        return LocalPlatformAuthenticationSnapshot(
            LocalPlatformAuthenticationStatus.ACTIVE,
            "Test owner context is active.",
            datetime.now(timezone.utc),
            self._authentication,
        )


def _core(directory: str) -> Core:
    identities = IdentityRegistry.initialize_owner("Test owner")
    authentication = AuthenticationContext(
        identities.owner.id, AssuranceLevel.LOW, "macos:test"
    )
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
        local_platform_authentication_service=_AuthenticationService(authentication),
    )
    core.start(
        EngineRuntime(
            config=EngineConfig(log_level="INFO", log_file=None),
            platform=_Platform(),
            discovery_snapshot={
                "platform": {"system": "Darwin"},
                "filesystem": {"home_exists": True},
                "network": {"interfaces": {"en0": {}}},
                "ai": {"ollama": {}},
                "software": {"application_catalog": (), "tool_catalog": {}},
                "voice": {
                    "speech_input": {
                        "available": True,
                        "status": "ready_for_explicit_integration",
                        "preferred_locale": "hu_HU",
                        "supported_locales": ("hu_HU",),
                    }
                },
            },
        )
    )
    core.resume_local_session("test")
    return core


def test_approved_dictation_returns_one_unsent_editable_draft() -> None:
    with TemporaryDirectory() as directory:
        core = _core(directory)
        review = MacOSDictationReviewService(
            integration=MacOSSpeechTranscriptionIntegration(
                platform_name="Darwin",
                attempt=lambda locale: SpeechTranscriptionResult(
                    transcript="Ez egy szerkeszthető diktálási piszkozat."
                ),
            )
        )

        catalog = review.catalog(core)
        assert catalog["automatic_send"] is False
        assert catalog["persistent_transcript"] is False

        proposal = review.propose(core, locale="hu_HU")
        assert proposal.status is ActionReviewStatus.PROPOSED
        assert proposal.decision_id is not None

        result = review.approve_and_transcribe(core, proposal.decision_id)
        assert result.status is ActionReviewStatus.EXECUTED
        assert result.draft is not None
        assert result.draft["schema"] == "dictation_draft.v1"
        assert result.draft["text"] == "Ez egy szerkeszthető diktálási piszkozat."
        assert result.draft["sent"] is False
        assert "szerkeszthető diktálási piszkozat" not in repr(core.action_executions)

        replay = review.approve_and_transcribe(core, proposal.decision_id)
        assert replay.status is ActionReviewStatus.FAILED
        core.stop()


def test_dictation_failure_never_creates_or_sends_a_draft() -> None:
    with TemporaryDirectory() as directory:
        core = _core(directory)
        review = MacOSDictationReviewService(
            integration=MacOSSpeechTranscriptionIntegration(
                platform_name="Darwin",
                attempt=lambda locale: SpeechTranscriptionResult(reason="no_speech"),
            )
        )
        proposal = review.propose(core, locale="hu_HU")
        assert proposal.decision_id is not None
        result = review.approve_and_transcribe(core, proposal.decision_id)
        assert result.status is ActionReviewStatus.FAILED
        assert result.draft is None
        assert result.human_message.endswith("üzenet nem lett elküldve.")
        core.stop()
