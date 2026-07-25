"""Shared read-only Win32 message-window lifecycle for Windows monitors."""

from __future__ import annotations

import ctypes
import ctypes.wintypes
import platform
from threading import Event, RLock, Thread


class WindowsMessageMonitor:
    """Own a message-only window and forward its broadcast messages.

    Subclasses only translate documented Windows broadcasts to PlatformEvent
    values.  They never send control messages to a device or change a system
    setting.
    """

    _WM_CLOSE = 0x0010
    _WM_DESTROY = 0x0002
    _WM_QUIT = 0x0012
    _HWND_MESSAGE = -3

    def __init__(self, thread_name: str) -> None:
        self._lock = RLock()
        self._ready = Event()
        self._thread_name = thread_name
        self._thread: Thread | None = None
        self._window: int | None = None
        self._window_proc: object | None = None
        self._class_name: str | None = None
        self._instance: object | None = None
        self._class_registered = False
        self._startup_error: Exception | None = None
        self._running = False

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError(f"{type(self).__name__} can run only on Windows.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._thread = Thread(target=self._run, name=self._thread_name, daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError(f"{type(self).__name__} did not become ready.")
        if self._startup_error is not None:
            thread = self._thread
            if thread is not None:
                thread.join(timeout=1)
            with self._lock:
                self._thread = None
                self._window = None
                self._window_proc = None
                self._class_name = None
                self._instance = None
                self._class_registered = False
            raise RuntimeError(f"{type(self).__name__} could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            thread, window = self._thread, self._window
            if thread is None:
                return
        if window is None:
            # The message queue is created before readiness.  A startup error
            # must not be hidden merely because no window was created yet.
            if thread.ident is not None:
                ctypes.windll.user32.PostThreadMessageW(thread.ident, self._WM_QUIT, 0, 0)
            thread.join(timeout=5)
            if not thread.is_alive():
                with self._lock:
                    self._thread = None
                    self._window_proc = None
                    self._running = False
            return
        if not ctypes.windll.user32.PostMessageW(window, self._WM_CLOSE, 0, 0):
            raise OSError(ctypes.get_last_error(), f"Could not request {type(self).__name__} shutdown.")
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError(f"{type(self).__name__} did not stop cleanly.")
        with self._lock:
            self._thread = None
            self._window = None
            self._window_proc = None
            self._class_name = None
            self._instance = None
            self._class_registered = False
            self._running = False

    def _run(self) -> None:
        user32 = ctypes.windll.user32
        try:
            user32.RegisterClassW.argtypes = [ctypes.c_void_p]
            user32.RegisterClassW.restype = ctypes.c_ushort
            user32.UnregisterClassW.argtypes = [ctypes.c_wchar_p, ctypes.c_void_p]
            user32.UnregisterClassW.restype = ctypes.c_bool
            user32.CreateWindowExW.argtypes = [
                ctypes.c_ulong, ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_ulong,
                ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
            ]
            user32.CreateWindowExW.restype = ctypes.c_void_p
            user32.DefWindowProcW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t]
            user32.DefWindowProcW.restype = ctypes.c_ssize_t
            user32.DestroyWindow.argtypes = [ctypes.c_void_p]
            user32.DestroyWindow.restype = ctypes.c_bool
            user32.PostMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t]
            user32.PostMessageW.restype = ctypes.c_bool
            kernel32 = ctypes.windll.kernel32
            kernel32.GetModuleHandleW.argtypes = [ctypes.c_wchar_p]
            kernel32.GetModuleHandleW.restype = ctypes.c_void_p
            message = ctypes.wintypes.MSG()
            user32.PeekMessageW(ctypes.byref(message), None, 0, 0, 0)
            callback_type = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)(
                ctypes.c_long, ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t
            )

            def window_proc(hwnd: int, message_id: int, wparam: int, lparam: int) -> int:
                if message_id == self._WM_CLOSE:
                    user32.DestroyWindow(hwnd)
                    return 0
                if message_id == self._WM_DESTROY:
                    user32.PostQuitMessage(0)
                    return 0
                self._handle_message(message_id, int(wparam), int(lparam))
                return user32.DefWindowProcW(hwnd, message_id, wparam, lparam)

            self._window_proc = callback_type(window_proc)
            class_name = f"ALLisOne{type(self).__name__}{id(self)}"

            class WNDCLASSW(ctypes.Structure):
                _fields_ = [("style", ctypes.c_uint), ("lpfnWndProc", ctypes.c_void_p),
                           ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int),
                           ("hInstance", ctypes.c_void_p), ("hIcon", ctypes.c_void_p),
                           ("hCursor", ctypes.c_void_p), ("hbrBackground", ctypes.c_void_p),
                           ("lpszMenuName", ctypes.c_wchar_p), ("lpszClassName", ctypes.c_wchar_p)]

            instance = kernel32.GetModuleHandleW(None)
            window_class = WNDCLASSW(0, ctypes.cast(self._window_proc, ctypes.c_void_p), 0, 0,
                                     instance, None, None, None, None, class_name)
            if not user32.RegisterClassW(ctypes.byref(window_class)):
                raise OSError(ctypes.get_last_error(), "Could not register monitor window class.")
            with self._lock:
                self._class_name = class_name
                self._instance = instance
                self._class_registered = True
            window = user32.CreateWindowExW(0, class_name, class_name, 0, 0, 0, 0, 0,
                                             ctypes.c_void_p(self._HWND_MESSAGE), None, instance, None)
            if not window:
                raise OSError(ctypes.get_last_error(), "Could not create monitor message window.")
            with self._lock:
                self._window = int(window)
            self._on_window_created(int(window))
            with self._lock:
                self._running = True
            self._ready.set()
            while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(message))
                user32.DispatchMessageW(ctypes.byref(message))
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            try:
                if self._window is not None:
                    self._on_window_stopping(self._window)
            except Exception:
                pass
            with self._lock:
                class_name = self._class_name
                instance = self._instance
                registered = self._class_registered
            if registered and class_name is not None:
                user32.UnregisterClassW(class_name, instance)
            with self._lock:
                self._running = False
                self._class_name = None
                self._instance = None
                self._class_registered = False
            self._ready.set()

    def _handle_message(self, message_id: int, wparam: int, lparam: int) -> None:
        """Translate a broadcast message in a subclass."""

    def _on_window_created(self, window: int) -> None:
        """Optionally register read-only native notifications for this window."""

    def _on_window_stopping(self, window: int) -> None:
        """Optionally release native notifications registered for this window."""
