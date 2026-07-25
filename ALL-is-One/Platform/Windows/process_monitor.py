"""Read-only monitor for user-visible Windows application lifecycle events."""

from __future__ import annotations

import ctypes
import ctypes.wintypes
import platform
from collections.abc import Callable
from threading import Event, RLock, Thread
from typing import Any

import psutil

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class WindowsProcessMonitor(PlatformMonitor):
    """Normalize user-visible application lifecycle messages from a native source.

    The native WinEvent subscription is intentionally isolated behind this
    normalizer. It observes only application payload metadata supplied by the
    Windows event source; it never reads process memory or command history.
    """

    def __init__(self) -> None:
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._stop_requested = Event()
        self._thread: Thread | None = None
        self._callback: object | None = None
        self._hook: int | None = None
        self._startup_error: Exception | None = None
        self._active_pids: set[int] = set()
        self._running = False

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError("WindowsProcessMonitor can run only on Windows.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._stop_requested.clear()
            self._startup_error = None
            self._thread = Thread(target=self._run, name="ALL-is Windows process monitor", daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Windows process monitor did not become ready.")
        if self._startup_error is not None:
            thread = self._thread
            if thread is not None:
                thread.join(timeout=1)
            with self._lock:
                self._thread = None
                self._callback = None
                self._hook = None
            raise RuntimeError("The Windows process monitor could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            if thread is None:
                return
            self._stop_requested.set()
        if thread.ident is None:
            raise RuntimeError("The Windows process monitor thread has no message queue.")
        if not ctypes.windll.user32.PostThreadMessageW(thread.ident, 0x0012, 0, 0):
            raise OSError(ctypes.get_last_error(), "Could not request Windows process monitor shutdown.")
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Windows process monitor did not stop cleanly.")
        with self._lock:
            self._thread = None
            self._callback = None
            self._hook = None
            self._running = False
            self._active_pids.clear()

    def _run(self) -> None:
        try:
            # PeekMessage creates this thread's Windows message queue before
            # readiness is announced or a stop message may be posted.
            message = ctypes.wintypes.MSG()
            ctypes.windll.user32.PeekMessageW(ctypes.byref(message), None, 0, 0, 0)
            callback_type = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)(
                None, ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_long,
                ctypes.c_long, ctypes.c_uint, ctypes.c_uint,
            )
            self._callback = callback_type(self._handle_win_event)
            hook = ctypes.windll.user32.SetWinEventHook(
                0x8000, 0x8001, None, self._callback, 0, 0, 0
            )
            if not hook:
                raise OSError(ctypes.get_last_error(), "Could not subscribe to Windows user-visible application events.")
            self._hook = int(hook)
            with self._lock:
                self._running = True
            self._ready.set()
            while not self._stop_requested.is_set() and ctypes.windll.user32.GetMessageW(
                ctypes.byref(message), None, 0, 0
            ) > 0:
                ctypes.windll.user32.TranslateMessage(ctypes.byref(message))
                ctypes.windll.user32.DispatchMessageW(ctypes.byref(message))
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if self._hook:
                ctypes.windll.user32.UnhookWinEvent(ctypes.c_void_p(self._hook))
            with self._lock:
                self._running = False
            self._ready.set()

    def _handle_win_event(
        self, _hook: object, event: int, hwnd: int, object_id: int,
        _child_id: int, _thread_id: int, _event_time: int,
    ) -> None:
        if object_id != 0 or not hwnd:
            return
        process_id = ctypes.c_ulong()
        ctypes.windll.user32.GetWindowThreadProcessId(ctypes.c_void_p(hwnd), ctypes.byref(process_id))
        pid = int(process_id.value)
        if pid <= 0:
            return
        self._handle_user_visible_window(event, pid)

    def _handle_user_visible_window(self, event: int, pid: int) -> None:
        if event == 0x8000 and pid not in self._active_pids:
            self._active_pids.add(pid)
            self._publish_message({"kind": "application_launched", "application": self._application_payload(pid)})
        # EVENT_OBJECT_DESTROY reports a window destruction, not a reliable
        # process termination. Do not publish a false lifecycle claim.

    @staticmethod
    def _application_payload(pid: int) -> dict[str, Any]:
        payload: dict[str, Any] = {"pid": pid}
        try:
            payload["name"] = psutil.Process(pid).name()
        except (psutil.Error, OSError):
            pass
        return payload

    def _publish_message(self, message: dict[str, object]) -> None:
        event_type = {
            "application_launched": "process.application_launched",
            "application_terminated": "process.application_terminated",
        }.get(message.get("kind"))
        if event_type is None:
            return
        application = message.get("application")
        self._events.publish(
            PlatformEvent(
                source="windows.WinEvent",
                category=EventCategory.PROCESS,
                type=event_type,
                payload=application if isinstance(application, dict) else {},
                metadata={"scope": "user_visible_applications", "origin": "WinEvent"},
            )
        )
