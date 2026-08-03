"""Platform-neutral, read-only foreground application and window facts."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ForegroundWindowFact:
    window_id: int
    owner_pid: int
    x: float
    y: float
    width: float
    height: float
    onscreen: bool

    def __post_init__(self) -> None:
        if self.window_id <= 0 or self.owner_pid <= 0:
            raise ValueError("Foreground window identifiers must be positive.")
        if self.width < 0 or self.height < 0:
            raise ValueError("Foreground window dimensions cannot be negative.")

    def as_dict(self) -> dict[str, object]:
        return {
            "window_id": self.window_id,
            "owner_pid": self.owner_pid,
            "bounds": {
                "x": self.x,
                "y": self.y,
                "width": self.width,
                "height": self.height,
            },
            "onscreen": self.onscreen,
        }


@dataclass(frozen=True, slots=True)
class ForegroundApplicationSnapshot:
    platform_id: str
    observed_at: datetime
    pid: int
    name: str
    bundle_identifier: str | None
    activation_policy: str
    frontmost_window: ForegroundWindowFact | None
    source: str
    reads_window_content: bool = False

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.name.strip() or not self.source.strip():
            raise ValueError("Foreground application facts require platform, name and source.")
        if self.pid <= 0:
            raise ValueError("Foreground application pid must be positive.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Foreground application timestamps must be timezone-aware.")
        if self.reads_window_content:
            raise ValueError("This discovery contract cannot expose window content.")

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "application": {
                "pid": self.pid,
                "name": self.name,
                "bundle_identifier": self.bundle_identifier,
                "activation_policy": self.activation_policy,
            },
            "frontmost_window": self.frontmost_window.as_dict() if self.frontmost_window else None,
            "source": self.source,
            "reads_window_content": False,
        }
