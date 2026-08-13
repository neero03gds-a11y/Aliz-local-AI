from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Core.dashboard_gateway import DashboardOrigin
from Core.decision import ActionImpact, EvaluationRequest
from Core.task_service import TaskStatus
from Platform.operational_snapshot import OperationalMetric, OperationalSnapshot
from test_core import FakePlatform, _configured_identity, _configured_security, _constitution, _engine_runtime


class OperationalFakePlatform(FakePlatform):
    def read_operational_snapshot(self):
        return OperationalSnapshot(
            "platform_operational_snapshot.v1",
            "macos",
            "test.aggregate",
            datetime(2026, 8, 13, 10, 0, tzinfo=timezone.utc),
            (
                OperationalMetric("cpu", "observed", 12.5, "percent", {"logical_cores": 8}),
                OperationalMetric("battery", "unknown", None, "percent"),
            ),
        )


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
        assert domains["tasks"]["details"]["items"][0]["title"] == "Dashboard ellenőrzés"
        assert domains["activity"]["details"]["decision_count"] == 0
        assert domains["activity"]["details"]["last_platform_event"] is None
        assert domains["platform"]["origin"] == "live"
        assert domains["platform"]["details"]["available"]
        assert domains["integrations"]["details"]["items"][0]["id"]
        assert domains["storage"]["details"]["record_visibility"] == "not_configured"
        assert domains["storage"]["details"]["context_review_pending"] == 0
        assert domains["owner_session"]["origin"] == "unknown"
        assert domains["owner_session"]["details"] == {"configured": False}
        assert domains["monitors"]["origin"] == "unknown"
        assert domains["communication"]["origin"] == "planned"
        assert "path" not in str(snapshot)
        core.stop()


def test_dashboard_gateway_exposes_fresh_payload_free_operational_metrics() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(OperationalFakePlatform()))

        domains = {domain["id"]: domain for domain in core.describe_dashboard()["domains"]}
        monitor = domains["monitors"]

        assert monitor["origin"] == "live"
        assert monitor["status"] == "observed"
        assert monitor["source"] == "test.aggregate"
        assert monitor["observed_at"] == "2026-08-13T10:00:00+00:00"
        assert monitor["details"] == {
            "schema": "platform_operational_snapshot.v1",
            "platform_id": "macos",
            "available_count": 1,
            "metrics": (
                {
                    "metric_id": "cpu", "status": "observed", "value": 12.5,
                    "unit": "percent", "details": {"logical_cores": 8},
                },
                {
                    "metric_id": "battery", "status": "unknown", "value": None,
                    "unit": "percent", "details": {},
                },
            ),
        }
        assert "path" not in str(monitor).casefold()
        core.stop()


def test_dashboard_origin_contract_covers_live_preview_and_future_states() -> None:
    assert {origin.value for origin in DashboardOrigin} == {
        "live", "preview", "vision", "restricted", "unknown", "planned", "error"
    }


def test_dashboard_gateway_localizes_labels_without_changing_machine_codes() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        hungarian = core.describe_dashboard()
        english = core.describe_dashboard(locale="en-US")
        hu_domains = {domain["id"]: domain for domain in hungarian["domains"]}
        en_domains = {domain["id"]: domain for domain in english["domains"]}

        assert hungarian["locale"] == "hu-HU"
        assert english["locale"] == "en-US"
        assert hu_domains["system"]["label"] == "Rendszer"
        assert en_domains["system"]["label"] == "System"
        assert hu_domains["system"]["status"] == en_domains["system"]["status"] == "ready"
        assert hu_domains["system"]["status_label"] == "Készen áll"
        assert en_domains["system"]["status_label"] == "Ready"
        core.stop()


def test_dashboard_gateway_marks_a_restricted_session_truthfully() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        core.restrict_local_session("test")

        domains = {domain["id"]: domain for domain in core.describe_dashboard()["domains"]}

        assert domains["security"]["origin"] == "restricted"
        assert domains["security"]["details"]["session_state"] == "restricted"
        core.stop()


def test_dashboard_gateway_exposes_a_redacted_pending_proposal_summary() -> None:
    with TemporaryDirectory() as directory:
        identities, authentication = _configured_identity()
        security, _ = _configured_security(identities)
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            identity_registry=identities,
            security_foundation=security,
        )
        core.start(_engine_runtime(FakePlatform()))
        core.evaluate(
            EvaluationRequest.from_user_request(
                source="test", requested_action="open", capability="applications",
                impact=ActionImpact.LOCAL, authentication=authentication,
            )
        )

        domains = {domain["id"]: domain for domain in core.describe_dashboard()["domains"]}
        proposal = domains["proposals"]["details"]["items"][0]

        assert domains["proposals"]["details"]["pending_count"] == 1
        assert proposal["action"] == "open"
        assert proposal["capability"] == "applications"
        assert "parameters" not in proposal
        assert "reason" not in proposal
        assert domains["storage"]["details"]["record_visibility"] == "owner_local"
        assert domains["storage"]["details"]["record_counts"] == {
            "state": 0, "memory": 0, "knowledge": 0,
        }
        assert domains["owner_session"]["details"] == {
            "configured": True,
            "display_name": "Test owner",
            "role": "owner",
            "recovery_plan": "not_configured",
        }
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
