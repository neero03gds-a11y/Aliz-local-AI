"""Platform-neutral local-notification readiness facts."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class NotificationCapabilitySnapshot:
    platform_id: str
    observed_at: datetime
    framework_available: bool
    host_app_bundle_available: bool
    authorization_status: str
    prompt_started: bool
    source: str

    _STATUSES = frozenset({"not_determined", "denied", "authorized", "provisional", "ephemeral", "unknown"})

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Notification capability requires platform and source.")
        if self.observed_at.tzinfo is None or self.authorization_status not in self._STATUSES:
            raise ValueError("Notification capability returned invalid facts.")
        if self.prompt_started:
            raise ValueError("Read-only notification discovery cannot start a consent prompt.")

    @property
    def can_deliver(self) -> bool:
        return (
            self.framework_available
            and self.host_app_bundle_available
            and self.authorization_status in {"authorized", "provisional", "ephemeral"}
        )

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "framework_available": self.framework_available,
            "host_app_bundle_available": self.host_app_bundle_available,
            "authorization_status": self.authorization_status,
            "can_deliver": self.can_deliver,
            "prompt_started": False,
            "source": self.source,
        }
