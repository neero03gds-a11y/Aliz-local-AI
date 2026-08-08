"""Event-driven Linux route-netlink network path monitor."""

from __future__ import annotations

import platform
import select
import socket
import struct
from collections.abc import Callable
from threading import Event, RLock, Thread
from typing import Any

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxNetworkMonitor(PlatformMonitor):
    """Publish kernel interface/address/route changes without traffic data."""

    _NETLINK_ROUTE = 0
    _GROUPS = 0x1 | 0x10 | 0x40 | 0x100 | 0x400
    _HEADER = struct.Struct("=IHHII")
    _MESSAGE_TYPES = {
        16: "interface_added_or_changed",
        17: "interface_removed",
        20: "address_added_or_changed",
        21: "address_removed",
        24: "route_added_or_changed",
        25: "route_removed",
    }

    def __init__(self) -> None:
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
        if platform.system() != "Linux":
            raise RuntimeError("LinuxNetworkMonitor can run only on Linux.")
        if not hasattr(socket, "AF_NETLINK"):
            raise RuntimeError("Route netlink is unavailable on this Linux runtime.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._stop_reader, self._stop_writer = socket.socketpair()
            self._thread = Thread(
                target=self._run,
                name="ALL-is Linux route netlink monitor",
                daemon=True,
            )
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux network monitor did not become ready.")
        if self._startup_error is not None:
            thread = self._thread
            if thread is not None:
                thread.join(timeout=1)
            self._reset_stopped_state()
            raise RuntimeError("The Linux network monitor could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            writer = self._stop_writer
            if thread is None:
                return
        if writer is not None:
            try:
                writer.send(b"x")
            except OSError:
                pass
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux network monitor did not stop cleanly.")
        self._reset_stopped_state()

    def _reset_stopped_state(self) -> None:
        with self._lock:
            for endpoint in (self._stop_reader, self._stop_writer):
                if endpoint is not None:
                    endpoint.close()
            self._stop_reader = None
            self._stop_writer = None
            self._thread = None
            self._running = False

    def _run(self) -> None:
        netlink_socket: socket.socket | None = None
        try:
            netlink_socket = socket.socket(
                socket.AF_NETLINK, socket.SOCK_RAW, self._NETLINK_ROUTE
            )
            netlink_socket.bind((0, self._GROUPS))
            stop_reader = self._stop_reader
            if stop_reader is None:
                raise RuntimeError("The network monitor stop channel is unavailable.")
            with self._lock:
                self._running = True
            self._ready.set()
            while True:
                readable, _, _ = select.select([netlink_socket, stop_reader], [], [])
                if stop_reader in readable:
                    break
                if netlink_socket in readable:
                    self._publish_datagram(netlink_socket.recv(65535))
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if netlink_socket is not None:
                netlink_socket.close()
            with self._lock:
                self._running = False
            self._ready.set()

    def _publish_datagram(self, data: bytes) -> None:
        offset = 0
        while offset + self._HEADER.size <= len(data):
            length, message_type, _flags, _sequence, _pid = self._HEADER.unpack_from(data, offset)
            if length < self._HEADER.size or offset + length > len(data):
                return
            payload = data[offset + self._HEADER.size:offset + length]
            change = self._MESSAGE_TYPES.get(message_type)
            if change is not None:
                normalized: dict[str, Any] = {"change": change}
                interface_index = self._interface_index(message_type, payload)
                if interface_index is not None:
                    normalized["interface_index"] = interface_index
                self._events.publish(
                    PlatformEvent(
                        source="linux.netlink.route",
                        category=EventCategory.NETWORK,
                        type="network.path_changed",
                        payload=normalized,
                        metadata={"scope": "network_path", "origin": "route_netlink"},
                    )
                )
            offset += (length + 3) & ~3

    @staticmethod
    def _interface_index(message_type: int, payload: bytes) -> int | None:
        if message_type in (16, 17) and len(payload) >= 8:
            return struct.unpack_from("=i", payload, 4)[0]
        if message_type in (20, 21) and len(payload) >= 8:
            return struct.unpack_from("=I", payload, 4)[0]
        return None
