from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.linux.clipboard_write_integration import LinuxClipboardWriteIntegration, LinuxClipboardWriteResult
from Integrations.linux.notification_integration import LinuxNotificationIntegration, LinuxNotificationResult
from Integrations.linux.window_management_integration import LinuxWindowManagementIntegration
from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.event_bus import EventBus
from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact
from Platform.Linux.foreground_discovery import LinuxForegroundDiscovery
from Platform.Linux.clipboard_discovery import LinuxClipboardDiscovery
from Platform.Linux.notification_discovery import LinuxNotificationDiscovery
from Platform.notification import NotificationCapabilitySnapshot
from Skills.linux_clipboard import LinuxClipboardSkill
from Skills.linux_notification import LinuxNotificationSkill
from Skills.linux_window_management import LinuxWindowAction, LinuxWindowManagementSkill, LinuxWindowRequest
from test_core import _constitution


class _FakePlatform:
    def __init__(self) -> None: self.events = EventBus()
    def discover(self): return {}
    def start_monitor(self): pass
    def stop_monitor(self): pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self): return True


def _core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Owner")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"), identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
    )
    core.start(EngineRuntime(
        EngineConfig(log_level="INFO", log_file=None), _FakePlatform(),
        {
            "platform": {"system": "Linux"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {}}, "ai": {"ollama": {}},
            "software": {"application_catalog": (), "tool_catalog": {}},
            "accessibility": {"process_trusted": True},
            "clipboard": {"change_count": 7, "reads_content": False},
            "notifications": {"framework_available": True},
        },
    ))
    core.session_safety.resume("test")
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)


def _approve(core: Core, decision_id: str, auth: AuthenticationContext) -> str:
    issued = core.approve_action(decision_id, ExplicitActionApproval(decision_id, auth.identity_id, "test"))
    assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action
    return issued.approved_action.id


def _foreground(*, age: float = 0, pid: int = 42, window_id: int = 9) -> ForegroundApplicationSnapshot:
    return ForegroundApplicationSnapshot(
        "linux", datetime.now(timezone.utc) - timedelta(seconds=age), pid, "test-app", None, "regular",
        ForegroundWindowFact(window_id, pid, 10, 20, 800, 600, True), LinuxForegroundDiscovery.SOURCE,
    )


def test_foreground_capability_is_truthful_for_x11_wayland_and_unknown() -> None:
    snapshot = _foreground()
    assert LinuxForegroundDiscovery(protocol_reader=lambda: "x11", native_reader=lambda: snapshot).read() is snapshot
    for protocol in ("wayland", "unknown"):
        discovery = LinuxForegroundDiscovery(protocol_reader=lambda value=protocol: value, native_reader=lambda: snapshot)
        assert discovery.capability()["available"] is False
        try: discovery.read()
        except RuntimeError as error:
            expected = "wayland_window_orientation_unsupported" if protocol == "wayland" else "display_protocol_unknown"
            assert expected in str(error)
        else: raise AssertionError("Unsupported display protocol did not fail closed.")


def test_foreground_snapshot_is_fresh_payload_free_and_provenanced() -> None:
    value = _foreground().as_dict()
    assert value["source"] == LinuxForegroundDiscovery.SOURCE
    assert value["reads_window_content"] is False
    assert value["observed_at"]
    assert "title" not in json.dumps(value).lower()


def test_window_skill_rejects_stale_and_mismatched_evidence() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        for snapshot in (_foreground(age=30), ForegroundApplicationSnapshot("linux", datetime.now(timezone.utc), 43, "x", None, "regular", ForegroundWindowFact(9, 42, 0, 0, 1, 1, True), LinuxForegroundDiscovery.SOURCE)):
            try: LinuxWindowManagementSkill().propose(core, LinuxWindowRequest(LinuxWindowAction.MINIMIZE, snapshot), auth)
            except ValueError: pass
            else: raise AssertionError("Unsafe window evidence was accepted.")
        core.stop()


def test_window_integration_revalidates_exact_current_window() -> None:
    snapshot = _foreground()
    params = {"owner_pid": "42", "window_id": "9", "x": "10", "y": "20", "width": "800", "height": "600", "observed_at": datetime.now(timezone.utc).isoformat()}
    action = ApprovedAction("a", "d", "r", "linux.window.minimize", "window_management", "approval", datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1), params)
    calls = []
    ok = LinuxWindowManagementIntegration(snapshot_reader=lambda: snapshot, actor=lambda operation, window: calls.append((operation, window)), platform_name="Linux").execute(action)
    mismatch = LinuxWindowManagementIntegration(snapshot_reader=lambda: _foreground(window_id=10), actor=lambda *_: None, platform_name="Linux").execute(action)
    assert ok.status is ActionExecutionStatus.SUCCESS and calls == [("linux.window.minimize", 9)]
    assert mismatch.status is ActionExecutionStatus.NOT_EXECUTABLE and mismatch.reason == "window_evidence_mismatch"


def test_window_integration_rejects_stale_or_content_bearing_current_evidence() -> None:
    params = {"owner_pid": "42", "window_id": "9", "x": "10", "y": "20", "width": "800", "height": "600", "observed_at": datetime.now(timezone.utc).isoformat()}
    action = ApprovedAction("a", "d", "r", "linux.window.minimize", "window_management", "approval", datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1), params)
    stale = LinuxWindowManagementIntegration(snapshot_reader=lambda: _foreground(age=30), actor=lambda *_: None, platform_name="Linux").execute(action)
    content_bearing = ForegroundApplicationSnapshot(
        "linux", datetime.now(timezone.utc), 42, "test-app", None, "regular",
        ForegroundWindowFact(9, 42, 10, 20, 800, 600, True), "untrusted.source", False,
    )
    untrusted = LinuxWindowManagementIntegration(snapshot_reader=lambda: content_bearing, actor=lambda *_: None, platform_name="Linux").execute(action)
    assert stale.reason == "stale_current_window_evidence"
    assert untrusted.reason == "current_x11_window_unavailable"


def test_clipboard_payload_is_utf8_bounded_single_use_and_audit_free() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        snapshot = ClipboardMetadataSnapshot("linux", datetime.now(timezone.utc), 7, ("other",), True, LinuxClipboardDiscovery.SOURCE)
        text = "ártalmatlan próba"
        decision = LinuxClipboardSkill().propose_write_text(core, snapshot=snapshot, authentication=auth, text=text)
        assert decision.action_proposal is not None
        assert text not in json.dumps(dict(decision.action_proposal.parameters))
        action_id = _approve(core, decision.id, auth)
        seen = []
        integration = LinuxClipboardWriteIntegration(attempt=lambda payload: seen.append(payload) or LinuxClipboardWriteResult(len(payload)), metadata_reader=lambda: snapshot, platform_name="Linux", xclip_path="/usr/bin/xclip")
        consumed, result = LinuxClipboardSkill.execute_write_text(core, action_id, integration)
        replay, replay_result = LinuxClipboardSkill.execute_write_text(core, action_id, integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE and result.status is ActionExecutionStatus.SUCCESS
        assert seen == [text.encode()] and replay.status is ActionAuthorizationStatus.ALREADY_CONSUMED and replay_result is None
        assert text not in json.dumps([dict(item.parameters) for item in core.action_executions])
        core.stop()


def test_clipboard_missing_tool_and_oversize_fail_closed() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        snapshot = ClipboardMetadataSnapshot("linux", datetime.now(timezone.utc), 0, (), False, LinuxClipboardDiscovery.SOURCE)
        try: LinuxClipboardSkill().propose_write_text(core, snapshot=snapshot, authentication=auth, text="x" * 65_537)
        except ValueError: pass
        else: raise AssertionError("Oversize clipboard payload was accepted.")
        action = ApprovedAction("a", "d", "r", "linux.clipboard.write_text", "clipboard", "approval", datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1), {})
        assert LinuxClipboardWriteIntegration(platform_name="Linux", xclip_path="").execute(action, text="x").status is ActionExecutionStatus.NOT_EXECUTABLE
        core.stop()


def test_clipboard_write_rejects_changed_snapshot_before_native_attempt() -> None:
    from hashlib import sha256
    payload = "text".encode()
    action = ApprovedAction(
        "a", "d", "r", "linux.clipboard.write_text", "clipboard", "approval",
        datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1),
        {"expected_change_count": "7", "payload_id": "p", "payload_sha256": sha256(payload).hexdigest(), "payload_bytes": str(len(payload))},
    )
    current = ClipboardMetadataSnapshot("linux", datetime.now(timezone.utc), 8, (), False, LinuxClipboardDiscovery.SOURCE)
    called = []
    result = LinuxClipboardWriteIntegration(
        attempt=lambda data: called.append(data) or LinuxClipboardWriteResult(len(data)),
        metadata_reader=lambda: current, platform_name="Linux", xclip_path="/usr/bin/xclip",
    ).execute(action, text="text")
    assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
    assert result.reason == "clipboard_changed" and called == []


def test_clipboard_write_rejects_untrusted_or_permission_failed_metadata() -> None:
    from hashlib import sha256
    payload = b"text"
    action = ApprovedAction(
        "a", "d", "r", "linux.clipboard.write_text", "clipboard", "approval",
        datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1),
        {"expected_change_count": "7", "payload_id": "p", "payload_sha256": sha256(payload).hexdigest(), "payload_bytes": "4"},
    )
    untrusted = ClipboardMetadataSnapshot("other", datetime.now(timezone.utc), 7, (), False, "test")
    result = LinuxClipboardWriteIntegration(
        attempt=lambda _: LinuxClipboardWriteResult(4), metadata_reader=lambda: untrusted,
        platform_name="Linux", xclip_path="/usr/bin/xclip",
    ).execute(action, text="text")
    denied = LinuxClipboardWriteIntegration(
        attempt=lambda _: LinuxClipboardWriteResult(4), metadata_reader=lambda: (_ for _ in ()).throw(PermissionError()),
        platform_name="Linux", xclip_path="/usr/bin/xclip",
    ).execute(action, text="text")
    assert result.reason == "clipboard_metadata_untrusted"
    assert denied.reason == "clipboard_metadata_unavailable"


def test_notification_payload_is_single_use_and_outcome_is_payload_free() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        capability = NotificationCapabilitySnapshot("linux", datetime.now(timezone.utc), True, True, "authorized", False, LinuxNotificationDiscovery.SOURCE)
        title, body = "Teszt", "Ártalmatlan értesítés"
        decision = LinuxNotificationSkill().propose(core, capability=capability, authentication=auth, title=title, body=body)
        assert decision.action_proposal is not None
        proposal_parameters = json.dumps(dict(decision.action_proposal.parameters))
        assert title not in proposal_parameters and body not in proposal_parameters
        action_id = _approve(core, decision.id, auth); seen = []
        integration = LinuxNotificationIntegration(attempt=lambda t, b: seen.append((t, b)) or LinuxNotificationResult(len((t+"\0"+b).encode())), capability_reader=lambda: capability, platform_name="Linux")
        consumed, result = LinuxNotificationSkill.execute(core, action_id, integration)
        replay, replay_result = LinuxNotificationSkill.execute(core, action_id, integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE and result.status is ActionExecutionStatus.SUCCESS
        assert seen == [(title, body)] and replay.status is ActionAuthorizationStatus.ALREADY_CONSUMED and replay_result is None
        assert title not in json.dumps([dict(item.parameters) for item in core.action_executions])
        core.stop()


def test_notification_test_attempt_does_not_bypass_linux_platform_guard() -> None:
    encoded = b"Test\0body"
    from hashlib import sha256

    action = ApprovedAction(
        "a", "d", "r", "linux.notification.deliver", "notifications", "approval",
        datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1),
        {"payload_id": "p", "payload_sha256": sha256(encoded).hexdigest(), "payload_bytes": str(len(encoded))},
    )
    capability = NotificationCapabilitySnapshot(
        "linux", datetime.now(timezone.utc), True, True, "authorized", False,
        LinuxNotificationDiscovery.SOURCE,
    )
    result = LinuxNotificationIntegration(
        attempt=lambda *_: LinuxNotificationResult(len(encoded)),
        capability_reader=lambda: capability,
        platform_name="Darwin",
    ).execute(action, title="Test", body="body")

    assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
    assert result.reason == "libnotify_required"


def test_notification_rejects_stale_readiness_and_permission_failure() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        stale = NotificationCapabilitySnapshot("linux", datetime.now(timezone.utc)-timedelta(seconds=30), True, True, "authorized", False, LinuxNotificationDiscovery.SOURCE)
        try:
            LinuxNotificationSkill().propose(core, capability=stale, authentication=auth, title="Test", body="body")
        except ValueError as error:
            assert "stale" in str(error).lower()
        else:
            raise AssertionError("Stale notification readiness was accepted.")
        core.stop()

    encoded = b"Test\0body"
    from hashlib import sha256
    action = ApprovedAction(
        "a", "d", "r", "linux.notification.deliver", "notifications", "approval",
        datetime.now(timezone.utc), datetime.now(timezone.utc)+timedelta(minutes=1),
        {"payload_id": "p", "payload_sha256": sha256(encoded).hexdigest(), "payload_bytes": str(len(encoded))},
    )
    result = LinuxNotificationIntegration(
        attempt=lambda *_: LinuxNotificationResult(len(encoded)),
        capability_reader=lambda: (_ for _ in ()).throw(PermissionError()), platform_name="Linux",
    ).execute(action, title="Test", body="body")
    assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
    assert result.reason == "notification_readiness_unavailable"
