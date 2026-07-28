"""Transient, user-editable text draft produced by future speech recognition."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class DictationDraft:
    """A local UI draft, never an audit record, memory item or automatic send."""

    draft_id: str
    text: str
    created_at: datetime
    source: str = "speech_transcription"

    def __post_init__(self) -> None:
        if not self.text.strip() or self.created_at.tzinfo is None:
            raise ValueError("A dictation draft requires non-empty text and a timezone-aware timestamp.")


class DictationDraftService:
    """Create and explicitly replace transient drafts; never sends a message."""

    def create(self, text: str) -> DictationDraft:
        return DictationDraft(str(uuid4()), text.strip(), datetime.now(timezone.utc))

    def replace_text(self, draft: DictationDraft, text: str) -> DictationDraft:
        return DictationDraft(draft.draft_id, text.strip(), draft.created_at, source="user_edited")
