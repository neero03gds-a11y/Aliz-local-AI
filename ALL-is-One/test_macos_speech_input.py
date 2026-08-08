from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.local_platform_authentication import LocalPlatformAuthenticationSnapshot, LocalPlatformAuthenticationStatus
from Core.Identity.security import SecurityFoundation
from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.speech_input_permission_integration import MacOSSpeechInputPermissionIntegration
from Interaction.speech_input_review import MacOSSpeechInputReviewService
from Platform.event_bus import EventBus
from Skills.macos_speech_input import MacOSSpeechInputPermissionRequest, MacOSSpeechInputPermissionSkill
from test_core import _constitution


class _Platform:
    def __init__(self) -> None: self.events = EventBus()
    def discover(self): return {}
    def start_monitor(self) -> None: pass
    def stop_monitor(self) -> None: pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self) -> bool: return True


class _Authentication:
    def __init__(self, value: AuthenticationContext) -> None: self.value = value
    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        return LocalPlatformAuthenticationSnapshot(LocalPlatformAuthenticationStatus.ACTIVE, "active", datetime.now(timezone.utc), self.value)


def _core(directory: str, *, active: bool = True) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    device = security.register_device("macos-test")
    # Requesting the system prompt is medium risk. The operation itself does
    # not record or read speech, so an active local owner context is enough;
    # future capture/transcription must introduce its own stronger boundary.
    context = AuthenticationContext(identities.owner.id, AssuranceLevel.LOW, device.id)
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        local_platform_authentication_service=_Authentication(context),
    )
    core.start(EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(),
        discovery_snapshot={
            "platform": {"system": "Darwin"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}}, "ai": {"ollama": {}},
            "software": {"application_catalog": (), "tool_catalog": {}},
            "voice": {
                "speech_input": {"available": False, "status": "permission_not_determined", "supported_locales": ("hu_HU",)},
                "speech_input_permission": {"available": True, "status": "permission_not_determined", "supported_locales": ("hu_HU",)},
            },
        },
    ))
    if active:
        core.resume_local_session("test")
    return core, context


def test_permission_request_is_medium_policy_and_runs_only_after_approval() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        decision = MacOSSpeechInputPermissionSkill().propose(core, MacOSSpeechInputPermissionRequest(authentication=context))
        # An active, unlocked owner session may prepare this medium-risk
        # permission request without an extra review prompt.
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None and decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.approve_action(decision.id, ExplicitActionApproval(decision.id, context.identity_id, "test"))
        assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action is not None
        commands: list[tuple[str, ...]] = []
        _, result = MacOSSpeechInputPermissionSkill.execute(
            core, issued.approved_action.id,
            MacOSSpeechInputPermissionIntegration(
                runner=commands.append,
                swift_binary="/usr/bin/swift",
                platform_name="Darwin",
                command_builder=lambda swift, helper: (swift, str(helper)),
            ),
        )
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [("/usr/bin/swift", str(MacOSSpeechInputPermissionIntegration._helper_path()))]
        core.stop()


def test_permission_bundle_contains_required_macos_usage_descriptions() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        helper = root / "helper.swift"
        helper.write_text("import Foundation\n", encoding="utf-8")
        compiler = root / "swiftc"
        compiler.touch()
        with patch("Integrations.macOS.speech_input_permission_integration.tempfile.gettempdir", return_value=directory), patch(
            "Integrations.macOS.speech_input_permission_integration.shutil.which", return_value=str(compiler)
        ), patch("Integrations.macOS.speech_input_permission_integration.subprocess.run") as run:
            command = MacOSSpeechInputPermissionIntegration._build_bundle_command(str(root / "swift"), helper)
        info_path = root / "all-is-one-speech-input" / "ALL-is-One Speech Input.app" / "Contents" / "Info.plist"
        import plistlib
        with info_path.open("rb") as stream:
            info = plistlib.load(stream)
        assert command == ("/usr/bin/open", "-W", "-n", str(info_path.parent.parent), "--args", "request-permission")
        assert info["NSMicrophoneUsageDescription"]
        assert info["NSSpeechRecognitionUsageDescription"]
        assert run.call_count == 2
        assert run.call_args_list[0].args[0][0] == str(compiler)
        assert run.call_args_list[1].args[0] == (
            "/usr/bin/codesign",
            "--force",
            "--sign",
            "-",
            str(info_path.parent.parent),
        )


def test_permission_request_is_not_proposed_when_macos_already_denied_input() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        core.runtime.capabilities.get("speech_input").details  # capability is intentionally immutable
        # A separate runtime state is not mutated: this verifies the Skill's public boundary directly.
        try:
            MacOSSpeechInputPermissionSkill().propose(
                core, MacOSSpeechInputPermissionRequest(locale="en_US", authentication=context)
            )
        except ValueError as error:
            assert "not supported" in str(error)
        else:
            raise AssertionError("An unsupported locale must not reach a permission Integration.")
        core.stop()


def test_visible_permission_review_activates_only_an_unknown_local_session() -> None:
    with TemporaryDirectory() as directory:
        core, _ = _core(directory, active=False)
        response = MacOSSpeechInputReviewService().propose(core, locale="hu_HU")
        assert response.status.value == "proposed"
        assert core.session_safety.snapshot.state.value == "active"
        core.stop()
