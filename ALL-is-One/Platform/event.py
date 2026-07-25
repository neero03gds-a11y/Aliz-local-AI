"""Platform-independent event contract for ALL-is-One."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from typing import Any, Mapping
from uuid import uuid4


class EventCategory(StrEnum):
    FILE = "file"
    PROCESS = "process"
    NETWORK = "network"
    DEVICE = "device"
    HARDWARE = "hardware"
    SERVICE = "service"
    AI = "ai"
    SESSION = "session"
    CUSTOM = "custom"


class EventSeverity(StrEnum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True, slots=True)
class PlatformEvent:
    """The stable event format exchanged between Platform, EventBus and Core."""

    source: str
    category: EventCategory
    type: str
    severity: EventSeverity = EventSeverity.NORMAL
    payload: Mapping[str, Any] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)
    id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
