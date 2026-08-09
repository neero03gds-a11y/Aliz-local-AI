from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.speech_integration import MacOSSpeechPreviewIntegration
from Platform.event_bus import EventBus
from Skills.macos_speech import MacOSSpeechSkill, MacOSTextReadbackRequest, MacOSVoicePreviewRequest
from test_core import _constitution


class _FakePlatform:
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self): return {}
    def start_monitor(self) -> None: pass
    def stop_monitor(self) -> None: pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self) -> bool: return True


def _ready_core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"), identity_registry=identities)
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
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.LOW)


def test_voice_preview_uses_the_discovered_default_and_fixed_system_sample() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = MacOSSpeechSkill().propose(core, MacOSVoicePreviewRequest(authentication=authentication))
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.LOW
        approval = ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction")
        issued = core.approve_action(decision.id, approval)
        assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action is not None
        commands: list[tuple[str, ...]] = []
        integration = MacOSSpeechPreviewIntegration(
            runner=commands.append,
            catalog_provider=lambda: ({"name": "Tünde (Premium)", "sample": "Üdvözlöm! A nevem Tünde."},),
            platform_name="Darwin",
        )
        consumed, result = MacOSSpeechSkill.execute(core, issued.approved_action.id, integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [("/usr/bin/say", "-v", "Tünde (Premium)", "--", "Üdvözlöm! A nevem Tünde.")]
        core.stop()


def test_voice_preview_rechecks_that_the_approved_voice_still_exists() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = MacOSSpeechSkill().propose(core, MacOSVoicePreviewRequest(authentication=authentication))
        approval = ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction")
        issued = core.approve_action(decision.id, approval)
        assert issued.approved_action is not None
        _, result = MacOSSpeechSkill.execute(
            core, issued.approved_action.id,
            MacOSSpeechPreviewIntegration(catalog_provider=lambda: (), platform_name="Darwin"),
        )
        assert result is not None and result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert result.reason is not None and "no longer present" in result.reason
        core.stop()


def test_explicitly_selected_local_text_can_be_read_back_only_after_approval() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = MacOSSpeechSkill().propose_readback(
            core,
            MacOSTextReadbackRequest("Ez már helyben látható válasz.", rate=190, pitch=55, volume=70, authentication=authentication),
        )
        approval = ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction")
        issued = core.approve_action(decision.id, approval)
        assert issued.approved_action is not None
        commands: list[tuple[str, ...]] = []
        _, result = MacOSSpeechSkill.execute(
            core,
            issued.approved_action.id,
            MacOSSpeechPreviewIntegration(
                runner=commands.append,
                catalog_provider=lambda: ({"name": "Tünde (Premium)", "sample": "minta"},),
                platform_name="Darwin",
            ),
        )
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [
            ("/usr/bin/say", "-v", "Tünde (Premium)", "-r", "190", "--", "[[pbas 55]][[volm 0.70]]Ez már helyben látható válasz.")
        ]
        core.stop()


def test_text_readback_has_a_bounded_local_character_limit() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        try:
            MacOSSpeechSkill().propose_readback(
                core, MacOSTextReadbackRequest("a" * 12_001, authentication=authentication)
            )
        except ValueError as error:
            assert "exceeds 12000" in str(error)
        else:
            raise AssertionError("Expected the local text readback size limit to reject the request.")
        core.stop()


def test_started_local_readback_can_be_stopped_without_global_process_control() -> None:
    class _FakeProcess:
        terminated = False
        def poll(self): return None
        def terminate(self) -> None: self.terminated = True

    integration = MacOSSpeechPreviewIntegration(platform_name="Darwin")
    process = _FakeProcess()
    integration._process = process  # type: ignore[assignment]
    assert integration.stop() is True
    assert process.terminated is True
    assert integration.stop() is False


def test_speech_launch_waits_until_playback_finishes_before_reporting_completion() -> None:
    class _CompletedProcess:
        def wait(self) -> int: return 0

    integration = MacOSSpeechPreviewIntegration(platform_name="Darwin")
    process = _CompletedProcess()
    with patch("Integrations.macOS.speech_integration.subprocess.Popen", return_value=process) as popen:
        integration._launch_speech(("/usr/bin/say", "Szia"))
    popen.assert_called_once()
    assert integration._process is None


def test_neural_readback_uses_the_approved_local_engine_and_model() -> None:
    class _FakeNeuralDiscovery:
        BERTA_MODEL_ID = "vits-piper-hu_HU-berta-medium"
        BERTA_MODEL_SHA256 = "expected"
        runtime_python = Path("/local/speech/python")
        berta_model_directory = Path("/local/speech/berta")

    voice = {
        "name": "Berta (Neural Offline)",
        "sample": "Szia Gábor!",
        "engine_id": "sherpa_onnx",
        "model_id": "vits-piper-hu_HU-berta-medium",
    }
    integration = MacOSSpeechPreviewIntegration(
        runner=lambda _command: None,
        catalog_provider=lambda: (voice,),
        platform_name="Darwin",
    )
    action = SimpleNamespace(
        action=integration.TEXT_READBACK,
        capability="speech_output",
        parameters={
            "voice_name": voice["name"], "text": "Helyi neurális válasz.",
            "rate": "175", "pitch": "50", "volume": "80",
            "engine_id": "sherpa_onnx", "model_id": voice["model_id"],
        },
    )
    with patch("Integrations.macOS.speech_integration.LocalNeuralVoiceDiscovery", _FakeNeuralDiscovery), patch.object(
        integration, "_sha256", return_value="expected"
    ):
        command = integration._command_for(action)  # type: ignore[arg-type]
    assert command[0] == "/local/speech/python"
    assert "sherpa_onnx_tts_worker.py" in command[1]
    assert command[-2:] == ("--text", "Helyi neurális válasz.")


def test_neural_worker_is_reused_after_the_model_becomes_ready() -> None:
    class _Readable:
        def __init__(self) -> None:
            self.lines = iter((
                '{"status":"ready"}\n',
                '{"status":"completed"}\n',
                '{"status":"completed"}\n',
            ))
        def readline(self) -> str: return next(self.lines)

    class _Writable:
        def __init__(self) -> None: self.values: list[str] = []
        def write(self, value: str) -> None: self.values.append(value)
        def flush(self) -> None: pass

    class _WarmProcess:
        def __init__(self) -> None:
            self.stdin = _Writable()
            self.stdout = _Readable()
        def poll(self): return None

    command = (
        "/local/speech/python", "/app/sherpa_onnx_tts_worker.py",
        "--model-dir", "/local/speech/berta", "--output", "/tmp/berta.wav",
        "--speed", "1.0", "--volume", "0.8", "--text", "Szia Gábor!",
    )
    integration = MacOSSpeechPreviewIntegration(platform_name="Darwin")
    process = _WarmProcess()
    with patch("Integrations.macOS.speech_integration.subprocess.Popen", return_value=process) as popen:
        integration._launch_speech(command)
        integration._launch_speech(command)
    popen.assert_called_once()
    assert len(process.stdin.values) == 2
    assert all('"text": "Szia Gábor!"' in value for value in process.stdin.values)
