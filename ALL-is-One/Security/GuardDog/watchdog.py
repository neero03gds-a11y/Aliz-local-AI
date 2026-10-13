"""Mac/POSIX supervisor for one isolated-interpreter child; no AI or network I/O."""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from threading import RLock
from time import monotonic, sleep
from typing import Mapping


@dataclass(frozen=True, slots=True)
class GuardDogSnapshot:
    state: str
    reason: str
    running: bool
    restricted: bool
    recovery_required: bool
    file_count: int
    checked_file_index: int | None
    heartbeat_age_seconds: float | None
    sequence: int

    def diagnostic(self) -> dict[str, object]:
        return {name: getattr(self, name) for name in self.__dataclass_fields__} | {
            'separate_process': True, 'os_sandbox_isolation': False,
            'signature_verified': False, 'repairs_files': False,
            'grants_authority': False, 'observes_os_execution': False}


class GuardDog:
    REASONS = {'matching_pins', 'invalid_file', 'scan_limit', 'file_changed_during_read',
               'digest_mismatch', 'missing_file', 'unreadable_file'}

    def __init__(self, pinned_files: Mapping[str, str], *, interval_seconds: float = 0.25,
                 heartbeat_timeout_seconds: float = 2.0, startup_timeout_seconds: float = 2.0):
        if not isinstance(pinned_files, Mapping) or not 1 <= len(pinned_files) <= 32:
            raise ValueError('One to 32 explicitly pinned files required.')
        pins = []
        for path, digest in pinned_files.items():
            if (type(path) is not str or not Path(path).is_absolute() or len(path) > 4096
                    or '\x00' in path or any(c in path for c in '*?[]')
                    or type(digest) is not str or len(digest) != 64
                    or any(c not in '0123456789abcdef' for c in digest)):
                raise ValueError('Absolute paths and explicit lowercase SHA-256 pins required.')
            pins.append((os.path.abspath(path), digest))
        if len({p for p, _ in pins}) != len(pins):
            raise ValueError('Duplicate normalized paths.')
        for number in (interval_seconds, heartbeat_timeout_seconds, startup_timeout_seconds):
            if type(number) not in (int, float) or not math.isfinite(number):
                raise ValueError('Finite bounded timing required.')
        if not (0.1 <= interval_seconds <= 10 and 2 * interval_seconds <= heartbeat_timeout_seconds <= 30
                and 0.1 <= startup_timeout_seconds <= 2):
            raise ValueError('Invalid watchdog timing limits.')
        self._pins = tuple(pins)
        self._interval = interval_seconds
        self._timeout = heartbeat_timeout_seconds
        self._startup_timeout = startup_timeout_seconds
        self._lock = RLock()
        self._process = None
        self._buffer = b''
        self._last_checked = None
        self._sequence = 0
        self._failure = None
        self._file_index = None
        self._state = 'stopped'

    def restrict(self, reason: str = 'execution_contract_mismatch') -> GuardDogSnapshot:
        with self._lock:
            if reason not in self.REASONS | {'execution_contract_mismatch', 'startup_failed',
                    'startup_timeout', 'worker_exited', 'heartbeat_timeout', 'invalid_report', 'shutdown_failed',
                    'persisted_incident'}:
                raise ValueError('Unknown watchdog reason.')
            if reason == 'matching_pins':
                raise ValueError('A matching file is not an incident.')
            if self._failure is None:
                self._failure = reason
            return self._snapshot()

    def start(self) -> GuardDogSnapshot:
        with self._lock:
            if self._failure is not None or self._state != 'stopped':
                return self.poll()
            if os.name != 'posix':
                return self.restrict('startup_failed')
            config = json.dumps({'pins': self._pins, 'interval': self._interval,
                                 'parent_pid': os.getpid()}, separators=(',', ':')).encode()
            if len(config) > 65536:
                raise ValueError('Watchdog configuration is too large.')
            self._state = 'starting'
            self._last_checked, self._sequence, self._buffer = None, 0, b''
            try:
                deadline = monotonic() + self._startup_timeout
                self._process = subprocess.Popen(
                    [sys.executable, '-I', '-S', '-u', str(Path(__file__).with_name('worker.py'))],
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                    env={}, close_fds=True)
                os.set_blocking(self._process.stdout.fileno(), False)
                os.set_blocking(self._process.stdin.fileno(), False)
                sent = 0
                while sent < len(config):
                    if monotonic() >= deadline:
                        self.restrict('startup_timeout')
                        self.stop()
                        return self._snapshot()
                    try:
                        sent += os.write(self._process.stdin.fileno(), config[sent:])
                    except BlockingIOError:
                        sleep(0.01)
                self._process.stdin.close()
                while monotonic() < deadline:
                    snapshot = self.poll()
                    if self._failure is not None or self._last_checked is not None:
                        if not snapshot.restricted:
                            self._state = 'running'
                        else:
                            self.stop()
                        return self._snapshot()
                    sleep(0.01)
                self.restrict('startup_timeout')
            except (OSError, ValueError):
                self.restrict('startup_failed')
            self.stop()
            return self._snapshot()

    def _report(self, data: bytes) -> None:
        value = json.loads(data)
        if type(value) is not dict or set(value) != {'version', 'sequence', 'checked', 'ok', 'reason', 'file_index'}:
            raise ValueError('Invalid report fields.')
        now = monotonic()
        checked = value['checked']
        index = value['file_index']
        if (type(value['version']) is not int or value['version'] != 1
                or type(value['sequence']) is not int or value['sequence'] != self._sequence + 1
                or type(checked) not in (int, float) or not math.isfinite(checked)
                or checked > now or now - checked > self._timeout
                or (self._last_checked is not None and checked < self._last_checked)
                or type(value['ok']) is not bool or value['reason'] not in self.REASONS
                or (index is not None and (type(index) is not int or not 0 <= index < len(self._pins)))
                or (value['ok'] != (value['reason'] == 'matching_pins'))
                or (value['ok'] and index is not None)):
            raise ValueError('Invalid report values.')
        self._sequence = value['sequence']
        self._last_checked = checked
        if not value['ok']:
            if self._failure is None:
                self._file_index = index
            self.restrict(value['reason'])

    def poll(self) -> GuardDogSnapshot:
        with self._lock:
            process = self._process
            if process is None or self._state == 'stopped':
                return self._snapshot()
            try:
                # Bounded drain; timestamps prevent queued old reports masking a hung child.
                for _ in range(16):
                    try:
                        chunk = os.read(process.stdout.fileno(), 4096)
                    except BlockingIOError:
                        break
                    if not chunk:
                        break
                    self._buffer += chunk
                    if len(self._buffer) > 8192:
                        raise ValueError('Report buffer limit.')
                    while b'\n' in self._buffer:
                        line, self._buffer = self._buffer.split(b'\n', 1)
                        if len(line) > 1024:
                            raise ValueError('Report length limit.')
                        self._report(line)
                if process.poll() is not None:
                    self.restrict('worker_exited')
                elif self._last_checked is not None and monotonic() - self._last_checked > self._timeout:
                    self.restrict('heartbeat_timeout')
            except (OSError, ValueError, TypeError, KeyError, RecursionError):
                self.restrict('invalid_report')
            return self._snapshot()

    def stop(self) -> GuardDogSnapshot:
        with self._lock:
            if self._state != 'stopped':
                self.poll()
            process = self._process
            if process is not None:
                try:
                    if process.poll() is None:
                        process.terminate()
                        try:
                            process.wait(timeout=1)
                        except subprocess.TimeoutExpired:
                            process.kill()
                            process.wait(timeout=1)
                except (OSError, subprocess.TimeoutExpired):
                    self.restrict('shutdown_failed')
                    return self._snapshot()  # Keep the handle if cleanup could not complete.
                for stream in (process.stdin, process.stdout):
                    if stream is not None:
                        stream.close()
            self._process = None
            self._state = 'stopped'
            self._buffer = b''
            return self._snapshot()

    def _snapshot(self) -> GuardDogSnapshot:
        running = self._process is not None and self._process.poll() is None
        healthy = running and self._last_checked is not None and self._failure is None
        return GuardDogSnapshot(self._state, self._failure or ('matching_pins' if healthy else 'not_monitoring'),
            running, not healthy, self._failure is not None, len(self._pins), self._file_index,
            None if self._last_checked is None else max(0.0, monotonic() - self._last_checked), self._sequence)
