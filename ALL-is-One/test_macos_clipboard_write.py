from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.clipboard_write_integration import ClipboardWriteResult, MacOSClipboardWriteIntegration
from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.event_bus import EventBus
from Skills.macos_clipboard import MacOSClipboardSkill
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
            "platform": {"system": "Darwin"},
            "clipboard": {
                "change_count": 12,
                "categories": ("text",),
                "has_content": True,
                "reads_content": False,
            },
        },
    ))
    core.resume_local_session("test")
    return core, context


def _snapshot() -> ClipboardMetadataSnapshot:
    return ClipboardMetadataSnapshot(
        "macos", datetime.now(timezone.utc), 12, ("text",), True,
        "macOS.NSPasteboard.general.metadata", False,
    )


def test_clipboard_write_is_medium_one_use_and_payloadless_in_audit() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        skill = MacOSClipboardSkill()
        secret = "Átmeneti titkos vágólapszöveg"
        decision = skill.propose_write_text(
            core, snapshot=_snapshot(), authentication=context, text=secret,
        )
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert secret not in repr(decision)
        issued = core.approve_action(
            decision.id, ExplicitActionApproval(decision.id, context.identity_id, "test")
        )
        assert issued.approved_action is not None
        consumed, execution = skill.execute_write_text(
            core,
            issued.approved_action.id,
            MacOSClipboardWriteIntegration(
                platform_name="Darwin",
                attempt=lambda change, payload: ClipboardWriteResult(change + 2, len(payload)),
            ),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert secret not in repr(core.action_executions)
        retry, retry_execution = skill.execute_write_text(
            core, issued.approved_action.id, MacOSClipboardWriteIntegration(platform_name="Darwin")
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None
        core.stop()


def test_clipboard_write_rejects_oversized_payload_and_changed_clipboard() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        skill = MacOSClipboardSkill()
        try:
            skill.propose_write_text(
                core, snapshot=_snapshot(), authentication=context, text="x" * 65_537,
            )
        except ValueError as error:
            assert "65,536" in str(error)
        else:
            raise AssertionError("An oversized clipboard payload was staged.")

        decision = skill.propose_write_text(
            core, snapshot=_snapshot(), authentication=context, text="safe",
        )
        issued = core.approve_action(
            decision.id, ExplicitActionApproval(decision.id, context.identity_id, "test")
        )
        assert issued.approved_action is not None
        _, execution = skill.execute_write_text(
            core,
            issued.approved_action.id,
            MacOSClipboardWriteIntegration(
                platform_name="Darwin",
                attempt=lambda change, payload: ClipboardWriteResult(reason="clipboard_changed"),
            ),
        )
        assert execution is not None and execution.status is ActionExecutionStatus.FAILED
        assert execution.reason == "clipboard_changed"
        core.stop()
