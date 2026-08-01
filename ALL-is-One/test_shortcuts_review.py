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
from Integrations.macOS.shortcuts_integration import MacOSShortcutsIntegration
from Interaction.action_review import ActionReviewStatus
from Interaction.shortcuts_review import MacOSShortcutsReviewService
from Platform.event_bus import EventBus
from test_core import _constitution


class _FakePlatform:
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self):
        return {}

    def list_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        return ("Safe Test",)[:maximum_results]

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


def _ready_core(directory: str) -> Core:
    identities = IdentityRegistry.initialize_owner("Test owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    device = security.register_device("test-device")
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, device.id)
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        local_platform_authentication_service=_AuthenticationService(authentication),
    )
    core.start(
        EngineRuntime(
            config=EngineConfig(log_level="INFO", log_file=None),
            platform=_FakePlatform(),
            discovery_snapshot={
                "platform": {"system": "Darwin"},
                "filesystem": {"home_exists": True},
                "network": {"interfaces": {"en0": {}}},
                "ai": {"ollama": {}},
                "software": {"application_catalog": (), "tool_catalog": {"shortcuts": {"available": True}}},
            },
        )
    )
    core.resume_local_session("test")
    return core


def test_shortcuts_review_requires_a_separate_high_policy_proposal_then_approval() -> None:
    with TemporaryDirectory() as directory:
        core = _ready_core(directory)
        commands: list[tuple[str, ...]] = []
        review = MacOSShortcutsReviewService(
            integration=MacOSShortcutsIntegration(
                runner=commands.append,
                catalog_provider=lambda: ("Safe Test",),
                platform_name="Darwin",
            )
        )
        catalog = review.catalog(core)
        assert catalog["shortcuts"] == ("Safe Test",)
        assert catalog["policy_level"] == "high"

        proposed = review.propose(core, shortcut_name="Safe Test")
        assert proposed.status is ActionReviewStatus.PROPOSED
        assert proposed.decision_id is not None
        assert commands == []

        blocked = review.approve_and_execute(core, proposed.decision_id)
        assert blocked.status is ActionReviewStatus.FAILED
        assert blocked.reason is not None
        assert "short-lived explicit confirmation" in blocked.reason
        assert "fresh platform authentication" in blocked.reason
        assert commands == []
        core.stop()
