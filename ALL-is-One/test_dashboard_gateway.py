from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityEntry,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)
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
        assert domains["developer_alpha_journey"]["origin"] == "unknown"
        assert domains["developer_alpha_journey"]["status"] == "not_configured"
        assert domains["developer_alpha_journey"]["details"]["release_ready"] is False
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


def test_linux_dashboard_exposes_live_payload_free_capability_evidence() -> None:
    with TemporaryDirectory() as directory:
        runtime = _engine_runtime(FakePlatform())
        runtime.discovery_snapshot["platform"]["system"] = "Linux"
        runtime.discovery_snapshot["ai"] = {
            "platform": "linux",
            "available": True,
            "runtimes": ({
                "runtime_id": "ollama", "available": True,
                "command_path": "/usr/bin/ollama",
                "endpoint": "http://127.0.0.1:11434/api",
                "endpoint_reachable": True,
                "evidence_source": "fixed_loopback_endpoint",
                "reason": "endpoint_reachable",
            },),
            "evidence": {
                "source": "linux.executable_catalog+loopback_socket",
                "observed_at": "2026-08-14T10:00:00+00:00",
            },
        }
        runtime.discovery_snapshot["voice"] = {
            "platform": "linux",
            "speech_output": {
                "available": True,
                "voices": ({
                    "voice_id": "espeak_ng:hu", "name": "Hungarian",
                    "locale": "hu_HU", "engine_id": "espeak_ng",
                },),
            },
            "speech_input": {
                "available": False, "permission": "denied",
                "microphones": ({"device_id": "private-device", "opened": False},),
                "recognizers": ({
                    "recognizer_id": "whisper", "command_path": "/usr/bin/whisper",
                },),
            },
            "credential_store": {
                "available": True, "command_path": "/usr/bin/secret-tool",
                "credential_read": False,
            },
            "evidence": {
                "source": "linux.filesystem+device_permissions",
                "observed_at": "2026-08-14T10:00:01+00:00",
            },
        }
        maturity = CapabilityMaturityRegistry((
            CapabilityMaturityEntry(
                "linux.file.open", "Linux file open", CapabilityReadiness.INTEGRATED,
                CapabilityEvidenceStatus.SELF_TESTED, ("test",), True, "Tested.",
            ),
        ))
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            capability_maturity_registry=maturity,
        )
        core.start(runtime)

        snapshot = core.describe_dashboard()
        domains = {domain["id"]: domain for domain in snapshot["domains"]}
        local_ai = domains["local_ai"]
        speech = domains["speech"]
        readiness = domains["capability_maturity"]
        integrity = domains["integrity"]
        session = domains["session"]
        encoded = str(snapshot)

        assert local_ai["origin"] == "live"
        assert local_ai["observed_at"] == "2026-08-14T10:00:00+00:00"
        assert local_ai["details"]["runtimes"][0]["runtime_id"] == "ollama"
        assert local_ai["details"]["execution_enabled"] is False
        assert speech["details"]["voice_count"] == 1
        assert speech["details"]["speech_input_permission"] == "denied"
        assert speech["details"]["audio_captured"] is False
        assert readiness["details"]["current_platform"] == "Linux"
        assert readiness["details"]["authority"] == "read_only_no_execution_authority"
        assert any(
            item["capability_id"] == "product.linux.file.open"
            and item["availability"] in {"configuration_required", "blocked"}
            for item in readiness["details"]["items"]
        )
        assert set(integrity["details"]) == {
            "technical_status", "trust_status", "manifest_version",
            "component_count", "issue_count",
        }
        assert session["source"] == "session_safety_service"
        assert session["details"]["state"] == "unknown"
        for secret in (
            "/usr/bin/ollama", "/usr/bin/whisper", "/usr/bin/secret-tool",
            "private-device", "http://127.0.0.1:11434/api", "Hungarian",
        ):
            assert secret not in encoded
        core.stop()


def test_dashboard_missing_linux_capability_evidence_is_truthfully_unknown() -> None:
    with TemporaryDirectory() as directory:
        runtime = _engine_runtime(FakePlatform())
        runtime.discovery_snapshot["platform"]["system"] = "Linux"
        runtime.discovery_snapshot["ai"] = {}
        runtime.discovery_snapshot["voice"] = {}
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(runtime)

        domains = {domain["id"]: domain for domain in core.describe_dashboard()["domains"]}

        assert domains["local_ai"]["origin"] == "unknown"
        assert domains["local_ai"]["status"] == "unavailable"
        assert domains["speech"]["origin"] == "unknown"
        assert domains["speech"]["status"] == "unavailable"
        core.stop()


def test_linux_dashboard_new_domains_follow_the_selected_display_locale() -> None:
    with TemporaryDirectory() as directory:
        runtime = _engine_runtime(FakePlatform())
        runtime.discovery_snapshot["platform"]["system"] = "Linux"
        runtime.discovery_snapshot["ai"] = {}
        runtime.discovery_snapshot["voice"] = {}
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(runtime)

        domains = {
            domain["id"]: domain
            for domain in core.describe_dashboard(locale="en-US")["domains"]
        }

        assert domains["session"]["label"] == "Session"
        assert domains["capability_maturity"]["label"] == "Capability maturity"
        assert domains["integrity"]["label"] == "Integrity"
        assert domains["local_ai"]["label"] == "Local AI"
        assert domains["speech"]["label"] == "Speech"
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
        assert domains["session"]["origin"] == "restricted"
        assert domains["session"]["status"] == "restricted"
        assert domains["session"]["source"] == "test"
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
