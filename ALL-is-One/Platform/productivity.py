"""Platform-neutral readiness facts for native productivity applications."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ProductivityServiceCapability:
    service_id: str
    framework_available: bool
    application_available: bool
    authorization_status: str

    _SERVICE_IDS = frozenset({"calendar", "reminders", "contacts", "mail"})
    _STATUSES = frozenset({
        "not_determined", "restricted", "denied", "authorized",
        "full_access", "write_only", "not_applicable", "unknown",
    })

    def __post_init__(self) -> None:
        if self.service_id not in self._SERVICE_IDS:
            raise ValueError("Unknown productivity service.")
        if self.authorization_status not in self._STATUSES:
            raise ValueError("Unknown productivity authorization status.")

    def as_dict(self) -> dict[str, object]:
        return {
            "service_id": self.service_id,
            "framework_available": self.framework_available,
            "application_available": self.application_available,
            "authorization_status": self.authorization_status,
        }


@dataclass(frozen=True, slots=True)
class ProductivityCapabilitySnapshot:
    platform_id: str
    observed_at: datetime
    services: tuple[ProductivityServiceCapability, ...]
    reads_content: bool
    prompt_started: bool
    source: str

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Productivity capability requires platform and source.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Productivity capability timestamps must be timezone-aware.")
        if self.reads_content or self.prompt_started:
            raise ValueError("Readiness discovery cannot read content or start a prompt.")
        identifiers = tuple(service.service_id for service in self.services)
        if identifiers != ("calendar", "reminders", "contacts", "mail"):
            raise ValueError("Productivity services must be complete and deterministic.")

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "services": [service.as_dict() for service in self.services],
            "reads_content": False,
            "prompt_started": False,
            "source": self.source,
        }
