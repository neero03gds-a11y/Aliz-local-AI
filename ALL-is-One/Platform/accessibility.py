"""Platform-neutral facts about native UI-control readiness."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class AccessibilityCapabilitySnapshot:
    platform_id: str
    observed_at: datetime
    framework_available: bool
    process_trusted: bool
    prompt_started: bool
    source: str

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Accessibility facts require platform and source.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Accessibility timestamps must be timezone-aware.")
        if self.prompt_started:
            raise ValueError("Read-only accessibility discovery cannot start a consent prompt.")

    @property
    def status(self) -> str:
        if not self.framework_available:
            return "unavailable"
        return "trusted" if self.process_trusted else "permission_required"

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "framework_available": self.framework_available,
            "process_trusted": self.process_trusted,
            "prompt_started": False,
            "status": self.status,
            "source": self.source,
        }
