"""Read-only Platform-to-Core fresh-authentication capability facts."""

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Engine.runtime import EngineRuntime
from test_core import FakePlatform, _constitution, _engine_runtime


class _FreshAuthenticationPlatform(FakePlatform):
    def discover_fresh_authentication_capability(self) -> dict[str, object]:
        return {
            "available": True,
            "status": "discovered_only",
            "native_ui_started": False,
            "biometric_data_read": False,
            "password_read": False,
        }


def test_core_reports_an_honest_not_implemented_platform_capability() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        result = core.describe_fresh_authentication_capability()

        assert result["available"] is False
        assert result["status"] == "not_implemented"
        core.stop()


def test_core_returns_only_the_platform_fresh_authentication_fact() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(
            EngineRuntime(
                _engine_runtime(FakePlatform()).config,
                _FreshAuthenticationPlatform(),
                _engine_runtime(FakePlatform()).discovery_snapshot,
            )
        )

        result = core.describe_fresh_authentication_capability()

        assert result["available"] is True
        assert result["native_ui_started"] is False
        assert result["biometric_data_read"] is False
        assert result["password_read"] is False
        core.stop()
