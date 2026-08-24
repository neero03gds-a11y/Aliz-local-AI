"""Loopback-only developer Web UI adapter for the User Interaction Contract.

The adapter deliberately owns presentation and HTTP parsing only.  Every
meaningful request is translated into ``UserInteractionRequest`` and handed to
the Core gateway, exactly like the local CLI adapter.
"""

from __future__ import annotations

from dataclasses import dataclass
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import secrets
from threading import RLock, Thread
from collections.abc import Callable
from typing import Any, Mapping
from urllib.parse import parse_qs, urlparse

from Core.ai_interaction import InteractionPurpose
from Core.task_service import TaskStatus
from Core.user_interaction import (
    UserInteractionKind,
    UserInteractionRequest,
    UserInteractionResponse,
    UserInteractionView,
)

from Interaction.local_cli import InteractionGateway
from Interaction.http_payload import (
    json_safe as _json_safe,
    optional_integer as _optional_integer,
    optional_string as _optional_string,
    optional_task_steps as _optional_task_steps,
    reject_unknown_fields,
    required_string as _required_string,
)
from Interaction.action_review import MacOSActionReviewService, WindowsActionReviewService
from Interaction.dictation_review import MacOSDictationReviewService
from Interaction.voice_session_gateway import VoiceSessionGateway
from Interaction.dashboard_alpha_gateway import (
    handle_dashboard_alpha_intent,
    handle_dashboard_control_confirmation,
    handle_dashboard_control_outcome,
    handle_dashboard_control_status,
)
from Interaction.dashboard_scene import describe_dashboard_scene
from Interaction.speech_review import MacOSSpeechReviewService
from Interaction.speech_input_review import MacOSSpeechInputReviewService
from Interaction.shortcuts_review import MacOSShortcutsReviewService
from Interaction.macos_control_surface import MacOSControlSurface
from Interaction.macos_productivity_review import MacOSProductivityReviewService


_LOOPBACK_HOST = "127.0.0.1"
_MAX_REQUEST_BYTES = 64 * 1024


@dataclass(frozen=True, slots=True)
class LocalWebServerInfo:
    """Non-sensitive connection information for a running local preview."""

    host: str
    port: int

    @property
    def url(self) -> str:
        return f"http://{self.host}:{self.port}/"


class LocalWebUIAdapter:
    """Expose the Core interaction contract on IPv4 loopback only.

    This is a developer reference adapter, not Remote Access: it does not bind
    to a LAN interface, enable CORS, add identity/session handling, or persist
    browser data.
    """

    def __init__(
        self,
        *,
        port: int = 8765,
        dashboard_token: str | None = None,
        dashboard_origin: str | None = None,
        runtime_shutdown: Callable[[], None] | None = None,
        runtime_status: Callable[[], Mapping[str, object]] | None = None,
    ) -> None:
        if not 0 <= port <= 65535:
            raise ValueError("Local Web UI port must be between 0 and 65535.")
        if dashboard_token is not None and not 32 <= len(dashboard_token) <= 256:
            raise ValueError("Dashboard token must contain 32 to 256 characters.")
        if dashboard_origin is not None:
            dashboard_origin = _validated_dashboard_origin(dashboard_origin)
        self._port = port
        self._dashboard_token = dashboard_token
        self._dashboard_origin = dashboard_origin
        self._runtime_shutdown = runtime_shutdown
        self._runtime_status = runtime_status
        self._server: ThreadingHTTPServer | None = None
        self._thread: Thread | None = None
        self._lock = RLock()

    @property
    def server_info(self) -> LocalWebServerInfo | None:
        with self._lock:
            if self._server is None:
                return None
            host, port = self._server.server_address[:2]
            return LocalWebServerInfo(str(host), int(port))

    def start(
        self,
        gateway: InteractionGateway,
        *,
        action_review: MacOSActionReviewService | None = None,
        windows_action_review: WindowsActionReviewService | None = None,
        speech_review: MacOSSpeechReviewService | None = None,
        speech_input_review: MacOSSpeechInputReviewService | None = None,
        dictation_review: MacOSDictationReviewService | None = None,
        voice_sessions: VoiceSessionGateway | None = None,
        shortcuts_review: MacOSShortcutsReviewService | None = None,
    ) -> LocalWebServerInfo:
        """Start one loopback server; repeated starts return its same address."""
        with self._lock:
            if self._server is not None:
                return self.server_info or LocalWebServerInfo(_LOOPBACK_HOST, self._port)
            server: ThreadingHTTPServer | None = None
            try:
                server = ThreadingHTTPServer(
                    (_LOOPBACK_HOST, self._port),
                    _handler_type(
                        gateway,
                        action_review,
                        windows_action_review,
                        speech_review,
                        speech_input_review,
                        dictation_review,
                        voice_sessions,
                        shortcuts_review,
                        self._dashboard_token,
                        self._dashboard_origin,
                        self._runtime_shutdown,
                        self._runtime_status,
                    ),
                )
                server.daemon_threads = True
                thread = Thread(
                    target=server.serve_forever,
                    name="all-is-one-local-web",
                    daemon=True,
                )
                self._server = server
                self._thread = thread
                thread.start()
            except Exception:
                self._server = None
                self._thread = None
                if server is not None:
                    server.server_close()
                raise
            return self.server_info or LocalWebServerInfo(_LOOPBACK_HOST, self._port)

    def stop(self) -> None:
        """Stop safely even when startup was incomplete or already stopped."""
        with self._lock:
            server, thread = self._server, self._thread
            self._server = None
            self._thread = None
        if server is None:
            return
        server.shutdown()
        server.server_close()
        if thread is not None:
            thread.join(timeout=2)


def _handler_type(
    gateway: InteractionGateway,
    action_review: MacOSActionReviewService | None,
    windows_action_review: WindowsActionReviewService | None,
    speech_review: MacOSSpeechReviewService | None,
    speech_input_review: MacOSSpeechInputReviewService | None,
    dictation_review: MacOSDictationReviewService | None,
    voice_sessions: VoiceSessionGateway | None,
    shortcuts_review: MacOSShortcutsReviewService | None,
    dashboard_token: str | None,
    dashboard_origin: str | None,
    runtime_shutdown: Callable[[], None] | None,
    runtime_status: Callable[[], Mapping[str, object]] | None,
) -> type[BaseHTTPRequestHandler]:
    class LocalWebRequestHandler(BaseHTTPRequestHandler):
        server_version = "ALL-is-One Local Web UI"
        sys_version = ""
        _request_body_read = False

        def do_GET(self) -> None:  # noqa: N802 - required stdlib handler name
            if not self._allowed_host():
                self._error(HTTPStatus.BAD_REQUEST, "Loopback host required.")
                return
            parsed = urlparse(self.path)
            if parsed.path == "/":
                self._send_html(_INDEX_HTML)
                return
            if parsed.path == "/api/status":
                try:
                    view = _view_from_query(parse_qs(parsed.query))
                except ValueError as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                    return
                self._send_response(gateway.handle_user_interaction(
                    UserInteractionRequest(UserInteractionKind.STATUS, view, source="local_web")
                ), view)
                return
            if parsed.path == "/api/providers":
                describe = getattr(gateway, "describe_ai_options", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "AI provider options are unavailable.")
                    return
                try:
                    options = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {"providers": _json_safe(options)})
                return
            if parsed.path == "/api/dashboard/providers":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                describe = getattr(gateway, "describe_ai_options", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "AI provider options are unavailable.")
                    return
                try:
                    options = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {"providers": _json_safe(options)})
                return
            if parsed.path == "/api/dashboard/snapshot":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                describe = getattr(gateway, "describe_dashboard", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Dashboard state is unavailable.")
                    return
                try:
                    snapshot = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {
                    "status": "success",
                    "dashboard": _json_safe(snapshot),
                })
                return
            if parsed.path == "/api/dashboard/runtime/status":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if runtime_status is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Alpha runtime status is unavailable.")
                    return
                self._send_json(
                    HTTPStatus.OK,
                    {"status": "success", "runtime": _json_safe(runtime_status())},
                )
                return
            if parsed.path == "/api/dashboard/capability-graph":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                describe = getattr(gateway, "describe_capability_knowledge_graph", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Capability graph state is unavailable.")
                    return
                try:
                    snapshot = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {
                    "status": "success",
                    "graph": _json_safe(snapshot),
                })
                return
            if parsed.path == "/api/dashboard/capability-readiness":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                describe = getattr(gateway, "describe_operational_capability_readiness", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Operational capability readiness is unavailable.")
                    return
                try:
                    snapshot = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {
                    "status": "success",
                    "readiness": _json_safe(snapshot),
                })
                return
            if parsed.path == "/api/dashboard/actions/macos":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    self._send_json(HTTPStatus.OK, {"status": "success", **_json_safe(action_review.catalog(gateway))})
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/dashboard/macos/control-surface":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    surface = MacOSControlSurface().describe(gateway)
                    self._send_json(HTTPStatus.OK, {"status": "success", "surface": _json_safe(surface)})
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/dashboard/macos/productivity":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                service = MacOSProductivityReviewService()
                self._send_json(HTTPStatus.OK, {
                    "status": "success", **_json_safe(service.catalog(gateway))
                })
                return
            if parsed.path == "/api/dashboard/actions/windows":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if windows_action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Windows Action Review is unavailable.")
                    return
                self._send_json(HTTPStatus.OK, {"status": "success", **_json_safe(windows_action_review.catalog(gateway))})
                return
            if parsed.path == "/api/dashboard/actions/linux":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "schema": "dashboard_action_review_availability.v1",
                        "status": "unavailable",
                        "platform": "linux",
                        "reason": "linux_dashboard_action_review_not_integrated",
                        "execution_enabled": False,
                        "authority": "common_core_review_required",
                    },
                )
                return
            if parsed.path == "/api/dashboard/dictation":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if dictation_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS dictation is unavailable.")
                    return
                self._send_json(
                    HTTPStatus.OK,
                    {"status": "success", **_json_safe(dictation_review.catalog(gateway))},
                )
                return
            if parsed.path == "/api/dashboard/voice-session":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if voice_sessions is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Voice session lifecycle is unavailable.")
                    return
                self._send_json(HTTPStatus.OK, _json_safe(voice_sessions.status()))
                return
            if parsed.path == "/api/dashboard/speech":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS speech output is unavailable.")
                    return
                self._send_json(HTTPStatus.OK, {"status": "success", **_json_safe(speech_review.catalog(gateway))})
                return
            if parsed.path == "/api/dashboard/tasks":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    describe = getattr(gateway, "describe_tasks", None)
                    if not callable(describe):
                        raise RuntimeError("Local task state is unavailable.")
                    self._send_json(HTTPStatus.OK, {"status": "success", "tasks": _json_safe(describe())})
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/session":
                session = getattr(gateway, "session_safety", None)
                if session is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Session safety is unavailable.")
                    return
                snapshot = session.snapshot
                self._send_json(HTTPStatus.OK, {
                    "status": "success",
                    "state": snapshot.state.value,
                    "reason": snapshot.reason,
                    "human_message": _session_human_message(snapshot.state.value),
                })
                return
            if parsed.path == "/api/dashboard":
                describe = getattr(gateway, "describe_dashboard", None)
                if not callable(describe):
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Dashboard state is unavailable.")
                    return
                try:
                    snapshot = describe()
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                    return
                self._send_json(HTTPStatus.OK, {
                    "status": "success",
                    "dashboard": _json_safe(snapshot),
                    "scene": _json_safe(describe_dashboard_scene(snapshot)),
                })
                return
            if parsed.path == "/api/actions/macos":
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    self._send_json(HTTPStatus.OK, {"status": "success", **_json_safe(action_review.catalog(gateway))})
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/actions/macos/shortcuts":
                if shortcuts_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Shortcuts Review is unavailable.")
                    return
                try:
                    self._send_json(
                        HTTPStatus.OK,
                        {"status": "success", **_json_safe(shortcuts_review.catalog(gateway))},
                    )
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/actions/macos/speech":
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Preview is unavailable.")
                    return
                try:
                    self._send_json(
                        HTTPStatus.OK,
                        {"status": "success", **_json_safe(speech_review.catalog(gateway))},
                    )
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if parsed.path == "/api/actions/macos/speech-input":
                if speech_input_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Input Review is unavailable.")
                    return
                self._send_json(HTTPStatus.OK, {"status": "success", **_json_safe(speech_input_review.catalog(gateway))})
                return
            if parsed.path == "/api/tasks":
                try:
                    describe = getattr(gateway, "describe_tasks", None)
                    if not callable(describe):
                        raise RuntimeError("Local task state is unavailable.")
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "tasks": _json_safe(describe()),
                    })
                except RuntimeError as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            self._error(HTTPStatus.NOT_FOUND, "Route not found.")

        def do_POST(self) -> None:  # noqa: N802 - required stdlib handler name
            if not self._allowed_host():
                self._error(HTTPStatus.BAD_REQUEST, "Loopback host required.")
                return
            path = urlparse(self.path).path
            if path == "/api/dashboard/runtime/shutdown":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if runtime_shutdown is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Alpha runtime shutdown is unavailable.")
                    return
                self._send_json(HTTPStatus.ACCEPTED, {
                    "status": "accepted",
                    "human_message": "Az ALL-is-One szabályos leállítása elindult.",
                })
                Thread(target=runtime_shutdown, name="all-is-one-runtime-shutdown", daemon=True).start()
                return
            if path == "/api/dashboard/intent":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    result = handle_dashboard_alpha_intent(gateway, self._read_json())
                    self._send_json(HTTPStatus.OK, _json_safe(result))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/dashboard/control/outcome":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    result = handle_dashboard_control_outcome(self._read_json())
                    self._send_json(HTTPStatus.OK, _json_safe(result))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/dashboard/control/confirm":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    result = handle_dashboard_control_confirmation(self._read_json())
                    self._send_json(HTTPStatus.OK, _json_safe(result))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/dashboard/control/status":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    result = handle_dashboard_control_status(self._read_json())
                    self._send_json(HTTPStatus.OK, _json_safe(result))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/dashboard/session/restrict", "/api/dashboard/session/resume"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    operation = "restrict_local_session" if path.endswith("restrict") else "resume_local_session"
                    getattr(gateway, operation)("dashboard_alpha")
                    snapshot = gateway.session_safety.snapshot
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "state": snapshot.state.value,
                        "human_message": _session_human_message(snapshot.state.value),
                    })
                except (AttributeError, RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if path in {"/api/dashboard/actions/macos/propose", "/api/dashboard/actions/macos/approve"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {
                            "action", "target_path", "application_path",
                            "target_x", "target_y", "target_width", "target_height",
                            "trash_path", "restore_path", "source_path", "text",
                            "selection_kind", "allows_multiple", "maximum_results",
                        })
                        bounds_fields = ("target_x", "target_y", "target_width", "target_height")
                        supplied_bounds = tuple(payload.get(field) for field in bounds_fields)
                        if any(value is not None for value in supplied_bounds) and not all(
                            isinstance(value, (int, float)) and not isinstance(value, bool)
                            for value in supplied_bounds
                        ):
                            raise ValueError("Az ablak célgeometriájához négy számérték szükséges.")
                        proposal_arguments: dict[str, object] = {
                            "action": _required_string(payload, "action"),
                            "target_path": _optional_string(payload, "target_path"),
                            "application_path": _optional_string(payload, "application_path"),
                        }
                        for optional_path in ("trash_path", "restore_path", "source_path"):
                            value = _optional_string(payload, optional_path)
                            if value is not None:
                                proposal_arguments[optional_path] = value
                        if "text" in payload:
                            if not isinstance(payload["text"], str):
                                raise ValueError("A szövegfájl tartalma csak szöveg lehet.")
                            proposal_arguments["text"] = payload["text"]
                        selection_kind = _optional_string(payload, "selection_kind")
                        if selection_kind is not None:
                            proposal_arguments["selection_kind"] = selection_kind
                        if "allows_multiple" in payload:
                            if not isinstance(payload["allows_multiple"], bool):
                                raise ValueError("A többszörös kiválasztás jelölése csak logikai érték lehet.")
                            proposal_arguments["allows_multiple"] = payload["allows_multiple"]
                        if "maximum_results" in payload:
                            if not isinstance(payload["maximum_results"], int) or isinstance(
                                payload["maximum_results"], bool
                            ):
                                raise ValueError("A kiválasztási eredménykorlát csak egész szám lehet.")
                            proposal_arguments["maximum_results"] = payload["maximum_results"]
                        if all(value is not None for value in supplied_bounds):
                            proposal_arguments["target_bounds"] = tuple(
                                float(value) for value in supplied_bounds
                            )
                        response = action_review.propose(gateway, **proposal_arguments)
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = action_review.approve_and_execute(gateway, _required_string(payload, "decision_id"))
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {
                "/api/dashboard/macos/productivity/propose",
                "/api/dashboard/macos/productivity/approve",
            }:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    payload = self._read_json()
                    service = MacOSProductivityReviewService()
                    if path.endswith("propose"):
                        _only_fields(payload, {
                            "action", "text", "start_at", "end_at", "maximum_results", "event",
                        })
                        event = payload.get("event")
                        if event is not None and not isinstance(event, Mapping):
                            raise ValueError("A naptáresemény objektum formátumú kell legyen.")
                        maximum = payload.get("maximum_results", 25)
                        if not isinstance(maximum, int) or isinstance(maximum, bool):
                            raise ValueError("A naptári találatszám egész szám kell legyen.")
                        response = service.propose(
                            gateway,
                            action=_required_string(payload, "action"),
                            text=_optional_string(payload, "text"),
                            start_at=_optional_string(payload, "start_at"),
                            end_at=_optional_string(payload, "end_at"),
                            maximum_results=maximum,
                            event=event,
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = service.approve_and_execute(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/dashboard/actions/windows/propose", "/api/dashboard/actions/windows/approve"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if windows_action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Windows Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"action", "target_path", "application_path"})
                        response = windows_action_review.propose(
                            gateway, action=_required_string(payload, "action"),
                            target_path=_optional_string(payload, "target_path"),
                            application_path=_optional_string(payload, "application_path"),
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = windows_action_review.approve_and_execute(gateway, _required_string(payload, "decision_id"))
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/dashboard/actions/linux/propose", "/api/dashboard/actions/linux/approve"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                self._send_json(
                    HTTPStatus.SERVICE_UNAVAILABLE,
                    {
                        "schema": "dashboard_action_review_outcome.v1",
                        "status": "not_executable",
                        "platform": "linux",
                        "reason": "linux_dashboard_action_review_not_integrated",
                        "execution_started": False,
                    },
                )
                return
            if path in {"/api/dashboard/dictation/propose", "/api/dashboard/dictation/approve"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if dictation_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS dictation is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"locale"})
                        response = dictation_review.propose(
                            gateway, locale=_required_string(payload, "locale")
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = dictation_review.approve_and_transcribe(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {
                "/api/dashboard/voice-session/prepare",
                "/api/dashboard/voice-session/transition",
                "/api/dashboard/voice-session/segments/drain",
            }:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if voice_sessions is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "Voice session lifecycle is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("prepare"):
                        _only_fields(payload, {"duration_seconds"})
                        duration = payload.get("duration_seconds")
                        if not isinstance(duration, int) or isinstance(duration, bool):
                            raise ValueError("A duration_seconds egész szám legyen.")
                        response = voice_sessions.prepare(gateway, duration_seconds=duration)
                    elif path.endswith("transition"):
                        _only_fields(payload, {"session_id", "target"})
                        response = voice_sessions.transition(
                            gateway,
                            session_id=_required_string(payload, "session_id"),
                            target=_required_string(payload, "target"),
                        )
                    else:
                        _only_fields(payload, {"session_id"})
                        response = voice_sessions.drain_segments(
                            gateway, session_id=_required_string(payload, "session_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/dashboard/speech/readback":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS speech output is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"text", "voice_name", "rate", "pitch", "volume"})
                    response = speech_review.readback_with_persistent_local_approval(
                        gateway,
                        text=_required_string(payload, "text"),
                        voice_name=_optional_string(payload, "voice_name"),
                        rate=_optional_integer(payload, "rate", default=175),
                        pitch=_optional_integer(payload, "pitch", default=50),
                        volume=_optional_integer(payload, "volume", default=80),
                    )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/dashboard/speech/readback/stop":
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS speech output is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, set())
                    response = speech_review.stop_readback()
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/dashboard/tasks/create", "/api/dashboard/tasks/transition"}:
                if not self._dashboard_authorized():
                    self._error(HTTPStatus.FORBIDDEN, "Dashboard Alpha session token required.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("create"):
                        _only_fields(payload, {"title", "steps"})
                        steps_value = payload.get("steps", [])
                        if not isinstance(steps_value, list) or not all(isinstance(step, str) for step in steps_value):
                            raise ValueError("steps must be a list of strings.")
                        task = gateway.create_task(_required_string(payload, "title"), source="dashboard_alpha", steps=tuple(steps_value))
                    else:
                        _only_fields(payload, {"task_id", "status"})
                        task = gateway.transition_task(
                            _required_string(payload, "task_id"),
                            TaskStatus(_required_string(payload, "status")),
                        )
                    self._send_json(HTTPStatus.OK, {"status": "success", "task": _json_safe(task.describe())})
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/session/restrict", "/api/session/resume"}:
                try:
                    operation = "restrict_local_session" if path.endswith("restrict") else "resume_local_session"
                    getattr(gateway, operation)("local_web")
                    snapshot = gateway.session_safety.snapshot
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "state": snapshot.state.value,
                        "reason": snapshot.reason,
                        "human_message": _session_human_message(snapshot.state.value),
                    })
                except (AttributeError, RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, str(error))
                return
            if path in {"/api/actions/macos/propose", "/api/actions/macos/approve"}:
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"action", "target_path", "application_path"})
                        response = action_review.propose(
                            gateway,
                            action=_required_string(payload, "action"),
                            target_path=_optional_string(payload, "target_path"),
                            application_path=_optional_string(payload, "application_path"),
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = action_review.approve_and_execute(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {
                "/api/actions/macos/shortcuts/propose",
                "/api/actions/macos/shortcuts/approve",
            }:
                if shortcuts_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Shortcuts Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"shortcut_name"})
                        response = shortcuts_review.propose(
                            gateway, shortcut_name=_required_string(payload, "shortcut_name")
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = shortcuts_review.approve_and_execute(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/actions/macos/speech/propose", "/api/actions/macos/speech/approve"}:
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Preview is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"voice_name"})
                        response = speech_review.propose(
                            gateway, voice_name=_required_string(payload, "voice_name")
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = speech_review.approve_and_execute(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {"/api/actions/macos/speech-input/propose", "/api/actions/macos/speech-input/approve"}:
                if speech_input_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Input Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"locale"})
                        response = speech_input_review.propose(gateway, locale=_required_string(payload, "locale"))
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = speech_input_review.approve_and_execute(gateway, _required_string(payload, "decision_id"))
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path in {
                "/api/actions/macos/speech/readback/propose",
                "/api/actions/macos/speech/readback/approve",
            }:
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Preview is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    if path.endswith("propose"):
                        _only_fields(payload, {"text"})
                        response = speech_review.propose_readback(
                            gateway, text=_required_string(payload, "text")
                        )
                    else:
                        _only_fields(payload, {"decision_id"})
                        response = speech_review.approve_and_execute(
                            gateway, _required_string(payload, "decision_id")
                        )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/actions/macos/speech/readback/auto":
                if speech_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Speech Preview is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"text"})
                    response = speech_review.readback_with_persistent_local_approval(
                        gateway, text=_required_string(payload, "text")
                    )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/actions/macos/reveal-candidate":
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"target_path"})
                    response = action_review.reveal_selected_candidate(
                        gateway, _required_string(payload, "target_path")
                    )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/actions/macos/open-candidate":
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"target_path", "application_path"})
                    response = action_review.open_selected_candidate_in_application(
                        gateway,
                        _required_string(payload, "target_path"),
                        _required_string(payload, "application_path"),
                    )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/actions/macos/open-application":
                if action_review is None:
                    self._error(HTTPStatus.SERVICE_UNAVAILABLE, "macOS Action Review is unavailable.")
                    return
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"application_path"})
                    response = action_review.open_selected_application(
                        gateway, _required_string(payload, "application_path")
                    )
                    self._send_json(HTTPStatus.OK, _json_safe(response.as_dict()))
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/workspace/orientation":
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"target_path"})
                    request = UserInteractionRequest(
                        UserInteractionKind.SKILL,
                        UserInteractionView.HUMAN,
                        skill_id="workspace.project_orientation",
                        skill_parameters={"workspace": _required_string(payload, "target_path")},
                        source="local_web",
                    )
                    self._send_response(gateway.handle_user_interaction(request), request.view)
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/context/workspace/prepare":
                try:
                    payload = self._read_json()
                    _only_fields(payload, {"workspace", "provider_id", "model"})
                    prepare = getattr(gateway, "prepare_workspace_context_review", None)
                    if not callable(prepare):
                        raise RuntimeError("Workspace Context Review is unavailable.")
                    review = prepare(
                        _required_string(payload, "workspace"),
                        provider_id=_required_string(payload, "provider_id"),
                        model=_required_string(payload, "model"),
                    )
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "status": "success",
                            "human_message": "A Workspace Context Pack elkészült. Ellenőrizd a tényeket, majd csak ugyanennek a providernek és modellnek küldd el.",
                            "review": _json_safe(review.display()),
                            "diagnostic": _json_safe(review.diagnostic()),
                        },
                    )
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/tasks":
                try:
                    payload = self._read_json()
                    _only_task_fields(payload, {"title", "steps"})
                    create = getattr(gateway, "create_task", None)
                    if not callable(create):
                        raise RuntimeError("Local task state is unavailable.")
                    task = create(
                        _required_string(payload, "title"),
                        source="local_web",
                        steps=_optional_task_steps(payload),
                    )
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "human_message": "A helyi feladat elkészült. Még nem indít műveletet.",
                        "task": _json_safe(task.describe()),
                    })
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/tasks/transition":
                try:
                    payload = self._read_json()
                    _only_task_fields(payload, {"task_id", "status"})
                    transition = getattr(gateway, "transition_task", None)
                    if not callable(transition):
                        raise RuntimeError("Local task state is unavailable.")
                    task = transition(
                        _required_string(payload, "task_id"),
                        TaskStatus(_required_string(payload, "status")),
                    )
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "human_message": _task_transition_message(task.status),
                        "task": _json_safe(task.describe()),
                    })
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path == "/api/tasks/delete":
                try:
                    payload = self._read_json()
                    _only_task_fields(payload, {"task_id"})
                    delete = getattr(gateway, "delete_task", None)
                    if not callable(delete):
                        raise RuntimeError("Local task state is unavailable.")
                    task = delete(_required_string(payload, "task_id"))
                    self._send_json(HTTPStatus.OK, {
                        "status": "success",
                        "human_message": "A helyi feladatot végleg töröltük a Core feladatlistájából.",
                        "task": _json_safe(task.describe()),
                    })
                except (RuntimeError, ValueError) as error:
                    self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            if path != "/api/interaction":
                self._error(HTTPStatus.NOT_FOUND, "Route not found.")
                return
            try:
                request = _request_from_json(self._read_json())
            except ValueError as error:
                self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            try:
                self._send_response(gateway.handle_user_interaction(request), request.view)
            except Exception as error:
                self._error(HTTPStatus.INTERNAL_SERVER_ERROR, f"Local interaction failed: {error}")

        def log_message(self, _format: str, *_args: object) -> None:
            """Do not leak request text into a developer terminal by default."""

        def _allowed_host(self) -> bool:
            host = self.headers.get("Host", "").split(":", 1)[0].lower()
            return host in {_LOOPBACK_HOST, "localhost"}

        def _dashboard_authorized(self) -> bool:
            supplied_token = self.headers.get("X-ALL-is-One-Dashboard-Token", "")
            if dashboard_token is None or not secrets.compare_digest(
                supplied_token, dashboard_token
            ):
                return False
            supplied_origin = self.headers.get("Origin")
            if supplied_origin is None:
                # Native clients do not send Origin; possession of the private,
                # process-scoped token remains the authorization boundary.
                return True
            return dashboard_origin is not None and secrets.compare_digest(
                supplied_origin, dashboard_origin
            )

        def _read_json(self) -> Mapping[str, Any]:
            if self.headers.get_content_type() != "application/json":
                raise ValueError("Content-Type must be application/json.")
            try:
                length = int(self.headers.get("Content-Length", ""))
            except ValueError as error:
                raise ValueError("A valid Content-Length is required.") from error
            if not 0 <= length <= _MAX_REQUEST_BYTES:
                raise ValueError("Request body is too large.")
            try:
                body = self.rfile.read(length)
                self._request_body_read = True
                value = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise ValueError("Request body must contain UTF-8 JSON.") from error
            if not isinstance(value, dict):
                raise ValueError("Request JSON must be an object.")
            return value

        def _send_response(self, response: UserInteractionResponse, view: UserInteractionView) -> None:
            payload: dict[str, object] = {
                "request_id": response.request_id,
                "kind": response.kind.value,
                "status": response.status.value,
                "human_message": response.human_message,
                "reason": response.reason,
                "choices": _json_safe(response.choices),
            }
            if view is UserInteractionView.DIAGNOSTIC:
                payload["diagnostic"] = _json_safe(response.diagnostic)
            self._send_json(HTTPStatus.OK, payload)

        def _error(self, status: HTTPStatus, message: str) -> None:
            self._discard_unread_request_body()
            self._send_json(status, {"status": "failed", "reason": message})

        def _discard_unread_request_body(self) -> None:
            """Consume a bounded rejected POST body before closing the connection.

            Leaving request bytes unread makes Windows reset the loopback TCP
            connection instead of delivering the intended HTTP error response.
            """
            if self._request_body_read:
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                return
            if 0 <= length <= _MAX_REQUEST_BYTES:
                self.rfile.read(length)
                self._request_body_read = True

        def _send_json(self, status: HTTPStatus, payload: Mapping[str, object]) -> None:
            self._discard_unread_request_body()
            body = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _send_html(self, html: str) -> None:
            body = html.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

    return LocalWebRequestHandler


def _validated_dashboard_origin(value: str) -> str:
    """Accept one exact HTTP loopback origin without paths or credentials."""
    parsed = urlparse(value)
    try:
        port = parsed.port
    except ValueError as error:
        raise ValueError("Dashboard origin must be an exact loopback HTTP origin.") from error
    if (
        parsed.scheme != "http"
        or parsed.hostname != _LOOPBACK_HOST
        or port is None
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path not in {"", "/"}
        or parsed.params
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("Dashboard origin must be an exact loopback HTTP origin.")
    return f"http://{_LOOPBACK_HOST}:{port}"


def _view_from_query(query: Mapping[str, list[str]]) -> UserInteractionView:
    raw_view = query.get("view", [UserInteractionView.HUMAN.value])[0]
    try:
        return UserInteractionView(raw_view)
    except ValueError as error:
        raise ValueError("view must be human or diagnostic.") from error


def _request_from_json(payload: Mapping[str, Any]) -> UserInteractionRequest:
    allowed = {
        "kind", "view", "skill_id", "skill_parameters", "provider_id", "model", "user_text",
        "purpose", "approve_remote_transmission", "task_context_review_id", "conversation_id",
    }
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unsupported request fields: {', '.join(sorted(unknown))}.")
    try:
        kind = UserInteractionKind(_required_string(payload, "kind"))
        view = UserInteractionView(_optional_string(payload, "view") or UserInteractionView.HUMAN.value)
        purpose = InteractionPurpose(_optional_string(payload, "purpose") or InteractionPurpose.CHAT.value)
    except ValueError as error:
        raise ValueError("Invalid interaction kind, view, or purpose.") from error
    parameters = payload.get("skill_parameters", {})
    if not isinstance(parameters, dict) or any(not isinstance(key, str) or not isinstance(value, str) for key, value in parameters.items()):
        raise ValueError("skill_parameters must be a string-to-string object.")
    approved = payload.get("approve_remote_transmission", False)
    if not isinstance(approved, bool):
        raise ValueError("approve_remote_transmission must be true or false.")
    try:
        return UserInteractionRequest(
            kind,
            view,
            skill_id=_optional_string(payload, "skill_id"),
            skill_parameters=parameters,
            provider_id=_optional_string(payload, "provider_id"),
            model=_optional_string(payload, "model"),
            user_text=_optional_string(payload, "user_text"),
            purpose=purpose,
            approve_remote_transmission=approved,
            task_context_review_id=_optional_string(payload, "task_context_review_id"),
            source="local_web",
            conversation_id=_optional_string(payload, "conversation_id"),
        )
    except ValueError as error:
        raise ValueError(str(error)) from error


def _only_fields(payload: Mapping[str, Any], allowed: set[str]) -> None:
    reject_unknown_fields(payload, allowed, context="action-review")


def _only_task_fields(payload: Mapping[str, Any], allowed: set[str]) -> None:
    reject_unknown_fields(payload, allowed, context="task")


def _session_human_message(state: str) -> str:
    messages = {
        "active": "Az ALL-is-One helyi munkamenete aktív.",
        "restricted": "Az ALL-is-One helyi munkamenete szünetel. A Mac nem lett zárolva.",
        "unknown": "Az ALL-is-One helyi munkamenetének biztonsági állapota még nem ismert.",
    }
    return messages.get(state, "Az ALL-is-One helyi munkamenetének állapota megváltozott.")


def _task_transition_message(status: TaskStatus) -> str:
    messages = {
        TaskStatus.PLANNED: "A helyi feladat tervezett állapotban van.",
        TaskStatus.ACTIVE: "A helyi feladat aktív. Ez önmagában nem hajt végre műveletet.",
        TaskStatus.COMPLETED: "A helyi feladat készre lett jelölve.",
        TaskStatus.CANCELLED: "A helyi feladat törölve lett.",
    }
    return messages[status]


_INDEX_HTML = """<!doctype html>
<html lang=\"hu\"><meta charset=\"utf-8\"><title>ALL-is-One Local Web UI</title>
<style>body{font:17px system-ui;margin:2rem auto;max-width:48rem;padding:0 1rem;color:#18212b}button,textarea,select,input{font:inherit;padding:.6rem}button{cursor:pointer}button:disabled,textarea:disabled,select:disabled,input:disabled{cursor:not-allowed;opacity:.55}textarea,select,input{width:100%;box-sizing:border-box;margin:.35rem 0}.actions{display:flex;gap:.5rem;flex-wrap:wrap}.chat,.action-review{margin:1rem 0;border:1px solid #d7dde5;border-radius:12px;padding:1rem;background:#fff}.action-review{background:#f8fbff}.context-review{margin:1rem 0;padding:.8rem;border:1px solid #d7dde5;border-radius:8px;background:#f8fbff}.context-review legend{font-weight:600}.context-facts{margin:.5rem 0;padding-left:1.3rem}.message{white-space:pre-wrap;padding:.75rem 1rem;border-radius:12px;margin:.5rem 0}.system{background:#edf3fa}.user{background:#e5f5ec;margin-left:2rem}.answer{background:#f1f3f5;margin-right:2rem}.meta{font-size:.85rem;color:#536273}.session{padding:.65rem .85rem;border-radius:8px;background:#edf3fa}.session.restricted{background:#fff1f1;color:#7a2020;font-weight:600}.hidden{display:none}details{margin-top:1rem}pre{overflow:auto;white-space:pre-wrap;background:#18212b;color:#eaf0f6;padding:1rem;border-radius:8px}</style>
<h1>ALL-is-One</h1><p class=\"meta\">Helyi fejlesztői előnézet. A rendszer ezen a Macen fut; távoli AI-kéréshez külön jóváhagyás szükséges.</p>
<div class=\"actions\"><button id=\"status\">Rendszerállapot</button><button id=\"capabilities\">Képességeim</button><button id=\"restrict\">ALL-is-One szüneteltetése</button><button id=\"resume\">Folytatás</button><label class=\"meta\"><input id=\"diagnostic\" type=\"checkbox\"> Fejlesztői részletek</label></div>
<p id=\"session-state\" class=\"session\" role=\"status\">Helyi munkamenet állapota: ellenőrzés alatt…</p>
<section class=\"action-review\"><h2>macOS-művelet</h2><p class=\"meta\">A rendszer előbb pontos javaslatot készít. Jóváhagyás nélkül nem nyit meg semmit.</p><p id=\"owner-context\" class=\"meta\">Helyi tulajdonosi kontextus: ellenőrzés alatt…</p><label>Művelet<select id=\"action-kind\"></select></label><label id=\"target-row\">Cél teljes útvonala<input id=\"action-target\" placeholder=\"Például: /Users/.../Dokumentum.pdf\"></label><label id=\"application-row\" class=\"hidden\">Felismert alkalmazás<select id=\"action-application\"></select></label><div class=\"actions\"><button id=\"prepare-action\" type=\"button\">Művelet áttekintése</button><button id=\"approve-action\" type=\"button\" disabled>Jóváhagyás és végrehajtás</button></div><p id=\"action-state\" class=\"meta\">Nincs előkészített művelet.</p></section>
<section class=\"action-review\"><h2>Helyi feladatok</h2><p class=\"meta\">A feladat csak a mostani Core-életciklusban látható. Nem utasít programot, nem indít AI-kérést és nem fut a háttérben.</p><label>Rövid feladatcím<input id=\"task-title\" maxlength=\"300\" placeholder=\"Például: Ellenőrizd a mai projekttervet\"></label><label>Opcionális tervlépések — soronként egy<textarea id=\"task-steps\" placeholder=\"Például:\nProjekt állapotának áttekintése\nNyitott kérdések összegyűjtése\"></textarea></label><div class=\"actions\"><button id=\"create-task\" type=\"button\">Feladat létrehozása</button><button id=\"refresh-tasks\" type=\"button\">Feladatlista frissítése</button></div><div id=\"task-state\" class=\"meta\">A feladatlista betöltése folyamatban…</div><div id=\"task-list\"></div></section>
<section class=\"chat\"><div id=\"conversation\" aria-live=\"polite\"><div class=\"message system\">Szia! ALL-is-One vagyok. Kérdezhetsz, vagy használhatod a rendszerállapot és képességek gombokat.</div></div><form id=\"message-form\"><label>Üzenet<textarea id=\"message\" required placeholder=\"Írd ide, miben segíthetek…\"></textarea></label><label>Alapértelmezett nyelvi szolgáltató<select id=\"provider\"></select></label><label>Alapértelmezett modell<select id=\"model\"></select></label><p id=\"provider-preference\" class=\"meta\">A választás csak ebben a böngészőben marad meg.</p><fieldset class=\"context-review\"><legend>Opcionális Workspace Context Pack</legend><p class=\"meta\">A Core csak ellenőrzött, összesített munkaterületi tényeket készít elő. Az előkészítés nem küld adatot; a csomag azonos providerhez és modellhez, egyszer használható.</p><label>Projektmappa teljes útvonala<input id=\"context-workspace\" placeholder=\"Például: /Users/.../ALL-is-One_Project\"></label><div class=\"actions\"><button id=\"prepare-context\" type=\"button\">Context Pack előkészítése</button><button id=\"clear-context\" type=\"button\" disabled>Context Pack eltávolítása</button></div><div id=\"context-state\" class=\"meta\">Nincs előkészített Context Pack.</div></fieldset><label id=\"remote-row\" class=\"hidden\"><input id=\"remote\" type=\"checkbox\"> <span id=\"remote-text\">Jóváhagyom, hogy ezt az üzenetet a kiválasztott távoli AI-szolgáltató megkapja.</span></label><button id=\"send\" type=\"submit\">Üzenet küldése</button></form><details id=\"diagnostic-panel\" class=\"hidden\"><summary>Fejlesztői részletek</summary><pre id=\"result\"></pre></details></section>
<script>
const conversation=document.querySelector('#conversation'), diagnostic=()=>document.querySelector('#diagnostic').checked, provider=document.querySelector('#provider'), model=document.querySelector('#model'), remoteRow=document.querySelector('#remote-row'), remote=document.querySelector('#remote'), remoteText=document.querySelector('#remote-text'), panel=document.querySelector('#diagnostic-panel'), result=document.querySelector('#result'), message=document.querySelector('#message'), send=document.querySelector('#send'), sessionState=document.querySelector('#session-state'), restrict=document.querySelector('#restrict'), resume=document.querySelector('#resume'), actionKind=document.querySelector('#action-kind'), actionTarget=document.querySelector('#action-target'), actionApplication=document.querySelector('#action-application'), targetRow=document.querySelector('#target-row'), applicationRow=document.querySelector('#application-row'), ownerContext=document.querySelector('#owner-context'), prepareAction=document.querySelector('#prepare-action'), approveAction=document.querySelector('#approve-action'), actionState=document.querySelector('#action-state'), providerPreference=document.querySelector('#provider-preference'), contextWorkspace=document.querySelector('#context-workspace'), prepareContext=document.querySelector('#prepare-context'), clearContext=document.querySelector('#clear-context'), contextState=document.querySelector('#context-state'), taskTitle=document.querySelector('#task-title'), taskSteps=document.querySelector('#task-steps'), createTask=document.querySelector('#create-task'), refreshTasks=document.querySelector('#refresh-tasks'), taskState=document.querySelector('#task-state'), taskList=document.querySelector('#task-list');const conversationId=crypto.randomUUID(),providerPreferenceKey='all-is-one.local-web.provider-preference.v1';let options=[],localSession='unknown',reviewedDecision=null,reviewedContext=null;
function add(text,kind){const item=document.createElement('div');item.className='message '+kind;item.textContent=text;conversation.append(item);item.scrollIntoView({block:'end'});return item}
function addReadbackControl(messageItem,text){const actions=document.createElement('div');actions.className='actions';const prepare=document.createElement('button');prepare.type='button';prepare.textContent='Válasz felolvasása';const state=document.createElement('span');state.className='meta';actions.append(prepare,state);messageItem.append(actions);prepare.onclick=async()=>{if(localSession==='restricted'){state.textContent='A szüneteltetett munkamenetben felolvasás sem indítható.';return}prepare.disabled=true;try{const response=await fetch('/api/actions/macos/speech/readback/propose',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:text})}),body=await response.json();state.textContent=body.human_message||body.reason||'A felolvasás nem készíthető elő.';if(body.status==='proposed'&&body.decision_id){const approve=document.createElement('button');approve.type='button';approve.textContent='Felolvasás jóváhagyása';approve.onclick=async()=>{approve.disabled=true;try{const approved=await fetch('/api/actions/macos/speech/readback/approve',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({decision_id:body.decision_id})}),result=await approved.json();state.textContent=result.human_message||result.reason||'A felolvasás nem sikerült.'}catch(_error){state.textContent='A felolvasás jóváhagyása nem sikerült.'}};actions.append(approve)}}catch(_error){state.textContent='A felolvasás előkészítése nem sikerült.'}finally{prepare.disabled=false}}}
function render(body){if(body.human_message){const item=add(body.human_message,body.status==='success'?'answer':'system');if(body.kind==='ai'&&body.status==='success')addReadbackControl(item,body.human_message)}else add(body.reason||'A kérés nem sikerült.','system');renderChoices(body.choices);panel.classList.toggle('hidden',!diagnostic());result.textContent=JSON.stringify(body,null,2)}
function showSession(body){localSession=body.state||'unknown';const paused=localSession==='restricted',active=localSession==='active';sessionState.textContent=paused?'ALL-is-One munkamenet: szüneteltetve — az AI-kérés le van tiltva.':active?'ALL-is-One munkamenet: aktív.':'ALL-is-One munkamenet: még nincs megerősítve.';sessionState.classList.toggle('restricted',paused);for(const control of [message,provider,model,remote,send,actionKind,actionTarget,actionApplication,prepareAction])control.disabled=paused;approveAction.disabled=paused||!reviewedDecision;restrict.disabled=paused;resume.disabled=active;resume.textContent=paused?'Folytatás':active?'Aktív munkamenet':'Munkamenet aktiválása'}
async function call(url,config,after){try{const response=await fetch(url,config);const body=await response.json();render(body);if(after)after(body)}catch(error){add('A helyi felülettel nem sikerült kapcsolatot létesíteni.','system')}}
function readProviderPreference(){try{const saved=JSON.parse(localStorage.getItem(providerPreferenceKey)||'{}');return typeof saved.provider_id==='string'&&typeof saved.model==='string'?saved:{}}catch(error){return {}}}
function saveProviderPreference(){if(!provider.value||!model.value)return;try{localStorage.setItem(providerPreferenceKey,JSON.stringify({provider_id:provider.value,model:model.value}));providerPreference.textContent='Alapértelmezett: '+provider.value+' / '+model.value+' — csak ebben a böngészőben.'}catch(error){providerPreference.textContent='A böngésző nem tudta elmenteni a helyi alapbeállítást.'}}
function clearContextReview(note){reviewedContext=null;clearContext.disabled=true;contextState.replaceChildren();contextState.textContent=note||'Nincs előkészített Context Pack.';remoteText.textContent='Jóváhagyom, hogy ezt az üzenetet a kiválasztott távoli AI-szolgáltató megkapja.'}
function showContextReview(review){reviewedContext=review;clearContext.disabled=false;contextState.replaceChildren();const summary=document.createElement('p');summary.textContent='Előkészítve: '+review.provider_id+' / '+review.model+' — lejár: '+new Date(review.expires_at).toLocaleTimeString('hu-HU')+'. A következő, egyező AI-kéréshez csatolható.';contextState.append(summary);const facts=document.createElement('ul');facts.className='context-facts';for(const fact of review.facts||[]){const item=document.createElement('li');item.textContent=fact.key+': '+fact.value+' ('+fact.source+')';facts.append(item)}contextState.append(facts);remoteText.textContent='Jóváhagyom, hogy ezt az üzenetet és a fent látható Context Pack-et a kiválasztott távoli AI-szolgáltató megkapja.'}
function prepareWorkspaceContext(){const workspace=contextWorkspace.value.trim();if(!workspace){add('Adj meg egy projektmappa-útvonalat a Context Pack előkészítéséhez.','system');return}if(!provider.value||!model.value){add('Előbb válassz nyelvi szolgáltatót és modellt.','system');return}call('/api/context/workspace/prepare',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({workspace:workspace,provider_id:provider.value,model:model.value})},body=>{if(body.status==='success'&&body.review)showContextReview(body.review);else clearContextReview('A Context Pack előkészítése nem sikerült.')})}
function setModels(){const selected=options.find(item=>item.provider_id===provider.value),saved=readProviderPreference();model.replaceChildren();for(const name of selected?.models||[]){const option=document.createElement('option');option.value=name;option.textContent=name;model.append(option)}if(saved.provider_id===provider.value&&[...model.options].some(option=>option.value===saved.model))model.value=saved.model;const remoteProvider=selected?.data_route==='remote';remoteRow.classList.toggle('hidden',!remoteProvider);remote.checked=false;clearContextReview();saveProviderPreference()}
async function loadOptions(){const response=await fetch('/api/providers');const body=await response.json();options=body.providers||[];const saved=readProviderPreference();provider.replaceChildren();for(const item of options){const option=document.createElement('option');option.value=item.provider_id;option.textContent=item.provider_id+' — '+item.status;option.disabled=item.status!=='available';provider.append(option)}if(saved.provider_id&&[...provider.options].some(option=>option.value===saved.provider_id&&!option.disabled))provider.value=saved.provider_id;setModels()}
async function loadSession(){try{const response=await fetch('/api/session');showSession(await response.json())}catch(error){sessionState.textContent='Helyi munkamenet állapota: nem elérhető'}}
const taskLabels={planned:'Tervezett',active:'Aktív',completed:'Kész',cancelled:'Törölt'};
function renderTasks(tasks){taskList.replaceChildren();if(!tasks.length){taskState.textContent='Még nincs helyi feladat.';return}taskState.textContent='Csak feladatállapot: nincs automatikus vagy háttér-végrehajtás.';for(const task of tasks){const row=document.createElement('div');row.className='message system';const summary=document.createElement('div');summary.textContent=(taskLabels[task.status]||task.status)+' — '+task.title;row.append(summary);const meta=document.createElement('div');meta.className='meta';meta.textContent='Forrás: '+task.source+' · frissítve: '+new Date(task.updated_at).toLocaleString('hu-HU');row.append(meta);if(task.steps?.length){const steps=document.createElement('ol');steps.className='meta';for(const step of task.steps){const item=document.createElement('li');item.textContent=step;steps.append(item)}row.append(steps)}const actions=document.createElement('div');actions.className='actions';if(task.status==='planned')actions.append(taskButton('Aktívra állítás',task.task_id,'active'));if(task.status==='active')actions.append(taskButton('Készre jelölés',task.task_id,'completed'));actions.append(taskDeleteButton(task));row.append(actions);taskList.append(row)}}
function taskButton(label,taskId,status){const button=document.createElement('button');button.type='button';button.textContent=label;button.onclick=()=>transitionTask(taskId,status,button);return button}
function taskDeleteButton(task){const button=document.createElement('button');button.type='button';button.textContent='Végleges törlés';button.onclick=()=>deleteTask(task,button);return button}
async function loadTasks(){try{const response=await fetch('/api/tasks');const body=await response.json();if(!response.ok)throw new Error(body.reason);renderTasks(body.tasks||[])}catch(error){taskState.textContent='A helyi feladatlista jelenleg nem elérhető.'}}
async function createLocalTask(){const title=taskTitle.value.trim();const steps=taskSteps.value.split('\\n').map(item=>item.trim()).filter(Boolean);if(!title){taskState.textContent='Adj rövid feladatcímet.';return}createTask.disabled=true;try{const response=await fetch('/api/tasks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:title,steps:steps})});const body=await response.json();render(body);if(response.ok){taskTitle.value='';taskSteps.value='';await loadTasks()}}catch(error){add('A helyi feladat létrehozása nem sikerült.','system')}finally{createTask.disabled=false}}
async function transitionTask(taskId,status,button){button.disabled=true;try{const response=await fetch('/api/tasks/transition',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task_id:taskId,status:status})});const body=await response.json();render(body);if(response.ok)await loadTasks()}catch(error){add('A helyi feladat állapotának módosítása nem sikerült.','system')}finally{button.disabled=false}}
async function deleteTask(task,button){if(!window.confirm('Végleg törlöd ezt a feladatot a helyi Core-tárolóból?\n\n'+task.title))return;button.disabled=true;try{const response=await fetch('/api/tasks/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task_id:task.task_id})});const body=await response.json();render(body);if(response.ok)await loadTasks()}catch(error){add('A helyi feladat végleges törlése nem sikerült.','system')}finally{button.disabled=false}}
function setActionFields(){const application=actionKind.value==='macos.application.open';targetRow.classList.toggle('hidden',application);applicationRow.classList.toggle('hidden',!application);reviewedDecision=null;approveAction.disabled=true;actionState.textContent='A művelet módosult; új áttekintés szükséges.'}
async function loadActionCatalog(){try{const response=await fetch('/api/actions/macos');const body=await response.json();if(!response.ok)throw new Error(body.reason);actionKind.replaceChildren();for(const item of body.actions||[]){const option=document.createElement('option');option.value=item.id;option.textContent=item.label;actionKind.append(option)}actionApplication.replaceChildren();for(const item of body.applications||[]){const option=document.createElement('option');option.value=item.path;option.textContent=item.name;actionApplication.append(option)}const context=body.owner_context||{};ownerContext.textContent='Helyi tulajdonosi kontextus: '+(context.human_message||context.status||'nem elérhető');setActionFields()}catch(error){ownerContext.textContent='A macOS Action Review jelenleg nem elérhető.';prepareAction.disabled=true}}
function reviewAction(body){actionState.textContent=body.human_message||body.reason||'A művelet áttekintése nem sikerült.';reviewedDecision=body.status==='proposed'?body.decision_id:null;approveAction.disabled=!reviewedDecision||localSession==='restricted'}
document.querySelector('#status').onclick=()=>call('/api/status?view='+(diagnostic()?'diagnostic':'human'));
document.querySelector('#capabilities').onclick=()=>call('/api/interaction',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'skill',view:diagnostic()?'diagnostic':'human',skill_id:'system.orientation'})});
restrict.onclick=()=>call('/api/session/restrict',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'},showSession);
resume.onclick=()=>call('/api/session/resume',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'},showSession);
provider.onchange=setModels;model.onchange=()=>{clearContextReview();saveProviderPreference()};actionKind.onchange=setActionFields;prepareAction.onclick=()=>{const application=actionKind.value==='macos.application.open';const payload={action:actionKind.value};if(application)payload.application_path=actionApplication.value;else payload.target_path=actionTarget.value.trim();call('/api/actions/macos/propose',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)},reviewAction)};approveAction.onclick=()=>{if(reviewedDecision)call('/api/actions/macos/approve',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({decision_id:reviewedDecision})},reviewAction)};prepareContext.onclick=prepareWorkspaceContext;clearContext.onclick=()=>clearContextReview();createTask.onclick=createLocalTask;refreshTasks.onclick=loadTasks;document.querySelector('#message-form').onsubmit=event=>{event.preventDefault();const text=message.value.trim();if(localSession==='restricted'){add('Az ALL-is-One munkamenete szünetel; az AI-kérés nem küldhető el.','system');return}if(!text){add('Írj egy üzenetet.','system');return}add(text,'user');message.value='';const payload={kind:'message',view:diagnostic()?'diagnostic':'human',user_text:text,conversation_id:conversationId};if(provider.value&&model.value){payload.provider_id=provider.value;payload.model=model.value;payload.approve_remote_transmission=remote.checked}if(reviewedContext){payload.task_context_review_id=reviewedContext.review_id;clearContextReview('A Context Pack-et a kéréshez csatoltuk. Egyszer használható; új kéréshez új előkészítés kell.')}call('/api/interaction',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})};loadOptions();loadSession();loadActionCatalog();loadTasks();window.setInterval(loadSession,3000);
function renderChoices(items){const choiceRow=document.createElement('div');choiceRow.className='actions';for(const item of items||[]){if(item.kind==='macos.application.open'&&item.application_path&&item.auto_execute==='true'){openSelectedApplication(item.application_path,null);continue}if(!item.target_path&&item.kind!=='macos.application.open')continue;if(item.kind==='macos.finder.reveal'&&item.auto_execute==='true'){revealCandidate(item.target_path,null);continue}if(item.kind==='macos.application.open_document'&&item.application_path&&item.auto_execute==='true'){openCandidateInApplication(item.target_path,item.application_path,null);continue}const button=document.createElement('button');button.type='button';button.textContent=item.label||item.relative_path;if(item.kind==='macos.application.open'&&item.application_path)button.onclick=()=>openSelectedApplication(item.application_path,button);else if(item.kind==='macos.finder.reveal')button.onclick=()=>revealCandidate(item.target_path,button);else if(item.kind==='macos.application.open_document'&&item.application_path)button.onclick=()=>openCandidateInApplication(item.target_path,item.application_path,button);else if(item.kind==='workspace.project.orientation')button.onclick=()=>orientWorkspace(item.target_path,button);else continue;choiceRow.append(button)}if(choiceRow.childElementCount){conversation.append(choiceRow);choiceRow.scrollIntoView({block:'end'})}}
function revealCandidate(target,button){if(button)button.disabled=true;fetch('/api/actions/macos/reveal-candidate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target_path:target})}).then(response=>response.json()).then(render).catch(()=>add('A kiválasztott elem megmutatása nem sikerült.','system')).finally(()=>{if(button)button.disabled=false})}
function openCandidateInApplication(target,application,button){if(button)button.disabled=true;fetch('/api/actions/macos/open-candidate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target_path:target,application_path:application})}).then(response=>response.json()).then(render).catch(()=>add('A kiválasztott projekt megnyitása nem sikerült.','system')).finally(()=>{if(button)button.disabled=false})}
function openSelectedApplication(application,button){if(button)button.disabled=true;fetch('/api/actions/macos/open-application',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({application_path:application})}).then(response=>response.json()).then(render).catch(()=>add('A kiválasztott alkalmazás megnyitása nem sikerült.','system')).finally(()=>{if(button)button.disabled=false})}
function orientWorkspace(target,button){button.disabled=true;fetch('/api/workspace/orientation',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target_path:target})}).then(response=>response.json()).then(render).catch(()=>add('A projektáttekintés nem sikerült.','system')).finally(()=>{button.disabled=false})}
</script></html>"""

# Kept as a small post-template insertion while the developer preview remains
# a single-file reference UI. The API is still the authoritative boundary.
_SPEECH_REVIEW_HTML = """
<section class="action-review" id="speech-review"><h2>macOS hangminta</h2>
<p class="meta">A telepített hangok listája a Macről érkezik. A lejátszás csak a kiválasztott hang saját mintamondatát használja; sem üzenetet, sem AI-választ nem olvas fel.</p>
<p id="speech-owner-context" class="meta">Helyi tulajdonosi kontextus: ellenőrzés alatt…</p>
<label>Telepített macOS-hang<select id="speech-voice"></select></label>
<label class="meta"><input id="readback-enabled" type="checkbox"> Új AI-válaszok felolvasásának előkészítése</label>
<p id="readback-preference" class="meta">Alapértelmezett: nem olvas fel. A tényleges hanghoz továbbra is külön jóváhagyás kell.</p>
<div class="actions"><button id="prepare-speech" type="button">Hangminta áttekintése</button><button id="approve-speech" type="button" disabled>Jóváhagyás és meghallgatás</button></div>
<p id="speech-state" class="meta">Nincs előkészített hangminta.</p></section>
"""

_SPEECH_INPUT_REVIEW_HTML = """
<section class="action-review" id="speech-input-review"><h2>Hangbevitel előkészítése</h2>
<p class="meta">A rendszer itt csak a macOS mikrofon- és beszédfelismerési engedélyeit kérheti. Nem indít felvételt. A chat hangüzenete a böngésző külön gombjával indul.</p>
<p id="speech-input-status" class="meta">Natív macOS hangbemeneti állapot: ellenőrzés alatt…</p>
<label>Alapértelmezett kommunikáció<select id="communication-mode"><option value="text">Írásos kommunikáció</option><option value="voice">Hangkommunikáció</option></select></label>
<p id="communication-mode-state" class="meta">Alapértelmezett: írásos kommunikáció.</p>
<div class="actions"><button id="prepare-speech-input" type="button">Rendszerengedély áttekintése</button><button id="approve-speech-input" type="button" disabled>Jóváhagyás és engedélykérés</button></div>
<p id="speech-input-state" class="meta">A natív macOS-hangbevitel jövőbeli integrációs alap. A chathez használható hangüzenet a beszélgetés mezőjénél indul.</p></section>
"""

_SPEECH_INPUT_REVIEW_SCRIPT = """
<script>
(()=>{const status=document.querySelector('#speech-input-status'),mode=document.querySelector('#communication-mode'),modeState=document.querySelector('#communication-mode-state'),prepare=document.querySelector('#prepare-speech-input'),approve=document.querySelector('#approve-speech-input'),state=document.querySelector('#speech-input-state'),preferenceKey='all-is-one.local-web.communication-mode.v1';let decisionId=null,locale='hu_HU';function showMode(){modeState.textContent=mode.value==='voice'?'Alapértelmezett: hangkommunikáció. A chat Hangüzenet indítása gombja csak külön kattintásra figyel.':'Alapértelmezett: írásos kommunikáció.'}try{mode.value=localStorage.getItem(preferenceKey)==='voice'?'voice':'text'}catch(_error){mode.value='text'}showMode();mode.onchange=()=>{try{localStorage.setItem(preferenceKey,mode.value)}catch(_error){}showMode()};function show(body){state.textContent=body.human_message||body.reason||'A hangbemeneti művelet nem sikerült.';decisionId=body.status==='proposed'?body.decision_id:null;approve.disabled=!decisionId}async function request(path,body){try{const response=await fetch(path,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined});show(await response.json())}catch(_error){state.textContent='A Hangbevitel előkészítése jelenleg nem elérhető.'}}async function load(){try{const response=await fetch('/api/actions/macos/speech-input'),body=await response.json();if(!response.ok)throw new Error(body.reason);locale=body.preferred_locale||'hu_HU';status.textContent='Mikrofon: '+body.microphone_authorization+' · Beszédfelismerés: '+body.speech_recognition_authorization+' · Állapot: '+body.status;if(body.status!=='permission_not_determined'){prepare.disabled=true;state.textContent=body.status==='ready_for_explicit_integration'?'A natív engedélyek rendelkezésre állnak. A Web UI hangüzenete a böngészőn keresztül indul.':'A jelenlegi állapotban nincs kérhető rendszerengedély.'}}catch(_error){status.textContent='A natív hangbemeneti állapot jelenleg nem elérhető.';prepare.disabled=true}}prepare.onclick=()=>request('/api/actions/macos/speech-input/propose',{locale:locale});approve.onclick=()=>{if(decisionId)request('/api/actions/macos/speech-input/approve',{decision_id:decisionId})};load()})();
</script>
"""

_SPEECH_REVIEW_SCRIPT = """
<script>
(()=>{const voice=document.querySelector('#speech-voice'),owner=document.querySelector('#speech-owner-context'),prepare=document.querySelector('#prepare-speech'),approve=document.querySelector('#approve-speech'),state=document.querySelector('#speech-state');let decisionId=null;
function show(body){state.textContent=body.human_message||body.reason||'A hangminta-művelet nem sikerült.';decisionId=body.status==='proposed'?body.decision_id:null;approve.disabled=!decisionId}
async function request(path,body){try{const response=await fetch(path,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined});show(await response.json())}catch(_error){state.textContent='A macOS Hangminta jelenleg nem elérhető.'}}
async function load(){try{const response=await fetch('/api/actions/macos/speech'),body=await response.json();if(!response.ok)throw new Error(body.reason);voice.replaceChildren();for(const item of body.voices||[]){const option=document.createElement('option');option.value=item.name;option.textContent=item.name+(item.locale?' — '+item.locale:'');voice.append(option)}const preferred=body.default_voice?.name;if(preferred&&[...voice.options].some(option=>option.value===preferred))voice.value=preferred;const context=body.owner_context||{};owner.textContent='Helyi tulajdonosi kontextus: '+(context.human_message||context.status||'nem elérhető');if(!voice.options.length){state.textContent='Nincs helyben felismert macOS-hang. Emiatt nem készíthető elő hangminta.';prepare.disabled=true}}catch(_error){owner.textContent='A macOS Hangminta jelenleg nem elérhető.';prepare.disabled=true}}
voice.onchange=()=>{decisionId=null;approve.disabled=true;state.textContent='A hang megváltozott; új áttekintés szükséges.'};prepare.onclick=()=>{if(voice.value)request('/api/actions/macos/speech/propose',{voice_name:voice.value})};approve.onclick=()=>{if(decisionId)request('/api/actions/macos/speech/approve',{decision_id:decisionId})};load()})();
</script>
"""

_READBACK_PREFERENCE_SCRIPT = """
<script>
const readbackEnabled=document.querySelector('#readback-enabled'),readbackPreference=document.querySelector('#readback-preference'),readbackPreferenceKey='all-is-one.local-web.readback-enabled.v1';
function renderReadbackPreference(){readbackPreference.textContent=readbackEnabled.checked?'Alapértelmezett: felolvas. Az új AI-válaszok külön kérdés nélkül, helyben hangzanak el.':'Alapértelmezett: nem olvas fel. Egy válaszhoz külön felolvasási jóváhagyás kell.'}
try{readbackEnabled.checked=localStorage.getItem(readbackPreferenceKey)==='enabled'}catch(_error){readbackEnabled.checked=false}renderReadbackPreference();
readbackEnabled.onchange=()=>{try{localStorage.setItem(readbackPreferenceKey,readbackEnabled.checked?'enabled':'disabled')}catch(_error){}renderReadbackPreference()};
function addReadbackControl(messageItem,text){const actions=document.createElement('div');actions.className='actions';const state=document.createElement('span');state.className='meta';messageItem.append(actions);if(readbackEnabled.checked){state.textContent='Felolvasás előkészítése…';actions.append(state);fetch('/api/actions/macos/speech/readback/auto',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:text})}).then(response=>response.json()).then(body=>{state.textContent=body.human_message||body.reason||'A felolvasás nem sikerült.'}).catch(()=>{state.textContent='Az automatikus felolvasás nem sikerült.'});return}const prepare=document.createElement('button');prepare.type='button';prepare.textContent='Válasz felolvasása';actions.append(prepare,state);prepare.onclick=async()=>{if(localSession==='restricted'){state.textContent='A szüneteltetett munkamenetben felolvasás sem indítható.';return}prepare.disabled=true;try{const response=await fetch('/api/actions/macos/speech/readback/propose',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:text})}),body=await response.json();state.textContent=body.human_message||body.reason||'A felolvasás nem készíthető elő.';if(body.status==='proposed'&&body.decision_id){const approve=document.createElement('button');approve.type='button';approve.textContent='Felolvasás jóváhagyása';approve.onclick=async()=>{approve.disabled=true;try{const approved=await fetch('/api/actions/macos/speech/readback/approve',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({decision_id:body.decision_id})}),result=await approved.json();state.textContent=result.human_message||result.reason||'A felolvasás nem sikerült.'}catch(_error){state.textContent='A felolvasás jóváhagyása nem sikerült.'}};actions.append(approve)}}catch(_error){state.textContent='A felolvasás előkészítése nem sikerült.'}finally{prepare.disabled=false}}}
</script>
"""

_BROWSER_SPEECH_INPUT_HTML = """
<div class="actions"><button id="voice-message" type="button" disabled>Hangüzenet indítása</button><span id="voice-message-state" class="meta" role="status">A böngésző hangfelismerési támogatásának ellenőrzése folyamatban…</span></div>
<p class="meta">A böngésző saját beszédfelismerése a felismert mondatot az üzenetmezőbe teszi, majd ugyanúgy elküldi, mint az írott üzenetet. A böngésző hangszolgáltatásának saját adatkezelése is érvényes lehet.</p>
"""

_BROWSER_SPEECH_INPUT_SCRIPT = """
<script>
(()=>{const button=document.querySelector('#voice-message'),state=document.querySelector('#voice-message-state'),message=document.querySelector('#message'),form=document.querySelector('#message-form');const Recognition=window.SpeechRecognition||window.webkitSpeechRecognition;let recognition=null,listening=false,finalText='';function setState(text){state.textContent=text}function reset(){listening=false;button.textContent='Hangüzenet indítása';button.disabled=localSession==='restricted';recognition=null}if(!Recognition){button.disabled=true;setState('Ez a böngésző nem kínál beszédfelismerést. Írásos üzenet továbbra is küldhető.');return}button.disabled=false;setState('A hangüzenet gombnyomásra indul; nincs háttérfigyelés.');button.onclick=()=>{if(localSession==='restricted'){setState('A szüneteltetett munkamenetben hangüzenet sem indítható.');return}if(listening&&recognition){recognition.stop();setState('A hangüzenet lezárása folyamatban…');return}finalText='';recognition=new Recognition();recognition.lang='hu-HU';recognition.continuous=false;recognition.interimResults=true;recognition.maxAlternatives=1;recognition.onstart=()=>{listening=true;button.textContent='Hangüzenet leállítása';setState('Hallgatás folyamatban… mondd el az üzenetedet, majd kattints újra a leállításhoz.')};recognition.onresult=event=>{let interim='';for(let index=event.resultIndex;index<event.results.length;index+=1){const text=event.results[index][0].transcript.trim();if(event.results[index].isFinal)finalText+=(finalText?' ':'')+text;else interim+=(interim?' ':'')+text}setState(finalText?'Felismert üzenet: '+finalText:(interim?'Felismerés folyamatban: '+interim:'Hallgatás folyamatban…'))};recognition.onerror=event=>{const errors={'not-allowed':'A böngésző mikrofon- vagy beszédfelismerési engedélye hiányzik.','service-not-allowed':'A böngésző beszédfelismerési szolgáltatása nem használható.','network':'A böngésző beszédfelismerési szolgáltatása hálózati hibát jelzett.','no-speech':'Nem érkezett felismerhető beszéd.'};setState(errors[event.error]||('A hangüzenet nem sikerült: '+event.error));finalText=''};recognition.onend=()=>{const text=finalText.trim();reset();if(!text)return;message.value=text;setState('A felismert üzenet bekerült a beszélgetésbe és elküldésre került.');form.requestSubmit()};try{recognition.start()}catch(_error){reset();setState('A hangüzenet indítása nem sikerült.')}}})();
</script>
"""

_SHORTCUT_REVIEW_HTML = """
<section class="action-review" id="shortcut-review"><h2>macOS Shortcut</h2>
<p class="meta">A Shortcut automatizálás. Minden futtatás high-risk: külön javaslat és egyszeri jóváhagyás kell.</p>
<p id="shortcut-owner-context" class="meta">Helyi tulajdonosi kontextus: ellenőrzés alatt…</p>
<label>Helyben felismert Shortcut<select id="shortcut-name"></select></label>
<div class="actions"><button id="prepare-shortcut" type="button">Shortcut áttekintése</button><button id="approve-shortcut" type="button" disabled>Jóváhagyás és futtatás</button></div>
<p id="shortcut-state" class="meta">Nincs előkészített Shortcut-művelet.</p></section>
"""

_SHORTCUT_REVIEW_SCRIPT = """
<script>
(()=>{const name=document.querySelector('#shortcut-name'),owner=document.querySelector('#shortcut-owner-context'),prepare=document.querySelector('#prepare-shortcut'),approve=document.querySelector('#approve-shortcut'),state=document.querySelector('#shortcut-state');let decisionId=null;
function show(body){state.textContent=body.human_message||body.reason||'A Shortcut-művelet nem sikerült.';decisionId=body.status==='proposed'?body.decision_id:null;approve.disabled=!decisionId}
async function request(path,body){try{const response=await fetch(path,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined});show(await response.json())}catch(_error){state.textContent='A Shortcut Review jelenleg nem elérhető.'}}
async function load(){try{const response=await fetch('/api/actions/macos/shortcuts'),body=await response.json();if(!response.ok)throw new Error(body.reason);name.replaceChildren();for(const item of body.shortcuts||[]){const option=document.createElement('option');option.value=item;option.textContent=item;name.append(option)}const context=body.owner_context||{};owner.textContent='Helyi tulajdonosi kontextus: '+(context.human_message||context.status||'nem elérhető');if(!name.options.length){state.textContent='Nincs helyben listázott Shortcut. Emiatt nem készíthető elő futtatás.';prepare.disabled=true}}catch(_error){owner.textContent='A Shortcut Review jelenleg nem elérhető.';prepare.disabled=true}}
name.onchange=()=>{decisionId=null;approve.disabled=true;state.textContent='A Shortcut módosult; új áttekintés szükséges.'};prepare.onclick=()=>{if(name.value)request('/api/actions/macos/shortcuts/propose',{shortcut_name:name.value})};approve.onclick=()=>{if(decisionId)request('/api/actions/macos/shortcuts/approve',{decision_id:decisionId})};load()})();
</script>
"""

_INDEX_HTML = _INDEX_HTML.replace(
    '<section class="action-review"><h2>Helyi feladatok</h2>',
    _SPEECH_REVIEW_HTML + _SPEECH_INPUT_REVIEW_HTML + _SHORTCUT_REVIEW_HTML + '<section class="action-review"><h2>Helyi feladatok</h2>',
).replace(
    "</script></html>",
    "</script>" + _SPEECH_REVIEW_SCRIPT + _SPEECH_INPUT_REVIEW_SCRIPT + _READBACK_PREFERENCE_SCRIPT + _BROWSER_SPEECH_INPUT_SCRIPT + _SHORTCUT_REVIEW_SCRIPT + "</html>",
).replace(
    '<label>Üzenet<textarea id="message" required placeholder="Írd ide, miben segíthetek…"></textarea></label>',
    '<label>Üzenet<textarea id="message" required placeholder="Írd ide, miben segíthetek…"></textarea></label>' + _BROWSER_SPEECH_INPUT_HTML,
)
