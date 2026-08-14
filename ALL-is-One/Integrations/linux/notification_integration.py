"""One-shot local Linux notification through libnotify."""

from __future__ import annotations

import ctypes
import ctypes.util
import platform
from datetime import datetime, timezone
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.Linux.notification_discovery import LinuxNotificationDiscovery
from Platform.notification import NotificationCapabilitySnapshot


@dataclass(frozen=True, slots=True)
class LinuxNotificationResult:
    byte_count: int = 0
    reason: str | None = None


class LinuxNotificationIntegration:
    ACTION = "linux.notification.deliver"
    CAPABILITY = "notifications"
    MAXIMUM_BYTES = 16_384

    def __init__(self, *, attempt: Callable[[str, str], LinuxNotificationResult] | None = None, capability_reader: Callable[[], NotificationCapabilitySnapshot] | None = None, platform_name: str | None = None) -> None:
        self._attempt_injected = attempt is not None
        self._attempt = attempt or self._deliver
        self._capability_reader = capability_reader or LinuxNotificationDiscovery().discover
        self._platform_name = platform_name or platform.system()

    def execute(self, action: ApprovedAction, *, title: str, body: str) -> ActionExecutionResult:
        if self._platform_name != "Linux" or (
            not self._attempt_injected and ctypes.util.find_library("notify") is None
        ):
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "libnotify_required")
        if action.action != self.ACTION or action.capability != self.CAPABILITY:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action")
        try:
            capability = self._capability_reader()
        except (RuntimeError, OSError):
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "notification_readiness_unavailable")
        age = (datetime.now(timezone.utc) - capability.observed_at).total_seconds()
        if capability.platform_id != "linux" or capability.source != LinuxNotificationDiscovery.SOURCE or capability.prompt_started or not capability.can_deliver:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "notification_unavailable")
        if not 0 <= age <= 10.0:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "notification_readiness_stale")
        encoded = (title + "\0" + body).encode("utf-8")
        try: expected_bytes = int(action.parameters.get("payload_bytes", ""))
        except ValueError: return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_notification_contract")
        if expected_bytes != len(encoded) or len(encoded) > self.MAXIMUM_BYTES or action.parameters.get("payload_sha256") != sha256(encoded).hexdigest():
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "payload_evidence_mismatch")
        outcome = self._attempt(title, body)
        if outcome.reason is not None:
            return self._result(action, ActionExecutionStatus.FAILED, outcome.reason)
        return self._result(action, ActionExecutionStatus.SUCCESS) if outcome.byte_count == len(encoded) else self._result(action, ActionExecutionStatus.FAILED, "notification_result_mismatch")

    @staticmethod
    def _deliver(title: str, body: str) -> LinuxNotificationResult:
        library = None
        notification = None
        try:
            library = ctypes.CDLL(ctypes.util.find_library("notify") or "")
            library.notify_init.argtypes = [ctypes.c_char_p]; library.notify_init.restype = ctypes.c_int
            library.notify_notification_new.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p]; library.notify_notification_new.restype = ctypes.c_void_p
            library.notify_notification_set_timeout.argtypes = [ctypes.c_void_p, ctypes.c_int]
            library.notify_notification_show.argtypes = [ctypes.c_void_p, ctypes.c_void_p]; library.notify_notification_show.restype = ctypes.c_int
            if not library.notify_init(b"ALL-is-One"):
                return LinuxNotificationResult(reason="notification_init_failed")
            notification = library.notify_notification_new(title.encode(), body.encode(), None)
            if not notification:
                return LinuxNotificationResult(reason="notification_create_failed")
            library.notify_notification_set_timeout(notification, 5000)
            shown = library.notify_notification_show(notification, None)
            encoded = (title + "\0" + body).encode("utf-8")
            return LinuxNotificationResult(len(encoded)) if shown else LinuxNotificationResult(reason="notification_show_failed")
        except (OSError, UnicodeEncodeError, ctypes.ArgumentError):
            return LinuxNotificationResult(reason="notification_unavailable")
        finally:
            if notification:
                try:
                    gobject = ctypes.CDLL(ctypes.util.find_library("gobject-2.0") or "libgobject-2.0.so.0")
                    gobject.g_object_unref.argtypes = [ctypes.c_void_p]
                    gobject.g_object_unref(notification)
                except (OSError, ctypes.ArgumentError):
                    pass
            if library is not None:
                try:
                    library.notify_uninit()
                except (OSError, ctypes.ArgumentError):
                    pass

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
