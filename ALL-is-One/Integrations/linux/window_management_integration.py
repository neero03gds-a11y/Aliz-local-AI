"""Exact-evidence X11 minimize and restore/focus operations."""

from __future__ import annotations

import ctypes
import os
import platform
from collections.abc import Callable
from datetime import datetime, timezone

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.foreground import ForegroundApplicationSnapshot
from Platform.Linux.foreground_discovery import LinuxForegroundDiscovery
from Platform.Linux.process_monitor import LinuxProcessMonitor


class LinuxWindowManagementIntegration:
    MINIMIZE = "linux.window.minimize"
    _PARAMETERS = ("owner_pid", "window_id", "x", "y", "width", "height", "observed_at")
    MAXIMUM_EVIDENCE_AGE_SECONDS = 10.0

    def __init__(self, *, snapshot_reader: Callable[[], ForegroundApplicationSnapshot] | None = None, actor: Callable[[str, int], None] | None = None, platform_name: str | None = None) -> None:
        self._snapshot_reader = snapshot_reader or LinuxForegroundDiscovery().read
        self._actor = actor or self._act_x11
        self._platform_name = platform_name or platform.system()

    def execute(self, action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Linux":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "linux_required")
        if action.capability != "window_management" or action.action != self.MINIMIZE:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action")
        try:
            approved = self._approved_evidence(action)
            current = self._snapshot_reader()
            self._require_exact_match(approved, current)
            self._actor(action.action, int(approved["window_id"]))
        except (ValueError, RuntimeError, OSError) as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def _approved_evidence(cls, action: ApprovedAction) -> dict[str, str]:
        values = {name: str(action.parameters.get(name, "")).strip() for name in cls._PARAMETERS}
        if any(not value for value in values.values()):
            raise ValueError("missing_window_evidence")
        if int(values["owner_pid"]) <= 0 or int(values["window_id"]) <= 0:
            raise ValueError("invalid_window_identifier")
        for name in ("x", "y", "width", "height"): float(values[name])
        observed = datetime.fromisoformat(values["observed_at"])
        if observed.tzinfo is None or not 0 <= (datetime.now(timezone.utc) - observed).total_seconds() <= cls.MAXIMUM_EVIDENCE_AGE_SECONDS:
            raise ValueError("stale_window_evidence")
        return values

    @staticmethod
    def _require_exact_match(approved: dict[str, str], current: ForegroundApplicationSnapshot) -> None:
        window = current.frontmost_window
        if (
            current.platform_id != "linux"
            or current.source != LinuxForegroundDiscovery.SOURCE
            or current.reads_window_content
            or window is None
            or not window.onscreen
        ):
            raise ValueError("current_x11_window_unavailable")
        current_age = (datetime.now(timezone.utc) - current.observed_at).total_seconds()
        if not 0 <= current_age <= LinuxWindowManagementIntegration.MAXIMUM_EVIDENCE_AGE_SECONDS:
            raise ValueError("stale_current_window_evidence")
        expected = (
            int(approved["owner_pid"]), int(approved["window_id"]),
            float(approved["x"]), float(approved["y"]), float(approved["width"]), float(approved["height"]),
        )
        actual = (window.owner_pid, window.window_id, window.x, window.y, window.width, window.height)
        if expected != actual or current.pid != window.owner_pid:
            raise ValueError("window_evidence_mismatch")

    @staticmethod
    def _act_x11(action: str, window: int) -> None:
        x11 = LinuxProcessMonitor._load_x11()
        x11.XDefaultScreen.argtypes = [ctypes.c_void_p]; x11.XDefaultScreen.restype = ctypes.c_int
        x11.XIconifyWindow.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_int]; x11.XIconifyWindow.restype = ctypes.c_int
        x11.XFlush.argtypes = [ctypes.c_void_p]
        display_name = os.environ.get("DISPLAY")
        display = x11.XOpenDisplay(display_name.encode() if display_name else None)
        if not display: raise RuntimeError("x11_display_unavailable")
        try:
            if not x11.XIconifyWindow(display, window, x11.XDefaultScreen(display)):
                raise RuntimeError("x11_minimize_failed")
            x11.XFlush(display)
        finally:
            x11.XCloseDisplay(display)

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
