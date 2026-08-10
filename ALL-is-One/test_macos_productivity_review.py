from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Integrations.macOS.clipboard_read_integration import (
    ClipboardReadResult,
    MacOSClipboardReadIntegration,
)
from Integrations.macOS.clipboard_write_integration import (
    ClipboardWriteResult,
    MacOSClipboardWriteIntegration,
)
from Integrations.macOS.calendar_read_integration import (
    CalendarEventResult,
    CalendarReadResult,
    MacOSCalendarReadIntegration,
)
from Integrations.macOS.calendar_create_integration import (
    CalendarCreateResult,
    MacOSCalendarCreateIntegration,
)
from Interaction.action_review import ActionReviewStatus
from Interaction.macos_productivity_review import MacOSProductivityReviewService
from test_action_review import _ready_core


def test_productivity_review_reads_clipboard_only_after_explicit_approval() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        core.resume_local_session("test")
        reads: list[tuple[int, int]] = []

        def read(change_count: int, maximum_bytes: int) -> ClipboardReadResult:
            reads.append((change_count, maximum_bytes))
            return ClipboardReadResult("teszt", 5, change_count)

        service = MacOSProductivityReviewService(
            clipboard_read=MacOSClipboardReadIntegration(
                attempt=read, platform_name="Darwin"
            )
        )

        proposal = service.propose(core, action="macos.clipboard.read_text")

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert reads == []
        executed = service.approve_and_execute(core, proposal.decision_id or "")
        assert executed.status is ActionReviewStatus.EXECUTED
        assert executed.result == {"text": "teszt", "byte_count": 5}
        assert reads == [(7, 16_384)]
        core.stop()


def test_productivity_review_never_exposes_staged_clipboard_text_in_proposal() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        core.resume_local_session("test")
        writes: list[str] = []
        service = MacOSProductivityReviewService(
            clipboard_write=MacOSClipboardWriteIntegration(
                attempt=lambda expected, payload: (
                    writes.append(payload.decode("utf-8"))
                    or ClipboardWriteResult(expected + 1, len(payload))
                ),
                platform_name="Darwin",
            )
        )

        proposal = service.propose(
            core, action="macos.clipboard.write_text", text="nem kerülhet auditba"
        )

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert "nem kerülhet auditba" not in str(proposal.parameters)
        assert writes == []
        executed = service.approve_and_execute(core, proposal.decision_id or "")
        assert executed.status is ActionReviewStatus.EXECUTED
        assert writes == ["nem kerülhet auditba"]
        core.stop()


def test_productivity_review_returns_calendar_payload_only_after_approval() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        core.resume_local_session("test")
        now = datetime.now(timezone.utc).replace(microsecond=0)
        reads: list[int] = []

        def read(start, end, maximum, authorization):
            reads.append(maximum)
            return CalendarReadResult((
                CalendarEventResult("event-1", "Teszt", now, now + timedelta(hours=1), False, "Saját"),
            ))

        service = MacOSProductivityReviewService(
            calendar_read=MacOSCalendarReadIntegration(attempt=read, platform_name="Darwin")
        )
        proposal = service.propose(
            core,
            action="macos.calendar.read_events",
            start_at=now.isoformat(),
            end_at=(now + timedelta(days=1)).isoformat(),
            maximum_results=10,
        )

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert reads == []
        executed = service.approve_and_execute(core, proposal.decision_id or "")
        assert executed.status is ActionReviewStatus.EXECUTED
        assert executed.result["events"][0]["title"] == "Teszt"
        assert reads == [10]
        core.stop()


def test_productivity_review_keeps_calendar_event_payload_out_of_proposal() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        core.resume_local_session("test")
        now = datetime.now(timezone.utc).replace(microsecond=0)
        created: list[str] = []
        service = MacOSProductivityReviewService(
            calendar_create=MacOSCalendarCreateIntegration(
                attempt=lambda event, authorization: (
                    created.append(str(event["title"])) or CalendarCreateResult("event-new")
                ),
                platform_name="Darwin",
            )
        )
        event = {
            "title": "Személyes próba",
            "start_at": now.isoformat(),
            "end_at": (now + timedelta(hours=1)).isoformat(),
        }
        proposal = service.propose(
            core, action="macos.calendar.create_event", event=event
        )

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert "Személyes próba" not in str(proposal.parameters)
        assert created == []
        executed = service.approve_and_execute(core, proposal.decision_id or "")
        assert executed.status is ActionReviewStatus.EXECUTED
        assert executed.result == {"event_id": "event-new"}
        assert created == ["Személyes próba"]
        core.stop()
