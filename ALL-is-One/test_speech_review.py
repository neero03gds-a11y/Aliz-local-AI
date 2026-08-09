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
from Integrations.macOS.speech_integration import MacOSSpeechPreviewIntegration
from Interaction.action_review import ActionReviewStatus
from Interaction.speech_review import MacOSSpeechReviewService
from Platform.event_bus import EventBus
from test_core import _constitution


class _FakePlatform:
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self): return {}
    def start_monitor(self) -> None: pass
    def stop_monitor(self) -> None: pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self) -> bool: return True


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


def _ready_core(directory: str) -> Core:
    identities = IdentityRegistry.initialize_owner("Test owner")
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.LOW, "macos:test")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
        local_platform_authentication_service=_AuthenticationService(authentication),
    )
    core.start(EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None), platform=_FakePlatform(),
        discovery_snapshot={
            "platform": {"system": "Darwin"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}}, "ai": {"ollama": {}},
            "software": {"application_catalog": (), "tool_catalog": {}},
            "voice": {"speech_output": {"available": True, "voices": (
                {"name": "Tünde (Premium)", "locale": "hu_HU", "sample": "Üdvözlöm! A nevem Tünde."},
            ), "default_voice": {"name": "Tünde (Premium)"}}},
        },
    ))
    return core


def test_speech_review_uses_discovered_voice_and_separate_approval() -> None:
    with TemporaryDirectory() as directory:
        core = _ready_core(directory)
        commands: list[tuple[str, ...]] = []
        review = MacOSSpeechReviewService(
            integration=MacOSSpeechPreviewIntegration(
                runner=commands.append,
                catalog_provider=lambda: ({"name": "Tünde (Premium)", "sample": "Üdvözlöm! A nevem Tünde."},),
                platform_name="Darwin",
            )
        )
        catalog = review.catalog(core)
        assert catalog["default_voice"] == {"name": "Tünde (Premium)"}
        assert catalog["voices"] == ({
            "name": "Tünde (Premium)", "locale": "hu_HU", "engine_id": "macos_say",
            "model_id": None, "data_route": "local", "supports_pitch": True,
        },)
        assert catalog["policy_level"] == "low"

        proposed = review.propose(core, voice_name="Tünde (Premium)")
        assert proposed.status is ActionReviewStatus.PROPOSED
        assert proposed.decision_id is not None
        assert commands == []

        executed = review.approve_and_execute(core, proposed.decision_id)
        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/say", "-v", "Tünde (Premium)", "--", "Üdvözlöm! A nevem Tünde.")]
        core.stop()


def test_speech_review_prepares_visible_text_before_it_can_be_read_back() -> None:
    with TemporaryDirectory() as directory:
        core = _ready_core(directory)
        commands: list[tuple[str, ...]] = []
        review = MacOSSpeechReviewService(
            integration=MacOSSpeechPreviewIntegration(
                runner=commands.append,
                catalog_provider=lambda: ({"name": "Tünde (Premium)", "sample": "minta"},),
                platform_name="Darwin",
            )
        )
        proposed = review.propose_readback(core, text="Látható helyi szöveg.")
        assert proposed.status is ActionReviewStatus.PROPOSED
        assert commands == []
        assert proposed.decision_id is not None
        executed = review.approve_and_execute(core, proposed.decision_id)
        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/say", "-v", "Tünde (Premium)", "-r", "175", "--", "[[pbas 50]][[volm 0.80]]Látható helyi szöveg.")]
        core.stop()


def test_persistent_local_readback_preference_still_creates_a_core_action_per_response() -> None:
    with TemporaryDirectory() as directory:
        core = _ready_core(directory)
        commands: list[tuple[str, ...]] = []
        review = MacOSSpeechReviewService(
            integration=MacOSSpeechPreviewIntegration(
                runner=commands.append,
                catalog_provider=lambda: ({"name": "Tünde (Premium)", "sample": "minta"},),
                platform_name="Darwin",
            )
        )
        result = review.readback_with_persistent_local_approval(core, text="Helyi válasz.")
        assert result.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/say", "-v", "Tünde (Premium)", "-r", "175", "--", "[[pbas 50]][[volm 0.80]]Helyi válasz.")]
        assert len(core.action_executions) == 1
        core.stop()
