from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event, Thread

from Engine.config import ConfigLoader, ConfigurationError, EngineConfig
from Engine.engine import Engine, EngineState
from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus


class FakePlatform(PlatformAdapter):
    def __init__(self, fail_on_start: bool = False) -> None:
        self.fail_on_start = fail_on_start
        self.discovery_calls = 0
        self.start_calls = 0
        self.stop_calls = 0
        self.running = False
        self.started = Event()
        self.events = EventBus()

    def discover(self):
        self.discovery_calls += 1
        return {"platform": "test"}

    def start_monitor(self) -> None:
        self.start_calls += 1
        self.started.set()
        if self.fail_on_start:
            raise RuntimeError("planned startup failure")
        self.running = True

    def stop_monitor(self) -> None:
        self.stop_calls += 1
        self.running = False

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True


class TestEngine(Engine):
    def __init__(self, config: EngineConfig, platform: FakePlatform) -> None:
        super().__init__(config=config)
        self.test_platform = platform

    def _create_platform(self) -> PlatformAdapter:
        return self.test_platform


def _config(log_file: Path | None = None) -> EngineConfig:
    return EngineConfig(log_level="INFO", log_file=log_file)


def test_config_loader_returns_validated_engine_config() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        config_dir = root / "config"
        config_dir.mkdir()
        (config_dir / "engine.json").write_text(
            '{"log_level":"debug","log_file":"Logs/test.log","filesystem_watch_paths":["Workspace"],"local_ollama_enabled":true,"local_ollama_timeout_seconds":120}',
            encoding="utf-8",
        )

        config = ConfigLoader(root).load()

        assert config.log_level == "DEBUG"
        assert config.log_file == (root / "Logs" / "test.log").resolve()
        assert config.filesystem_watch_paths == ((root / "Workspace").resolve(),)
        assert config.local_ollama_enabled is True
        assert config.local_ollama_base_url == "http://127.0.0.1:11434/api"
        assert config.local_ollama_timeout_seconds == 120.0


def test_config_loader_rejects_invalid_values() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        config_dir = root / "config"
        config_dir.mkdir()
        (config_dir / "engine.json").write_text('{"log_level":"INVALID"}', encoding="utf-8")

        try:
            ConfigLoader(root).load()
        except ConfigurationError as error:
            assert "Unsupported log level" in str(error)
        else:
            raise AssertionError("Invalid configuration should have failed.")


def test_config_loader_rejects_non_loopback_ollama_when_enabled() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        config_dir = root / "config"
        config_dir.mkdir()
        (config_dir / "engine.json").write_text(
            '{"local_ollama_enabled":true,"local_ollama_base_url":"https://example.com/api"}',
            encoding="utf-8",
        )

        try:
            ConfigLoader(root).load()
        except ConfigurationError as error:
            assert "loopback" in str(error)
        else:
            raise AssertionError("Enabled local Ollama must reject a non-loopback URL.")


def test_config_loader_rejects_non_positive_ollama_timeout() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        config_dir = root / "config"
        config_dir.mkdir()
        (config_dir / "engine.json").write_text(
            '{"local_ollama_timeout_seconds":0}', encoding="utf-8"
        )

        try:
            ConfigLoader(root).load()
        except ConfigurationError as error:
            assert "timeout" in str(error)
        else:
            raise AssertionError("A non-positive local Ollama timeout must be rejected.")


def test_engine_builds_runtime_and_forwards_platform_events() -> None:
    platform = FakePlatform()
    engine = TestEngine(_config(), platform)

    runtime = engine.start()
    received = []
    unsubscribe = runtime.subscribe_events(received.append)
    platform.events.publish(PlatformEvent(source="test", category="custom", type="test.event"))
    unsubscribe()

    assert engine.state is EngineState.READY
    assert runtime.discovery_snapshot == {"platform": "test"}
    assert len(received) == 1
    engine.stop()
    assert engine.state is EngineState.STOPPED
    assert platform.stop_calls == 1


def test_engine_rolls_back_and_enters_failed_state() -> None:
    platform = FakePlatform(fail_on_start=True)
    engine = TestEngine(_config(), platform)

    try:
        engine.start()
    except RuntimeError as error:
        assert str(error) == "planned startup failure"
    else:
        raise AssertionError("Engine startup should have failed.")

    assert engine.state is EngineState.FAILED
    assert platform.stop_calls == 1


def test_engine_restarts_only_when_explicitly_requested() -> None:
    platform = FakePlatform()
    engine = TestEngine(_config(), platform)

    engine.start()
    engine.restart()

    assert engine.state is EngineState.READY
    assert platform.start_calls == 2
    assert platform.stop_calls == 1
    engine.stop()


def test_engine_can_be_explicitly_restarted_after_a_failed_start() -> None:
    platform = FakePlatform(fail_on_start=True)
    engine = TestEngine(_config(), platform)

    try:
        engine.start()
    except RuntimeError:
        pass
    platform.fail_on_start = False
    engine.restart()

    assert engine.state is EngineState.READY
    assert platform.start_calls == 2
    engine.stop()


def test_engine_run_waits_for_an_explicit_shutdown_request() -> None:
    platform = FakePlatform()
    engine = TestEngine(_config(), platform)
    thread = Thread(target=engine.run)
    thread.start()
    assert platform.started.wait(timeout=2)

    engine.request_shutdown()
    thread.join(timeout=2)

    assert not thread.is_alive()
    assert engine.state is EngineState.STOPPED
