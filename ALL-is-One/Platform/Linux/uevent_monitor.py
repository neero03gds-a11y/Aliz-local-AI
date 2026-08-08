"""Read-only Linux kernel kobject uevent monitor."""

from __future__ import annotations

import platform
import select
import socket
from collections.abc import Callable
from threading import Event, RLock, Thread

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxUEventMonitor(PlatformMonitor):
    """Publish device and power changes without opening the affected device."""

    _NETLINK_KOBJECT_UEVENT = 15

    def __init__(self, *, include_devices: bool = True, include_power: bool = True) -> None:
        self._include_devices = include_devices
        self._include_power = include_power
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._thread: Thread | None = None
        self._stop_reader: socket.socket | None = None
        self._stop_writer: socket.socket | None = None
        self._startup_error: Exception | None = None
        self._running = False

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Linux" or not hasattr(socket, "AF_NETLINK"):
            raise RuntimeError("Linux kobject uevents are unavailable on this runtime.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._stop_reader, self._stop_writer = socket.socketpair()
            self._thread = Thread(target=self._run, name="ALL-is Linux uevent monitor", daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux uevent monitor did not become ready.")
        if self._startup_error is not None:
            error = self._startup_error
            self.stop()
            raise RuntimeError("The Linux uevent monitor could not start.") from error

    def stop(self) -> None:
        with self._lock:
            thread, writer = self._thread, self._stop_writer
            if thread is None:
                return
        if writer is not None:
            try:
                writer.send(b"x")
            except OSError:
                pass
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux uevent monitor did not stop cleanly.")
        with self._lock:
            for endpoint in (self._stop_reader, self._stop_writer):
                if endpoint is not None:
                    endpoint.close()
            self._stop_reader = self._stop_writer = None
            self._thread = None
            self._running = False

    def _run(self) -> None:
        listener: socket.socket | None = None
        try:
            listener = socket.socket(socket.AF_NETLINK, socket.SOCK_DGRAM, self._NETLINK_KOBJECT_UEVENT)
            listener.bind((0, 1))
            stop_reader = self._stop_reader
            if stop_reader is None:
                raise RuntimeError("The uevent stop channel is unavailable.")
            with self._lock:
                self._running = True
            self._ready.set()
            while True:
                readable, _, _ = select.select([listener, stop_reader], [], [])
                if stop_reader in readable:
                    break
                if listener in readable:
                    self._publish_datagram(listener.recv(65535))
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if listener is not None:
                listener.close()
            with self._lock:
                self._running = False
            self._ready.set()

    def _publish_datagram(self, data: bytes) -> None:
        fields: dict[str, str] = {}
        for item in data.decode("utf-8", errors="replace").split("\0"):
            if "=" in item:
                key, value = item.split("=", 1)
                fields[key] = value
        action, subsystem = fields.get("ACTION"), fields.get("SUBSYSTEM")
        if action not in {"add", "remove", "change", "online", "offline"} or not subsystem:
            return
        if subsystem == "power_supply":
            if self._include_power:
                self._events.publish(PlatformEvent(
                    source="linux.kobject.uevent", category=EventCategory.HARDWARE,
                    type="hardware.power_state_changed",
                    payload={"change": action, "power_supply": fields.get("POWER_SUPPLY_NAME") or fields.get("DEVNAME")},
                    metadata={"scope": "power_state", "origin": "kobject_uevent"},
                ))
            return
        if self._include_devices and action in {"add", "remove"}:
            payload = {"subsystem": subsystem}
            if fields.get("DEVTYPE"):
                payload["device_type"] = fields["DEVTYPE"]
            self._events.publish(PlatformEvent(
                source="linux.kobject.uevent", category=EventCategory.DEVICE,
                type="device.connected" if action == "add" else "device.disconnected",
                payload=payload,
                metadata={"scope": "device_connection", "origin": "kobject_uevent"},
            ))
