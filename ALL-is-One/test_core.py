from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core, CoreState
from Core.decision import (
    ActionImpact,
    ApprovalStatus,
    DecisionStatus,
    EvaluationRequest,
    PolicyResult,
)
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


def test_platform_event_requires_explicit_evaluation_before_any_decision() -> None:
    with TemporaryDirectory() as directory:
        platform = FakePlatform()
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(platform))
        event = PlatformEvent(
            source="test.platform",
            category=EventCategory.CUSTOM,
            type="test.observation",
        )

        platform.events.publish(event)

        assert core.telemetry.decision_count == 0
        decision = core.evaluate(EvaluationRequest.from_platform_event(event))
        assert decision.status is DecisionStatus.NO_ACTION
        assert decision.action_proposal is None
        assert core.telemetry.decision_count == 1
        core.stop()


def test_significant_request_requires_approval_and_never_becomes_a_command() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        request = EvaluationRequest.from_user_request(
            source="test.user",
            requested_action="send_data",
            capability="network",
            impact=ActionImpact.EXTERNAL_SYSTEM,
        )

        decision = core.evaluate(request)

        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.approval_status is ApprovalStatus.REQUIRED
        assert decision.action_proposal is not None
        assert decision.action_proposal.approval_status is ApprovalStatus.REQUIRED
        assert "ALL_IS_ONE_ALKOTMANY.md#19" in decision.constitutional_references
        core.stop()


def test_missing_capability_returns_explainable_unsupported_decision() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="use_unknown_capability",
                capability="unknown",
            )
        )

        assert decision.status is DecisionStatus.UNSUPPORTED
        assert decision.action_proposal is None
        core.stop()


class RejectingPolicyEvaluator:
    def evaluate(self, _request: EvaluationRequest) -> PolicyResult:
        return PolicyResult(
            allowed=False,
            reason="The request conflicts with the adopted policy.",
            constitutional_references=("ALL_IS_ONE_ALKOTMANY.md#4",),
            constitutional_conflict=True,
        )


def test_policy_conflict_is_explainable_and_has_no_action_proposal() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            policy_evaluator=RejectingPolicyEvaluator(),
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="blocked_action",
                capability="network",
            )
        )

        assert decision.status is DecisionStatus.CONSTITUTIONAL_CONFLICT
        assert decision.action_proposal is None
        assert decision.constitutional_references == ("ALL_IS_ONE_ALKOTMANY.md#4",)
        core.stop()


class RejectingNonConstitutionalPolicyEvaluator:
    def evaluate(self, _request: EvaluationRequest) -> PolicyResult:
        return PolicyResult(False, "The request is rejected by the active policy.")


def test_policy_rejection_is_distinct_from_a_constitutional_conflict() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            policy_evaluator=RejectingNonConstitutionalPolicyEvaluator(),
        )
        core.start(_engine_runtime(FakePlatform()))

        decision = core.evaluate(
            EvaluationRequest.from_user_request(
                source="test.user",
                requested_action="disallowed_action",
                capability="network",
            )
        )

        assert decision.status is DecisionStatus.REJECTED
        assert decision.action_proposal is None
        core.stop()
