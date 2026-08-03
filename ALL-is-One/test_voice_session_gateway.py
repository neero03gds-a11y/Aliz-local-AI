from datetime import datetime, timezone

from Interaction.voice_capture import VoiceTranscriptSegment
from Interaction.voice_session_gateway import VoiceSessionGateway
from test_dictation_review import _core


class FakeCapture:
    available = True

    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []
        self.items = [VoiceTranscriptSegment(1, "Első átmeneti mondat.", datetime.now(timezone.utc))]

    def start(self, *, session_id: str, locale: str) -> None:
        self.calls.append(("start", session_id))

    def pause(self, *, session_id: str) -> None:
        self.calls.append(("pause", session_id))

    def resume(self, *, session_id: str) -> None:
        self.calls.append(("resume", session_id))

    def stop(self, *, session_id: str) -> None:
        self.calls.append(("stop", session_id))

    def drain(self, *, session_id: str) -> tuple[VoiceTranscriptSegment, ...]:
        result = tuple(self.items)
        self.items.clear()
        return result


def test_voice_session_gateway_is_bounded_and_explicit(tmp_path) -> None:
    core = _core(str(tmp_path))
    gateway = VoiceSessionGateway()

    idle = gateway.status()
    assert idle["status"] == "idle"
    assert idle["captures_audio"] is False

    prepared = gateway.prepare(core, duration_seconds=1800)
    assert prepared["status"] == "prepared"
    assert prepared["captures_audio"] is False
    session_id = prepared["session"]["session_id"]

    active = gateway.transition(core, session_id=session_id, target="active")
    assert active["status"] == "active"
    paused = gateway.transition(core, session_id=session_id, target="paused")
    assert paused["status"] == "paused"
    stopped = gateway.transition(core, session_id=session_id, target="stopped")
    assert stopped["status"] == "stopped"
    assert stopped["stores_transcript"] is False
    core.stop()


def test_voice_session_gateway_rejects_parallel_or_restarted_session(tmp_path) -> None:
    core = _core(str(tmp_path))
    gateway = VoiceSessionGateway()
    prepared = gateway.prepare(core, duration_seconds=60)
    session_id = prepared["session"]["session_id"]

    assert gateway.prepare(core, duration_seconds=60)["reason"] == "voice_session_already_open"
    gateway.transition(core, session_id=session_id, target="stopped")
    restarted = gateway.transition(core, session_id=session_id, target="active")
    assert restarted["status"] == "rejected"
    core.stop()


def test_voice_capture_follows_lifecycle_and_segments_are_drained_once(tmp_path) -> None:
    core = _core(str(tmp_path))
    capture = FakeCapture()
    gateway = VoiceSessionGateway(capture=capture)
    prepared = gateway.prepare(core, duration_seconds=60)
    session_id = prepared["session"]["session_id"]

    active = gateway.transition(core, session_id=session_id, target="active")
    assert active["captures_audio"] is True
    first = gateway.drain_segments(core, session_id=session_id)
    second = gateway.drain_segments(core, session_id=session_id)
    assert [item["text"] for item in first["segments"]] == ["Első átmeneti mondat."]
    assert second["segments"] == []
    assert first["persistent_transcript"] is False

    gateway.transition(core, session_id=session_id, target="paused")
    blocked = gateway.drain_segments(core, session_id=session_id)
    assert blocked["reason"] == "voice_session_not_active"
    gateway.transition(core, session_id=session_id, target="active")
    gateway.close()
    assert gateway.status()["status"] == "stopped"
    assert [name for name, _ in capture.calls] == ["start", "pause", "resume", "stop"]
    core.stop()
