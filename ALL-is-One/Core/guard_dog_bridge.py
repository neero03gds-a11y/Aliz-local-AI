"""Lifecycle bridge; the child owns file scans, Core owns the reaction."""
from __future__ import annotations

from collections import deque
from datetime import datetime, timezone
from threading import Event, Thread

from Security.GuardDog import GuardDog


class CoreGuardDogBridge:
    def __init__(self, *, core_lock, on_restricted):
        self._core_lock = core_lock
        self._on_restricted = on_restricted
        self._guard = None
        self._pins = None
        self._stop = Event()
        self._thread = None
        self._reported_failure = False
        self._incidents = deque(maxlen=32)

    def start(self, pins):
        """Called only after explicit binding validation, while Core lock is held."""
        copied = dict(pins)
        if self._pins is not None and copied != self._pins:
            raise ValueError('Guard Dog pins cannot change within this Core lifecycle.')
        if self._guard is None:
            self._guard = GuardDog(copied)
            self._pins = copied
        snapshot = self._guard.start()
        if snapshot.restricted:
            self._react(snapshot)
            raise RuntimeError('Guard Dog did not verify its explicit pins.')
        if self._thread is None or not self._thread.is_alive():
            self._stop = Event()
            self._thread = Thread(target=self._monitor, args=(self._guard, self._stop),
                                  name='aliz-guard-dog-monitor', daemon=True)
            self._thread.start()

    def _monitor(self, guard, stopped):
        while not stopped.wait(0.25):
            snapshot = guard.poll()
            if not snapshot.restricted:
                continue
            # Never wait indefinitely on a Core that is stopping under its own lock.
            if self._core_lock.acquire(timeout=0.05):
                try:
                    if not stopped.is_set() and self._guard is guard:
                        self._react(snapshot)
                finally:
                    self._core_lock.release()

    def _react(self, snapshot):
        if not self._reported_failure:
            self._reported_failure = True
            self._incidents.append({'reason': snapshot.reason,
                'observed_at': datetime.now(timezone.utc).isoformat(),
                'file_index': snapshot.checked_file_index})
        self._on_restricted(snapshot.reason)

    def check(self):
        if self._guard is None:
            return
        snapshot = self._guard.poll()
        if snapshot.restricted:
            self._react(snapshot)
            raise RuntimeError('Alíz Guard Dog is restricted; reviewed recovery is required.')

    def restrict_execution(self):
        if self._guard is not None:
            self._react(self._guard.restrict('execution_contract_mismatch'))

    def restrict_constitution(self):
        if self._guard is not None:
            self._react(self._guard.restrict('digest_mismatch'))

    def restore_incident(self, pins):
        copied = dict(pins)
        if self._pins is not None and self._pins != copied:
            raise ValueError('Incident pin configuration changed.')
        if self._guard is None:
            self._guard = GuardDog(copied)
            self._pins = copied
        self._guard.restrict('persisted_incident')

    def stop(self):
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=1)
            if self._thread.is_alive():
                raise RuntimeError('Guard Dog monitor could not stop.')
            self._thread = None
        if self._guard is not None:
            snapshot = self._guard.stop()
            if snapshot.running:
                raise RuntimeError('Guard Dog child could not stop.')

    def recover(self, *, pins, verify_known_good, resume_monitor: bool):
        """Core authenticates owner; same pins and independent initial scan required."""
        copied = dict(pins)
        if self._pins is not None and copied != self._pins:
            raise ValueError('Recovery cannot replace the pinned trust configuration.')
        self.stop()
        candidate = GuardDog(copied)
        snapshot = candidate.start()
        if snapshot.restricted:
            candidate.stop()
            raise RuntimeError('Known-good recovery failed its independent file scan.')
        try:
            verify_known_good()
        except Exception:
            candidate.stop()
            raise
        self._guard = candidate
        self._pins = copied
        self._reported_failure = False
        if resume_monitor:
            self.start(self._pins)
        else:
            self._guard.stop()

    def diagnostic(self):
        if self._guard is None:
            return {'state': 'unconfigured', 'running': False, 'restricted': True,
                    'reason': 'no_reviewed_binding', 'recovery_required': False,
                    'grants_authority': False, 'incidents': ()}
        return self._guard.poll().diagnostic() | {
            'incidents': tuple(dict(item) for item in self._incidents),
            'monitor_running': self._thread is not None and self._thread.is_alive(),
            'incident_log_persistent': False}
