"""Platform-neutral clipboard metadata that never contains clipboard payload."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ClipboardMetadataSnapshot:
    platform_id: str
    observed_at: datetime
    change_count: int
    categories: tuple[str, ...]
    has_content: bool
    source: str
    reads_content: bool = False

    _ALLOWED_CATEGORIES = frozenset({"text", "url", "file_url", "image", "rich_text", "other"})

    def __post_init__(self) -> None:
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Clipboard metadata requires platform and source.")
        if self.observed_at.tzinfo is None or self.change_count < 0:
            raise ValueError("Clipboard metadata requires a timezone-aware time and non-negative change count.")
        if self.reads_content:
            raise ValueError("Clipboard metadata discovery cannot read clipboard content.")
        if not set(self.categories).issubset(self._ALLOWED_CATEGORIES):
            raise ValueError("Clipboard metadata contains an unsupported or raw native type.")

    def as_dict(self) -> dict[str, object]:
        return {
            "platform_id": self.platform_id,
            "observed_at": self.observed_at.isoformat(),
            "change_count": self.change_count,
            "categories": self.categories,
            "has_content": self.has_content,
            "reads_content": False,
            "source": self.source,
        }
