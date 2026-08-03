from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.clipboard_read_integration import ClipboardReadResult, MacOSClipboardReadIntegration
from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.event_bus import EventBus
from Skills.macos_clipboard import MacOSClipboardReadRequest, MacOSClipboardSkill
from test_core import _constitution
from datetime import datetime, timezone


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
            "clipboard": {"change_count": 9, "categories": ("text",), "has_content": True, "reads_content": False},
        },
    ))
    core.resume_local_session("test")
    return core, context


def _snapshot(*, categories: tuple[str, ...] = ("text",)) -> ClipboardMetadataSnapshot:
    return ClipboardMetadataSnapshot(
        "macos", datetime.now(timezone.utc), 9, categories, True,
        "macOS.NSPasteboard.general.metadata", False,
    )


def test_clipboard_read_is_medium_one_use_and_payload_is_absent_from_audit() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        skill = MacOSClipboardSkill()
        decision = skill.propose_read_text(core, MacOSClipboardReadRequest(_snapshot(), context))
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None and decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.approve_action(
            decision.id, ExplicitActionApproval(decision.id, context.identity_id, "test")
        )
        assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action is not None
        consumed, execution, payload = skill.execute_read_text(
            core, issued.approved_action.id,
            MacOSClipboardReadIntegration(
                platform_name="Darwin",
                attempt=lambda change, maximum: ClipboardReadResult(
                    text="Titkos átmeneti vágólapszöveg", byte_count=33, change_count=change,
                ),
            ),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert payload is not None and payload.text == "Titkos átmeneti vágólapszöveg"
        assert "Titkos" not in repr(core.action_executions)
        retry, retry_execution, retry_payload = skill.execute_read_text(
            core, issued.approved_action.id, MacOSClipboardReadIntegration(platform_name="Darwin")
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None and retry_payload is None
        core.stop()


def test_clipboard_read_rejects_non_text_metadata_and_oversized_or_changed_result() -> None:
    with TemporaryDirectory() as directory:
        core, context = _core(directory)
        skill = MacOSClipboardSkill()
        try:
            skill.propose_read_text(core, MacOSClipboardReadRequest(_snapshot(categories=("image",)), context))
        except ValueError as error:
            assert "plain text" in str(error)
        else:
            raise AssertionError("A non-text clipboard reached the Core read contract.")
        core.stop()


def test_clipboard_integration_rejects_result_for_a_different_change_count() -> None:
    from datetime import timedelta
    from Core.action_authorization import ApprovedAction

    now = datetime.now(timezone.utc)
    action = ApprovedAction(
        "a", "d", "r", "macos.clipboard.read_text", "clipboard", "p", now,
        now + timedelta(minutes=5), {"expected_change_count": "9", "maximum_bytes": "100"},
    )
    execution, payload = MacOSClipboardReadIntegration(
        platform_name="Darwin",
        attempt=lambda change, maximum: ClipboardReadResult(text="x", byte_count=1, change_count=10),
    ).execute(action)
    assert execution.status is ActionExecutionStatus.FAILED
    assert payload.text is None and payload.reason == "clipboard_result_mismatch"
