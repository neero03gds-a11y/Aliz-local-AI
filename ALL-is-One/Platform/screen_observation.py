"""Platform-neutral facts about screen-observation readiness."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ScreenObservationCapabilitySnapshot:
    """Content-free permission facts; never a captured frame or window title."""

    platform_id: str
    observed_at: datetime
    framework_available: bool
    screen_recording_authorized: bool
    reads_content: bool
    prompt_started: bool
    source: str

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Screen-observation facts require platform and source.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Screen-observation timestamps must be timezone-aware.")
        if self.reads_content:
            raise ValueError("Readiness discovery cannot read screen content.")
        if self.prompt_started:
            raise ValueError("Readiness discovery cannot start a consent prompt.")

    @property
    def status(self) -> str:
        if not self.framework_available:
            return "unavailable"
        return "authorized" if self.screen_recording_authorized else "permission_required"

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "framework_available": self.framework_available,
            "screen_recording_authorized": self.screen_recording_authorized,
            "reads_content": False,
            "prompt_started": False,
            "status": self.status,
            "source": self.source,
        }
