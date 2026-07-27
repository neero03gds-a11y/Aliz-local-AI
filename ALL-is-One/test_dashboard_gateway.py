from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Core.task_service import TaskStatus
from test_core import FakePlatform, _constitution, _engine_runtime


def test_dashboard_gateway_exposes_only_bounded_core_read_model() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        task = core.create_task("Dashboard ellenőrzés", source="test")
        core.transition_task(task.id, TaskStatus.ACTIVE)

        snapshot = core.describe_dashboard()

        assert snapshot["schema"] == "dashboard_snapshot.v1"
        assert snapshot["overview"]["origin"] == "live"
        domains = {domain["id"]: domain for domain in snapshot["domains"]}
        assert domains["tasks"]["details"]["counts"]["active"] == 1
        assert domains["platform"]["origin"] == "live"
        assert domains["platform"]["details"]["available"]
        assert domains["monitors"]["origin"] == "unknown"
        assert domains["communication"]["origin"] == "planned"
        assert "path" not in str(snapshot)
        core.stop()


def test_dashboard_gateway_requires_a_ready_core() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))

        try:
            core.describe_dashboard()
        except RuntimeError as error:
            assert "READY" in str(error)
        else:
            raise AssertionError("Dashboard Gateway accepted a non-ready Core.")
