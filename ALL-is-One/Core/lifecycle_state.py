"""Shared lifecycle value types; no Core or domain construction."""
from __future__ import annotations
from dataclasses import dataclass
from enum import StrEnum
from Core.decision import CoreDecision
from Platform.event import PlatformEvent


class CoreState(StrEnum):
    CREATED = "created"
    STARTING = "starting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class CoreTelemetry:
    """Ephemeral, non-persistent Core event reception state."""

    received_event_count: int
    last_event: PlatformEvent | None
    decision_count: int
    last_decision: CoreDecision | None
