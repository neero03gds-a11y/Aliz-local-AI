from __future__ import annotations

from datetime import datetime, timezone
from http.client import HTTPConnection
import json
from threading import Event

import pytest

import Interaction.local_web as local_web_module

from Core.user_interaction import (
    UserInteractionResponse,
    UserInteractionStatus,
)
from Core.session_safety import SessionSafetyService
from Core.task_service import TaskService, TaskStatus
from Interaction.action_review import ActionReviewResponse, ActionReviewStatus
from Interaction.local_web import LocalWebUIAdapter


class CapturingGateway:
    def __init__(self) -> None:
        self.requests = []
        self.context_preparations: list[dict[str, str]] = []
        self.session_safety = SessionSafetyService()
        self.task_service = TaskService()

    def restrict_local_session(self, source: str) -> None:
        self.session_safety.restrict(source)

    def resume_local_session(self, source: str) -> None:
        self.session_safety.resume(source)

    def handle_user_interaction(self, request):
        self.requests.append(request)
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            "Core response",
            {"source": request.source, "private_diagnostic": "visible only on request"},
        )

    def describe_ai_options(self):
        return (
            {
                "provider_id": "ollama",
                "status": "available",
                "reason": None,
                "models": ("gemma3:4b",),
                "data_route": "local",
            },
        )

    def prepare_workspace_context_review(self, workspace: str, *, provider_id: str, model: str):
        self.context_preparations.append(
            {"workspace": workspace, "provider_id": provider_id, "model": model}
        )
        return PreparedContextReview()

    def create_task(self, title: str, *, source: str, steps: tuple[str, ...] = ()):
        return self.task_service.create(title, source=source, steps=steps)

    def transition_task(self, task_id: str, status: TaskStatus):
        return self.task_service.transition(task_id, status)

    def delete_task(self, task_id: str):
        return self.task_service.delete(task_id)

    def describe_tasks(self):
        return tuple(task.describe() for task in self.task_service.all())

    def describe_dashboard(self):
        return {
            "schema": "dashboard_snapshot.v1",
            "overview": {"origin": "live", "status": "ready"},
            "domains": (
                {
                    "id": "system",
                    "label": "Rendszer",
                    "origin": "live",
                    "status": "ready",
                },
            ),
        }

    def describe_capability_knowledge_graph(self):
        return {
            "schema_version": "capability_knowledge_graph_snapshot.v1",
            "snapshot_id": "graph-1",
            "origin": "live",
            "nodes": ({"node_id": "system.all-is-one", "status": "active"},),
            "edges": (),
        }

    def describe_operational_capability_readiness(self):
        return {
            "schema": "operational_capability_readiness.v1",
            "snapshot_id": "readiness-1",
            "current_platform": "macOS",
            "authority": "read_only_no_execution_authority",
            "items": (),
        }


class PreparedContextReview:
    """A narrow review double: values are already Core-screened in production."""

    def display(self):
        return {
            "review_id": "review-1",
            "provider_id": "ollama",
            "model": "gemma3:4b",
            "expires_at": "2026-07-26T12:00:00+00:00",
            "task_id": "workspace_orientation_summary",
            "facts": (
                {
                    "key": "workspace_name",
                    "value": "ALL-is-One_Project",
                    "source": "workspace.project_orientation",
                    "scope": "workspace",
                    "sensitivity": "local",
                },
            ),
        }

    def diagnostic(self):
        return {"review_id": "review-1", "fact_count": 1}


class CapturingActionReview:
    def __init__(self) -> None:
        self.proposals: list[dict[str, str | None]] = []
        self.approvals: list[str] = []

    def catalog(self, _gateway):
        return {
            "actions": ({"id": "macos.finder.reveal", "label": "Megmutatás a Finderben"},),
            "applications": ({"name": "Finder", "path": "/System/Library/CoreServices/Finder.app"},),
            "owner_context": {"status": "proposed", "human_message": "Aktív", "reason": None, "assurance": "low"},
        }

    def propose(self, _gateway, *, action: str, target_path: str | None, application_path: str | None):
        self.proposals.append({"action": action, "target_path": target_path, "application_path": application_path})
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Javaslat elkészült.",
            decision_id="decision-1",
            action=action,
            capability="filesystem",
            parameters={"target_path": target_path or ""},
        )

    def approve_and_execute(self, _gateway, decision_id: str):
        self.approvals.append(decision_id)
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A jóváhagyott macOS-művelet láthatóan elindult.",
            decision_id=decision_id,
        )

    def reveal_selected_candidate(self, _gateway, target_path: str):
        self.proposals.append(
            {
                "action": "macos.finder.reveal",
                "target_path": target_path,
                "application_path": None,
            }
        )
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A kiválasztott elem megmutatása elindult.",
        )

    def open_selected_candidate_in_application(self, _gateway, target_path: str, application_path: str):
        self.proposals.append(
            {
                "action": "macos.document.open",
                "target_path": target_path,
                "application_path": application_path,
            }
        )
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A kiválasztott projekt megnyitása elindult.",
        )

    def open_selected_application(self, _gateway, application_path: str):
        self.proposals.append(
            {
                "action": "macos.application.open",
                "target_path": None,
                "application_path": application_path,
            }
        )
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A kiválasztott alkalmazás megnyitása elindult.",
        )


class CapturingWindowsActionReview(CapturingActionReview):
    def catalog(self, _gateway):
        return {
            "actions": (
                {"id": "windows.explorer.reveal", "label": "Megmutatás az Explorerben"},
            ),
            "applications": (
                {"name": "Notepad", "path": "C:\\Windows\\System32\\notepad.exe"},
            ),
            "owner_context": {
                "status": "proposed",
                "human_message": "Aktív",
                "reason": None,
                "assurance": "low",
            },
        }


class CapturingDictationReview:
    def __init__(self) -> None:
        self.proposals: list[str] = []
        self.approvals: list[str] = []

    def catalog(self, _gateway):
        return {
            "status": "ready_for_explicit_integration",
            "preferred_locale": "hu_HU",
            "supported_locales": ("hu_HU",),
            "automatic_send": False,
            "persistent_transcript": False,
        }

    def propose(self, _gateway, *, locale: str):
        self.proposals.append(locale)
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Diktálási javaslat.",
            decision_id="dictation-1",
        )

    def approve_and_transcribe(self, _gateway, decision_id: str):
        self.approvals.append(decision_id)
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "Diktálási piszkozat elkészült.",
            decision_id=decision_id,
            parameters={"draft_id": "draft-1", "text": "Szia", "sent": False},
        )


class CapturingVoiceSessions:
    def __init__(self) -> None:
        self.transitions: list[tuple[str, str]] = []
        self.drains: list[str] = []

    def status(self):
        return {"status": "idle", "human_message": "Nincs hangmunkamenet.", "session": None, "captures_audio": False, "stores_transcript": False}

    def prepare(self, _gateway, *, duration_seconds: int):
        return {"status": "prepared", "human_message": "Előkészítve.", "session": {"session_id": "voice-1", "state": "prepared"}, "duration_seconds": duration_seconds, "captures_audio": False, "stores_transcript": False}

    def transition(self, _gateway, *, session_id: str, target: str):
        self.transitions.append((session_id, target))
        return {"status": target, "human_message": "Átváltva.", "session": {"session_id": session_id, "state": target}, "captures_audio": False, "stores_transcript": False}

    def drain_segments(self, _gateway, *, session_id: str):
        self.drains.append(session_id)
        return {"status": "success", "segments": [{"sequence": 1, "text": "Szia", "final": True}], "persistent_transcript": False, "stores_transcript": False}

class CapturingShortcutsReview:
    def __init__(self) -> None:
        self.proposals: list[str] = []
        self.approvals: list[str] = []

    def catalog(self, _gateway):
        return {
            "shortcuts": ("Safe Test",),
            "owner_context": {"status": "proposed", "human_message": "Aktív", "reason": None, "assurance": "high"},
            "policy_level": "high",
        }

    def propose(self, _gateway, *, shortcut_name: str):
        self.proposals.append(shortcut_name)
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "A Shortcut javaslat elkészült.",
            decision_id="shortcut-decision-1",
            action="macos.shortcuts.run",
            capability="developer_tools",
            parameters={"shortcut_name": shortcut_name},
        )

    def approve_and_execute(self, _gateway, decision_id: str):
        self.approvals.append(decision_id)
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A jóváhagyott macOS Shortcut elindult.",
            decision_id=decision_id,
        )


class CapturingSpeechReview:
    def __init__(self) -> None:
        self.proposals: list[str] = []
        self.approvals: list[str] = []
        self.readback_profiles: list[tuple[str | None, int, int, int]] = []

    def catalog(self, _gateway):
        return {
            "voices": ({"name": "Tünde (Premium)", "locale": "hu_HU"},),
            "default_voice": {"name": "Tünde (Premium)"},
            "owner_context": {"status": "proposed", "human_message": "Aktív", "reason": None, "assurance": "low"},
            "policy_level": "low",
        }

    def propose(self, _gateway, *, voice_name: str):
        self.proposals.append(voice_name)
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "A hangminta javaslat elkészült.",
            decision_id="speech-decision-1",
            action="macos.speech.preview_voice",
            capability="speech_output",
            parameters={"voice_name": voice_name},
        )

    def approve_and_execute(self, _gateway, decision_id: str):
        self.approvals.append(decision_id)
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A jóváhagyott macOS hangminta lejátszása elindult.",
            decision_id=decision_id,
        )

    def propose_readback(self, _gateway, *, text: str):
        self.proposals.append(text)
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "A felolvasási javaslat elkészült.",
            decision_id="speech-readback-1",
            action="macos.speech.read_text",
            capability="speech_output",
            parameters={"text": text},
        )

    def readback_with_persistent_local_approval(self, _gateway, *, text: str, voice_name: str | None = None, rate: int = 175, pitch: int = 50, volume: int = 80):
        self.proposals.append(text)
        self.readback_profiles.append((voice_name, rate, pitch, volume))
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A helyi, állandó felolvasási beállítás alapján az AI-válasz felolvasása elindult.",
            decision_id="speech-auto-1",
        )

    def stop_readback(self):
        return ActionReviewResponse(ActionReviewStatus.EXECUTED, "A helyi felolvasás leállt.")


def _request(
    adapter: LocalWebUIAdapter,
    method: str,
    path: str,
    body: object | None = None,
    *,
    headers: dict[str, str] | None = None,
):
    info = adapter.server_info
    assert info is not None
    connection = HTTPConnection(info.host, info.port, timeout=2)
    request_headers = {"Host": f"127.0.0.1:{info.port}", **(headers or {})}
    data = None
    if body is not None:
        data = json.dumps(body)
        request_headers["Content-Type"] = "application/json"
    connection.request(method, path, body=data, headers=request_headers)
    response = connection.getresponse()
    payload = response.read().decode("utf-8")
    connection.close()
    return response.status, payload


def test_local_web_ui_is_loopback_only_and_stops_idempotently() -> None:
    dashboard_token = "t" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=dashboard_token)
    info = adapter.start(CapturingGateway())

    assert info.host == "127.0.0.1"
    assert info.port > 0
    assert adapter.start(CapturingGateway()) == info
    adapter.stop()
    adapter.stop()
    assert adapter.server_info is None


def test_dashboard_foreign_origin_fails_closed_with_a_valid_token() -> None:
    token = "o" * 32
    origin = "http://127.0.0.1:3010"
    adapter = LocalWebUIAdapter(
        port=0, dashboard_token=token, dashboard_origin=origin
    )
    adapter.start(CapturingGateway())
    try:
        foreign, _ = _request(
            adapter,
            "GET",
            "/api/dashboard/snapshot",
            headers={
                "X-ALL-is-One-Dashboard-Token": token,
                "Origin": "http://evil.example:3010",
            },
        )
        allowed, body = _request(
            adapter,
            "GET",
            "/api/dashboard/snapshot",
            headers={"X-ALL-is-One-Dashboard-Token": token, "Origin": origin},
        )

        assert foreign == 403
        assert allowed == 200
        assert json.loads(body)["dashboard"]["overview"]["origin"] == "live"
    finally:
        adapter.stop()


def test_linux_dashboard_actions_are_truthfully_unavailable_without_common_review() -> None:
    token = "l" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=token)
    adapter.start(CapturingGateway())
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        catalog_status, catalog_body = _request(
            adapter, "GET", "/api/dashboard/actions/linux", headers=headers
        )
        proposal_status, proposal_body = _request(
            adapter,
            "POST",
            "/api/dashboard/actions/linux/propose",
            {"action": "linux.files.create_file", "target_path": "/tmp/not-used"},
            headers=headers,
        )

        catalog = json.loads(catalog_body)
        outcome = json.loads(proposal_body)
        assert catalog_status == 200
        assert catalog["status"] == "unavailable"
        assert catalog["execution_enabled"] is False
        assert catalog["authority"] == "common_core_review_required"
        assert proposal_status == 503
        assert outcome["status"] == "not_executable"
        assert outcome["execution_started"] is False
        assert "/tmp/not-used" not in proposal_body
    finally:
        adapter.stop()


@pytest.mark.parametrize(
    "origin",
    (
        "https://127.0.0.1:3010",
        "http://localhost:3010",
        "http://127.0.0.1:3010/path",
        "http://user@127.0.0.1:3010",
        "http://127.0.0.1:3010?token=secret",
    ),
)
def test_dashboard_origin_configuration_accepts_only_exact_ipv4_loopback(origin) -> None:
    with pytest.raises(ValueError, match="exact loopback"):
        LocalWebUIAdapter(
            port=0, dashboard_token="o" * 32, dashboard_origin=origin
        )


def test_local_web_startup_failure_rolls_back_the_listener(monkeypatch) -> None:
    class FailingThread:
        def __init__(self, **_kwargs) -> None:
            pass

        def start(self) -> None:
            raise RuntimeError("thread startup failed")

    monkeypatch.setattr(local_web_module, "Thread", FailingThread)
    adapter = LocalWebUIAdapter(port=0, dashboard_token="r" * 32)

    with pytest.raises(RuntimeError, match="startup failed"):
        adapter.start(CapturingGateway())

    assert adapter.server_info is None
    adapter.stop()


def test_dashboard_token_can_request_one_runtime_shutdown() -> None:
    dashboard_token = "t" * 32
    shutdowns: list[str] = []
    shutdown_requested = Event()

    def request_shutdown() -> None:
        shutdowns.append("requested")
        shutdown_requested.set()

    adapter = LocalWebUIAdapter(
        port=0,
        dashboard_token=dashboard_token,
        runtime_shutdown=request_shutdown,
    )
    adapter.start(CapturingGateway())
    try:
        denied, _ = _request(adapter, "POST", "/api/dashboard/runtime/shutdown")
        assert denied == 403
        accepted, body = _request(
            adapter,
            "POST",
            "/api/dashboard/runtime/shutdown",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert accepted == 202
        assert json.loads(body)["status"] == "accepted"
        assert shutdown_requested.wait(timeout=1.0)
        assert shutdowns == ["requested"]
    finally:
        adapter.stop()


def test_dashboard_token_can_read_bounded_runtime_build_status() -> None:
    dashboard_token = "r" * 32
    adapter = LocalWebUIAdapter(
        port=0,
        dashboard_token=dashboard_token,
        runtime_status=lambda: {
            "schema": "developer_alpha_runtime_status.v1",
            "lifecycle": "ready",
            "build_identity": "0.1.0+integrity.abc123",
            "started_at": "2026-08-08T12:00:00+00:00",
            "updated_at": "2026-08-08T12:01:00+00:00",
        },
    )
    adapter.start(CapturingGateway())
    try:
        denied, _ = _request(adapter, "GET", "/api/dashboard/runtime/status")
        assert denied == 403
        accepted, body = _request(
            adapter,
            "GET",
            "/api/dashboard/runtime/status",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert accepted == 200
        payload = json.loads(body)
        assert payload["runtime"] == {
            "schema": "developer_alpha_runtime_status.v1",
            "lifecycle": "ready",
            "build_identity": "0.1.0+integrity.abc123",
            "started_at": "2026-08-08T12:00:00+00:00",
            "updated_at": "2026-08-08T12:01:00+00:00",
        }
    finally:
        adapter.stop()


def test_developer_alpha_vertical_reaches_ready_conversation_approved_action_and_shutdown() -> None:
    """One regression proves the complete non-personal Alpha product path."""
    gateway = CapturingGateway()
    review = CapturingActionReview()
    token = "a" * 32
    shutdowns: list[str] = []
    shutdown_requested = Event()

    def request_shutdown() -> None:
        shutdowns.append("requested")
        shutdown_requested.set()

    adapter = LocalWebUIAdapter(
        port=0,
        dashboard_token=token,
        runtime_shutdown=request_shutdown,
    )
    adapter.start(gateway, action_review=review)
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        status, body = _request(adapter, "GET", "/api/dashboard/snapshot", headers=headers)
        assert status == 200
        assert json.loads(body)["dashboard"]["overview"]["status"] == "ready"

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/intent",
            {
                "id": "alpha-vertical-message-1",
                "name": "communication.message.submit",
                "origin": "LIVE",
                "timestamp": "2026-08-08T12:00:00+02:00",
                "target": "communication",
                "payload": {"message": "Mire képes most a rendszer?", "mode": "write"},
            },
            headers=headers,
        )
        assert status == 200
        assert json.loads(body)["human_message"] == "Core response"
        assert gateway.requests[-1].source == "dashboard_alpha"

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/actions/macos/propose",
            {"action": "macos.finder.reveal", "target_path": "/Users/test/notes.md"},
            headers=headers,
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.approvals == []

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/actions/macos/approve",
            {"decision_id": proposal["decision_id"]},
            headers=headers,
        )
        assert status == 200
        assert json.loads(body)["status"] == "executed"
        assert review.approvals == ["decision-1"]

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/runtime/shutdown",
            headers=headers,
        )
        assert status == 202 and json.loads(body)["status"] == "accepted"
        assert shutdown_requested.wait(timeout=1.0)
        assert shutdowns == ["requested"]
    finally:
        adapter.stop()


def test_local_web_ui_routes_requests_only_through_core_gateway() -> None:
    gateway = CapturingGateway()
    dashboard_token = "t" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=dashboard_token)
    adapter.start(gateway)
    try:
        status, html = _request(adapter, "GET", "/")
        assert status == 200
        assert "ALL-is-One" in html
        assert "session-state" in html
        assert "AI-kérés le van tiltva" in html
        assert "Alapértelmezett nyelvi szolgáltató" in html
        assert "providerPreferenceKey" in html
        assert "Új AI-válaszok felolvasásának előkészítése" in html
        assert "readbackPreferenceKey" in html
        assert "/api/actions/macos/speech/readback/auto" in html
        assert "Alapértelmezett kommunikáció" in html
        assert "communication-mode" in html
        assert "voice-message" in html
        assert "Hangüzenet indítása" in html
        assert "nincs háttérfigyelés" in html
        assert "/api/actions/macos/speech-input/transcribe" not in html
        assert "Hangüzenet indítása" in html
        assert "Opcionális Workspace Context Pack" in html
        assert "prepareWorkspaceContext" in html
        assert "Helyi feladatok" in html
        assert "createLocalTask" in html
        assert "Shortcut áttekintése" in html
        assert "/api/actions/macos/shortcuts/propose" in html

        status, body = _request(adapter, "GET", "/api/status")
        human = json.loads(body)
        assert status == 200
        assert human["human_message"] == "Core response"
        assert "diagnostic" not in human
        assert gateway.requests[-1].source == "local_web"

        status, body = _request(adapter, "GET", "/api/providers")
        providers = json.loads(body)["providers"]
        assert status == 200
        assert providers[0]["provider_id"] == "ollama"
        assert providers[0]["models"] == ["gemma3:4b"]

        status, body = _request(
            adapter,
            "GET",
            "/api/dashboard/providers",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        dashboard_providers = json.loads(body)["providers"]
        assert status == 200
        assert dashboard_providers[0]["provider_id"] == "ollama"

        status, _body = _request(adapter, "GET", "/api/dashboard/providers")
        assert status == 403

        status, _body = _request(
            adapter,
            "POST",
            "/api/dashboard/intent",
            {
                "id": "dashboard-control-confirm-http-1",
                "name": "layout.reset",
                "origin": "LIVE",
                "timestamp": "2026-08-03T12:01:00+02:00",
                "target": "workspace",
                "payload": {"source_channel": "dashboard"},
            },
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        status, _body = _request(
            adapter,
            "POST",
            "/api/dashboard/control/confirm",
            {"instruction_id": "dashboard-control-confirm-http-1"},
        )
        assert status == 403
        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/control/confirm",
            {"instruction_id": "dashboard-control-confirm-http-1"},
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["control"]["status"] == "ready"
        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/control/status",
            {"instruction_id": "dashboard-control-confirm-http-1"},
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["status"] == "pending"

        status, body = _request(
            adapter,
            "GET",
            "/api/dashboard/snapshot",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        alpha_snapshot = json.loads(body)
        assert status == 200
        assert alpha_snapshot["dashboard"]["schema"] == "dashboard_snapshot.v1"
        assert alpha_snapshot["dashboard"]["domains"][0]["id"] == "system"

        status, _body = _request(adapter, "GET", "/api/dashboard/snapshot")
        assert status == 403

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/session/restrict",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["state"] == "restricted"
        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/session/resume",
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["state"] == "active"

        status, body = _request(adapter, "GET", "/api/dashboard")
        dashboard = json.loads(body)
        assert status == 200
        assert dashboard["status"] == "success"
        assert dashboard["dashboard"]["schema"] == "dashboard_snapshot.v1"
        assert dashboard["dashboard"]["domains"][0]["id"] == "system"
        assert dashboard["scene"]["schema"] == "dashboard_scene.v1"
        assert dashboard["scene"]["objects"]["earth"]["id"] == "system"

        status, body = _request(
            adapter,
            "POST",
            "/api/interaction",
            {"kind": "skill", "skill_id": "system.orientation"},
        )
        assert status == 200
        assert json.loads(body)["human_message"] == "Core response"
        assert gateway.requests[-1].skill_id == "system.orientation"
        assert gateway.requests[-1].source == "local_web"

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/intent",
            {
                "id": "dashboard-intent-1",
                "name": "communication.message.submit",
                "origin": "LIVE",
                "timestamp": "2026-08-01T18:00:00+02:00",
                "target": "communication",
                "payload": {"message": "Szia", "mode": "write"},
            },
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        dashboard_intent = json.loads(body)
        assert status == 200
        assert dashboard_intent["schema"] == "dashboard_intent_result.v1"
        assert dashboard_intent["human_message"] == "Core response"
        assert gateway.requests[-1].source == "dashboard_alpha"

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/intent",
            {
                "id": "dashboard-control-http-1",
                "name": "window.open",
                "origin": "LIVE",
                "timestamp": "2026-08-03T12:00:00+02:00",
                "target": "tasks",
                "payload": {"source_channel": "dashboard"},
            },
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["control"]["status"] == "ready"
        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/control/outcome",
            {
                "instruction_id": "dashboard-control-http-1",
                "intent_name": "window.open",
                "target": "tasks",
                "state": "applied",
                "observed_at": "2026-08-03T12:00:01+02:00",
            },
            headers={"X-ALL-is-One-Dashboard-Token": dashboard_token},
        )
        assert status == 200
        assert json.loads(body)["state"] == "applied"
        status, _body = _request(
            adapter,
            "POST",
            "/api/dashboard/control/outcome",
            {
                "instruction_id": "dashboard-control-http-1",
                "intent_name": "window.open",
                "target": "tasks",
                "state": "applied",
                "observed_at": "2026-08-03T12:00:02+02:00",
            },
        )
        assert status == 403

        status, _body = _request(
            adapter,
            "POST",
            "/api/dashboard/intent",
            {
                "id": "dashboard-intent-2",
                "name": "communication.message.submit",
                "origin": "LIVE",
                "timestamp": "2026-08-01T18:00:00+02:00",
                "target": "communication",
                "payload": {"message": "Szia", "mode": "write"},
            },
        )
        assert status == 403

        status, body = _request(
            adapter,
            "POST",
            "/api/interaction",
            {
                "kind": "ai",
                "view": "diagnostic",
                "provider_id": "ollama",
                "model": "test-model",
                "user_text": "Explain the boundary.",
                "purpose": "explain",
            },
        )
        diagnostic = json.loads(body)
        assert status == 200
        assert diagnostic["diagnostic"]["source"] == "local_web"
        request = gateway.requests[-1]
        assert request.provider_id == "ollama"
        assert request.purpose.value == "explain"

        status, body = _request(
            adapter,
            "POST",
            "/api/interaction",
            {"kind": "message", "user_text": "Keresd meg az ALL-is-One_Project mappát."},
        )
        assert status == 200
        assert json.loads(body)["human_message"] == "Core response"
        assert gateway.requests[-1].kind.value == "message"
        assert gateway.requests[-1].provider_id is None

        status, body = _request(
            adapter,
            "POST",
            "/api/interaction",
            {
                "kind": "message",
                "user_text": "Keresd meg ezt.",
                "conversation_id": "browser-local-0003",
            },
        )
        assert status == 200
        assert json.loads(body)["human_message"] == "Core response"
        assert gateway.requests[-1].conversation_id == "browser-local-0003"

        status, body = _request(
            adapter,
            "POST",
            "/api/context/workspace/prepare",
            {
                "workspace": "/Users/test/ALL-is-One_Project",
                "provider_id": "ollama",
                "model": "gemma3:4b",
            },
        )
        prepared = json.loads(body)
        assert status == 200
        assert prepared["status"] == "success"
        assert prepared["review"]["review_id"] == "review-1"
        assert prepared["review"]["facts"][0]["value"] == "ALL-is-One_Project"
        assert gateway.context_preparations == [
            {
                "workspace": "/Users/test/ALL-is-One_Project",
                "provider_id": "ollama",
                "model": "gemma3:4b",
            }
        ]
    finally:
        adapter.stop()


def test_local_web_ui_rejects_invalid_or_unsupported_requests() -> None:
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(CapturingGateway())
    try:
        status, body = _request(adapter, "GET", "/api/status?view=secret")
        assert status == 400
        assert json.loads(body)["status"] == "failed"

        status, body = _request(adapter, "POST", "/api/interaction", {"kind": "status", "unexpected": True})
        assert status == 400
        assert "Unsupported request fields" in json.loads(body)["reason"]

        status, body = _request(adapter, "POST", "/api/tasks", {"title": "Teszt", "unexpected": True})
        assert status == 400
        assert "Unsupported task fields" in json.loads(body)["reason"]
    finally:
        adapter.stop()


def test_local_web_ui_exposes_ephemeral_tasks_without_execution_authority() -> None:
    gateway = CapturingGateway()
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(gateway)
    try:
        status, body = _request(adapter, "GET", "/api/tasks")
        assert status == 200
        assert json.loads(body)["tasks"] == []

        status, body = _request(
            adapter,
            "POST",
            "/api/tasks",
            {"title": "Tekintsd át a tervet", "steps": ["Állapot ellenőrzése", "Kérdések összegyűjtése"]},
        )
        created = json.loads(body)
        assert status == 200
        assert created["task"]["title"] == "Tekintsd át a tervet"
        assert created["task"]["source"] == "local_web"
        assert created["task"]["status"] == "planned"
        assert created["task"]["steps"] == ["Állapot ellenőrzése", "Kérdések összegyűjtése"]

        status, body = _request(
            adapter,
            "POST",
            "/api/tasks/transition",
            {"task_id": created["task"]["task_id"], "status": "active"},
        )
        assert status == 200
        assert json.loads(body)["task"]["status"] == "active"

        status, body = _request(adapter, "GET", "/api/tasks")
        listed = json.loads(body)
        assert status == 200
        assert listed["tasks"][0]["title"] == "Tekintsd át a tervet"
        assert listed["tasks"][0]["status"] == "active"

        status, body = _request(
            adapter,
            "POST",
            "/api/tasks/transition",
            {"task_id": created["task"]["task_id"], "status": "completed"},
        )
        assert status == 200
        assert json.loads(body)["task"]["status"] == "completed"

        status, body = _request(
            adapter,
            "POST",
            "/api/tasks/delete",
            {"task_id": created["task"]["task_id"]},
        )
        assert status == 200
        assert json.loads(body)["task"]["task_id"] == created["task"]["task_id"]

        status, body = _request(adapter, "GET", "/api/tasks")
        assert status == 200
        assert json.loads(body)["tasks"] == []
    finally:
        adapter.stop()


def test_local_web_ui_can_soft_restrict_and_resume_only_its_own_session() -> None:
    gateway = CapturingGateway()
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(gateway)
    try:
        status, body = _request(adapter, "POST", "/api/session/restrict", {})
        restricted = json.loads(body)
        assert status == 200 and restricted["state"] == "restricted"
        assert "Mac nem lett zárolva" in restricted["human_message"]
        status, body = _request(adapter, "POST", "/api/session/resume", {})
        resumed = json.loads(body)
        assert status == 200 and resumed["state"] == "active"
        assert resumed["human_message"] == "Az ALL-is-One helyi munkamenete aktív."
    finally:
        adapter.stop()


def test_local_web_ui_exposes_action_review_as_a_separate_propose_then_approve_flow() -> None:
    gateway = CapturingGateway()
    review = CapturingActionReview()
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(gateway, action_review=review)
    try:
        status, body = _request(adapter, "GET", "/api/actions/macos")
        catalog = json.loads(body)
        assert status == 200
        assert catalog["owner_context"]["assurance"] == "low"
        assert catalog["actions"][0]["id"] == "macos.finder.reveal"

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/propose",
            {"action": "macos.finder.reveal", "target_path": "/Users/test/notes.md"},
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals == [{"action": "macos.finder.reveal", "target_path": "/Users/test/notes.md", "application_path": None}]

        status, body = _request(
            adapter, "POST", "/api/actions/macos/approve", {"decision_id": proposal["decision_id"]}
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.approvals == ["decision-1"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/reveal-candidate",
            {"target_path": "/Users/test/ALL-is-One_Project"},
        )
        assert status == 200
        assert json.loads(body)["status"] == "executed"
        assert review.proposals[-1]["target_path"] == "/Users/test/ALL-is-One_Project"

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/open-candidate",
            {
                "target_path": "/Users/test/ALL-is-One_Project",
                "application_path": "/Applications/Visual Studio Code.app",
            },
        )
        assert status == 200
        assert json.loads(body)["status"] == "executed"
        assert review.proposals[-1] == {
            "action": "macos.document.open",
            "target_path": "/Users/test/ALL-is-One_Project",
            "application_path": "/Applications/Visual Studio Code.app",
        }

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/open-application",
            {"application_path": "/System/Applications/Calendar.app"},
        )
        assert status == 200
        assert json.loads(body)["status"] == "executed"
        assert review.proposals[-1] == {
            "action": "macos.application.open",
            "target_path": None,
            "application_path": "/System/Applications/Calendar.app",
        }

        status, body = _request(
            adapter,
            "POST",
            "/api/workspace/orientation",
            {"target_path": "/Users/test/ALL-is-One_Project"},
        )
        assert status == 200
        assert json.loads(body)["human_message"] == "Core response"
        assert gateway.requests[-1].skill_id == "workspace.project_orientation"
        assert gateway.requests[-1].skill_parameters == {"workspace": "/Users/test/ALL-is-One_Project"}

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/propose",
            {"action": "macos.finder.reveal", "unexpected": True},
        )
        assert status == 400
        assert "Unsupported action-review fields" in json.loads(body)["reason"]

    finally:
        adapter.stop()


def test_dashboard_alpha_exposes_token_protected_action_and_task_review() -> None:
    gateway = CapturingGateway()
    review = CapturingActionReview()
    token = "d" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=token)
    adapter.start(gateway, action_review=review)
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        status, _ = _request(adapter, "GET", "/api/dashboard/capability-graph")
        assert status == 403
        status, body = _request(adapter, "GET", "/api/dashboard/capability-graph", headers=headers)
        assert status == 200
        assert json.loads(body)["graph"]["schema_version"] == "capability_knowledge_graph_snapshot.v1"

        status, _ = _request(adapter, "GET", "/api/dashboard/capability-readiness")
        assert status == 403
        status, body = _request(adapter, "GET", "/api/dashboard/capability-readiness", headers=headers)
        assert status == 200
        assert json.loads(body)["readiness"]["schema"] == "operational_capability_readiness.v1"

        status, _ = _request(adapter, "GET", "/api/dashboard/actions/macos")
        assert status == 403
        status, body = _request(adapter, "GET", "/api/dashboard/actions/macos", headers=headers)
        assert status == 200
        assert json.loads(body)["actions"][0]["id"] == "macos.finder.reveal"

        status, body = _request(
            adapter, "POST", "/api/dashboard/actions/macos/propose",
            {"action": "macos.finder.reveal", "target_path": "/Users/test/notes.md"}, headers=headers,
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        status, body = _request(
            adapter, "POST", "/api/dashboard/actions/macos/approve",
            {"decision_id": proposal["decision_id"]}, headers=headers,
        )
        assert status == 200 and json.loads(body)["status"] == "executed"

        status, body = _request(
            adapter, "POST", "/api/dashboard/tasks/create",
            {"title": "Dashboard Alpha feladat", "steps": ["Ellenőrzés"]}, headers=headers,
        )
        task = json.loads(body)["task"]
        assert status == 200 and task["status"] == "planned"
        status, body = _request(
            adapter, "POST", "/api/dashboard/tasks/transition",
            {"task_id": task["task_id"], "status": "active"}, headers=headers,
        )
        assert status == 200 and json.loads(body)["task"]["status"] == "active"
        status, body = _request(adapter, "GET", "/api/dashboard/tasks", headers=headers)
        assert status == 200 and json.loads(body)["tasks"][0]["title"] == "Dashboard Alpha feladat"
    finally:
        adapter.stop()


def test_dashboard_alpha_exposes_token_protected_windows_action_review() -> None:
    gateway = CapturingGateway()
    review = CapturingWindowsActionReview()
    token = "w" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=token)
    adapter.start(gateway, windows_action_review=review)
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        status, _ = _request(adapter, "GET", "/api/dashboard/actions/windows")
        assert status == 403

        status, body = _request(
            adapter, "GET", "/api/dashboard/actions/windows", headers=headers
        )
        assert status == 200
        assert json.loads(body)["actions"][0]["id"] == "windows.explorer.reveal"

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/actions/windows/propose",
            {"action": "windows.explorer.reveal", "target_path": "C:\\Users\\test\\notes.md"},
            headers=headers,
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals == [
            {
                "action": "windows.explorer.reveal",
                "target_path": "C:\\Users\\test\\notes.md",
                "application_path": None,
            }
        ]

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/actions/windows/approve",
            {"decision_id": proposal["decision_id"]},
            headers=headers,
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.approvals == ["decision-1"]
    finally:
        adapter.stop()


def test_dashboard_alpha_exposes_token_protected_unsent_dictation_draft() -> None:
    gateway = CapturingGateway()
    review = CapturingDictationReview()
    token = "v" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=token)
    adapter.start(gateway, dictation_review=review)
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        status, _ = _request(adapter, "GET", "/api/dashboard/dictation")
        assert status == 403

        status, body = _request(
            adapter, "GET", "/api/dashboard/dictation", headers=headers
        )
        catalog = json.loads(body)
        assert status == 200
        assert catalog["automatic_send"] is False
        assert catalog["persistent_transcript"] is False

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/dictation/propose",
            {"locale": "hu_HU"},
            headers=headers,
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals == ["hu_HU"]

        status, body = _request(
            adapter,
            "POST",
            "/api/dashboard/dictation/approve",
            {"decision_id": proposal["decision_id"]},
            headers=headers,
        )
        result = json.loads(body)
        assert status == 200 and result["status"] == "executed"
        assert result["parameters"]["sent"] is False
        assert review.approvals == ["dictation-1"]
    finally:
        adapter.stop()


def test_dashboard_alpha_exposes_token_protected_voice_session_lifecycle() -> None:
    gateway = CapturingGateway()
    sessions = CapturingVoiceSessions()
    speech = CapturingSpeechReview()
    token = "q" * 32
    adapter = LocalWebUIAdapter(port=0, dashboard_token=token)
    adapter.start(gateway, voice_sessions=sessions, speech_review=speech)
    headers = {"X-ALL-is-One-Dashboard-Token": token}
    try:
        assert _request(adapter, "GET", "/api/dashboard/voice-session")[0] == 403
        assert _request(adapter, "GET", "/api/dashboard/speech")[0] == 403
        status, body = _request(adapter, "GET", "/api/dashboard/speech", headers=headers)
        assert status == 200 and json.loads(body)["default_voice"]["name"] == "Tünde (Premium)"
        status, body = _request(adapter, "GET", "/api/dashboard/voice-session", headers=headers)
        assert status == 200 and json.loads(body)["captures_audio"] is False
        status, body = _request(adapter, "POST", "/api/dashboard/voice-session/prepare", {"duration_seconds": 1800}, headers=headers)
        assert status == 200 and json.loads(body)["status"] == "prepared"
        status, body = _request(adapter, "POST", "/api/dashboard/voice-session/transition", {"session_id": "voice-1", "target": "active"}, headers=headers)
        assert status == 200 and json.loads(body)["status"] == "active"
        assert sessions.transitions == [("voice-1", "active")]
        assert _request(adapter, "POST", "/api/dashboard/voice-session/segments/drain", {"session_id": "voice-1"})[0] == 403
        status, body = _request(adapter, "POST", "/api/dashboard/voice-session/segments/drain", {"session_id": "voice-1"}, headers=headers)
        assert status == 200 and json.loads(body)["segments"][0]["text"] == "Szia"
        assert sessions.drains == ["voice-1"]
        assert _request(adapter, "POST", "/api/dashboard/speech/readback", {"text": "Válasz"})[0] == 403
        status, body = _request(adapter, "POST", "/api/dashboard/speech/readback", {"text": "Válasz", "voice_name": "Tünde (Premium)", "rate": 190, "pitch": 55, "volume": 70}, headers=headers)
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert speech.proposals == ["Válasz"]
        assert speech.readback_profiles == [("Tünde (Premium)", 190, 55, 70)]
        assert _request(adapter, "POST", "/api/dashboard/speech/readback/stop", {})[0] == 403
        status, body = _request(adapter, "POST", "/api/dashboard/speech/readback/stop", {}, headers=headers)
        assert status == 200 and json.loads(body)["status"] == "executed"
    finally:
        adapter.stop()


def test_local_web_ui_exposes_high_policy_shortcuts_as_a_separate_review_flow() -> None:
    gateway = CapturingGateway()
    review = CapturingShortcutsReview()
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(gateway, shortcuts_review=review)
    try:
        status, body = _request(adapter, "GET", "/api/actions/macos/shortcuts")
        catalog = json.loads(body)
        assert status == 200
        assert catalog["shortcuts"] == ["Safe Test"]
        assert catalog["policy_level"] == "high"

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/shortcuts/propose",
            {"shortcut_name": "Safe Test"},
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals == ["Safe Test"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/shortcuts/approve",
            {"decision_id": proposal["decision_id"]},
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.approvals == ["shortcut-decision-1"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/shortcuts/propose",
            {"shortcut_name": "Safe Test", "unexpected": True},
        )
        assert status == 400
        assert "Unsupported action-review fields" in json.loads(body)["reason"]
    finally:
        adapter.stop()


def test_local_web_ui_exposes_voice_preview_as_a_separate_review_flow() -> None:
    gateway = CapturingGateway()
    review = CapturingSpeechReview()
    adapter = LocalWebUIAdapter(port=0)
    adapter.start(gateway, speech_review=review)
    try:
        status, body = _request(adapter, "GET", "/api/actions/macos/speech")
        catalog = json.loads(body)
        assert status == 200
        assert catalog["voices"] == [{"name": "Tünde (Premium)", "locale": "hu_HU"}]
        assert catalog["default_voice"] == {"name": "Tünde (Premium)"}

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/propose",
            {"voice_name": "Tünde (Premium)"},
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals == ["Tünde (Premium)"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/approve",
            {"decision_id": proposal["decision_id"]},
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.approvals == ["speech-decision-1"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/propose",
            {"voice_name": "Tünde (Premium)", "unexpected": True},
        )
        assert status == 400
        assert "Unsupported action-review fields" in json.loads(body)["reason"]

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/readback/propose",
            {"text": "Látható válasz."},
        )
        proposal = json.loads(body)
        assert status == 200 and proposal["status"] == "proposed"
        assert review.proposals[-1] == "Látható válasz."

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/readback/approve",
            {"decision_id": proposal["decision_id"]},
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.approvals[-1] == "speech-readback-1"

        status, body = _request(
            adapter,
            "POST",
            "/api/actions/macos/speech/readback/auto",
            {"text": "Állandó felolvasás."},
        )
        assert status == 200 and json.loads(body)["status"] == "executed"
        assert review.proposals[-1] == "Állandó felolvasás."
    finally:
        adapter.stop()
