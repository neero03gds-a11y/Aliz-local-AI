from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core, CoreState
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter
from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus


class FakePlatform(PlatformAdapter):
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self) -> None:
        pass

    def stop_monitor(self) -> None:
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True


def _engine_runtime(platform: FakePlatform) -> EngineRuntime:
    return EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None),
        platform=platform,
        discovery_snapshot={
            "platform": {"system": "Darwin"},
            "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}},
            "ai": {"ollama": {"command_available": True, "service_available": False}},
        },
    )


def _constitution(path: Path) -> Path:
    path.write_text("# Test Constitution\n\n**Verzió:** 1.0\n", encoding="utf-8")
    return path


def test_core_builds_constitution_aligned_runtime_and_capabilities() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))

        runtime = core.start(_engine_runtime(platform))

        assert core.state is CoreState.READY
        assert runtime.constitution.version == "1.0"
        assert runtime.capabilities.is_available("platform")
        assert runtime.capabilities.is_available("filesystem")
        assert runtime.capabilities.is_available("network")
        assert runtime.capabilities.is_available("ollama")
        core.stop()
        assert core.state is CoreState.STOPPED


def test_core_receives_events_without_interpreting_or_persisting_them() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(platform))
        event = PlatformEvent(
            source="test.platform",
            category=EventCategory.CUSTOM,
            type="test.event",
        )

        platform.events.publish(event)

        assert core.telemetry.received_event_count == 1
        assert core.telemetry.last_event == event
        core.stop()
        platform.events.publish(event)
        assert core.telemetry.received_event_count == 1


def test_core_fails_cleanly_when_constitution_is_unavailable() -> None:
    core = Core(constitution_path="/not/a/real/constitution.md")

    try:
        core.start(_engine_runtime(FakePlatform()))
    except RuntimeError:
        pass
    else:
        raise AssertionError("Core startup should fail without a Constitution.")

    assert core.state is CoreState.FAILED
