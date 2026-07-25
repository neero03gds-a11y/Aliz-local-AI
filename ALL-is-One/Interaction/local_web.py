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
from threading import RLock, Thread
from typing import Any, Mapping
from urllib.parse import parse_qs, urlparse

from Core.ai_interaction import InteractionPurpose
from Core.user_interaction import (
    UserInteractionKind,
    UserInteractionRequest,
    UserInteractionResponse,
    UserInteractionView,
)

from Interaction.local_cli import InteractionGateway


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

    def __init__(self, *, port: int = 8765) -> None:
        if not 0 <= port <= 65535:
            raise ValueError("Local Web UI port must be between 0 and 65535.")
        self._port = port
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

    def start(self, gateway: InteractionGateway) -> LocalWebServerInfo:
        """Start one loopback server; repeated starts return its same address."""
        with self._lock:
            if self._server is not None:
                return self.server_info or LocalWebServerInfo(_LOOPBACK_HOST, self._port)
            server = ThreadingHTTPServer((_LOOPBACK_HOST, self._port), _handler_type(gateway))
            server.daemon_threads = True
            self._server = server
            self._thread = Thread(target=server.serve_forever, name="all-is-one-local-web", daemon=True)
            self._thread.start()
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


def _handler_type(gateway: InteractionGateway) -> type[BaseHTTPRequestHandler]:
    class LocalWebRequestHandler(BaseHTTPRequestHandler):
        server_version = "ALL-is-One Local Web UI"
        sys_version = ""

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
            self._error(HTTPStatus.NOT_FOUND, "Route not found.")

        def do_POST(self) -> None:  # noqa: N802 - required stdlib handler name
            if not self._allowed_host():
                self._error(HTTPStatus.BAD_REQUEST, "Loopback host required.")
                return
            if urlparse(self.path).path != "/api/interaction":
                self._error(HTTPStatus.NOT_FOUND, "Route not found.")
                return
            try:
                request = _request_from_json(self._read_json())
            except ValueError as error:
                self._error(HTTPStatus.BAD_REQUEST, str(error))
                return
            self._send_response(gateway.handle_user_interaction(request), request.view)

        def log_message(self, _format: str, *_args: object) -> None:
            """Do not leak request text into a developer terminal by default."""

        def _allowed_host(self) -> bool:
            host = self.headers.get("Host", "").split(":", 1)[0].lower()
            return host in {_LOOPBACK_HOST, "localhost"}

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
                value = json.loads(self.rfile.read(length).decode("utf-8"))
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
            }
            if view is UserInteractionView.DIAGNOSTIC:
                payload["diagnostic"] = _json_safe(response.diagnostic)
            self._send_json(HTTPStatus.OK, payload)

        def _error(self, status: HTTPStatus, message: str) -> None:
            self._send_json(status, {"status": "failed", "reason": message})

        def _send_json(self, status: HTTPStatus, payload: Mapping[str, object]) -> None:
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


def _view_from_query(query: Mapping[str, list[str]]) -> UserInteractionView:
    raw_view = query.get("view", [UserInteractionView.HUMAN.value])[0]
    try:
        return UserInteractionView(raw_view)
    except ValueError as error:
        raise ValueError("view must be human or diagnostic.") from error


def _request_from_json(payload: Mapping[str, Any]) -> UserInteractionRequest:
    allowed = {
        "kind", "view", "skill_id", "skill_parameters", "provider_id", "model", "user_text",
        "purpose", "approve_remote_transmission",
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
            source="local_web",
        )
    except ValueError as error:
        raise ValueError(str(error)) from error


def _required_string(payload: Mapping[str, Any], field: str) -> str:
    value = _optional_string(payload, field)
    if value is None:
        raise ValueError(f"{field} is required.")
    return value


def _optional_string(payload: Mapping[str, Any], field: str) -> str | None:
    value = payload.get(field)
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string.")
    return value


def _json_safe(value: object) -> object:
    if isinstance(value, Mapping):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_json_safe(item) for item in value]
    return value


_INDEX_HTML = """<!doctype html>
<html lang=\"en\"><meta charset=\"utf-8\"><title>ALL-is-One Local Web UI</title>
<style>body{font:16px system-ui;margin:3rem;max-width:52rem}textarea,input,select,button{font:inherit;padding:.45rem;margin:.2rem 0}textarea{width:100%;height:7rem}pre{white-space:pre-wrap;background:#f4f4f4;padding:1rem}label{display:block}</style>
<h1>ALL-is-One — Local Developer UI</h1><p>This preview is available only on this Mac via loopback. It has no persistent session or browser authentication.</p>
<button id=\"status\">Read status</button> <button id=\"capabilities\">My capabilities</button> <label><input id=\"diagnostic\" type=\"checkbox\"> Diagnostic view</label>
<hr><label>Provider <input id=\"provider\" value=\"ollama\"></label><label>Model <input id=\"model\" value=\"\"></label><label>Message <textarea id=\"message\"></textarea></label><label><input id=\"remote\" type=\"checkbox\"> Explicitly approve this remote transmission</label><button id=\"send\">Send explicit AI request</button><pre id=\"result\">Ready.</pre>
<script>
const result=document.querySelector('#result'), diagnostic=()=>document.querySelector('#diagnostic').checked;
async function call(url, options){const r=await fetch(url,options);const body=await r.json();result.textContent=JSON.stringify(body,null,2)}
document.querySelector('#status').onclick=()=>call('/api/status?view='+(diagnostic()?'diagnostic':'human'));
document.querySelector('#capabilities').onclick=()=>call('/api/interaction',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'skill',view:diagnostic()?'diagnostic':'human',skill_id:'system.orientation'})});
document.querySelector('#send').onclick=()=>call('/api/interaction',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'ai',view:diagnostic()?'diagnostic':'human',provider_id:document.querySelector('#provider').value,model:document.querySelector('#model').value,user_text:document.querySelector('#message').value,approve_remote_transmission:document.querySelector('#remote').checked})});
</script></html>"""
