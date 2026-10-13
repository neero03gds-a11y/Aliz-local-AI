from dataclasses import replace
from datetime import datetime, timedelta, timezone
import importlib

import pytest

from Capabilities.ExternalRuntime.disabled import DisabledExternalRuntime, ExternalRuntimeDisabledError
from Capabilities.ExternalRuntime.planning import (
    ExternalRuntimePlanningService, ExternalTaskPlan, RuntimeScope,
    RuntimeResultCandidate,
)
from Neural.runtime import NeuralRuntime, NeuralRuntimeDisabledError
from Neural.planning import DatasetReference, DatasetSplit, NeuralPreparationPlan, ResourceEstimate


def neural_plan():
    return NeuralPreparationPlan("plan", "architecture-v1", tuple(
        DatasetReference(split.value, "v1", str(i) * 64, "hu", split, "resource-" + split.value,
                         "license-review", 10)
        for i, split in enumerate(DatasetSplit, 1)
    ), ResourceEstimate(1024, 2048, "future-runtime", "mac", "measurement"), "suite-v1")


def task():
    return ExternalTaskPlan("task", "Inspect a supplied fixture", (("input", "fixture"),),
        RuntimeScope(("fixture.inspect",)), 10, 0.0, ("summary",), "test-fixture")


def candidate(plan):
    return RuntimeResultCandidate(plan.task_id, plan.digest, "fake", "v1", (("summary", "fixture"),),
                                  ("fixture.inspect",))


def test_neural_preparation_never_activates_a_network():
    runtime = NeuralRuntime()
    with pytest.raises(RuntimeError):
        runtime.preparation.prepare(neural_plan())
    runtime.start()
    runtime.preparation.prepare(neural_plan())
    assessment = runtime.preparation.assess_resources(available_memory_bytes=100, available_disk_bytes=2048)
    assert assessment["memory_fits_estimate"] is False
    assert assessment["disk_fits_estimate"] is True
    assert assessment["activation_authorized"] is False
    assert runtime.snapshot.model_loaded is False
    with pytest.raises(NeuralRuntimeDisabledError):
        runtime.infer("szia")
    runtime.stop()
    assert runtime.preparation.diagnostic()["plan_prepared"] is False


def test_neural_splits_cannot_reuse_identical_data_or_omit_held_out_test():
    plan = neural_plan()
    with pytest.raises(ValueError, match="reused"):
        replace(plan, datasets=(plan.datasets[0], replace(plan.datasets[1], sha256=plan.datasets[0].sha256), plan.datasets[2]))
    with pytest.raises(ValueError, match="held-out"):
        replace(plan, datasets=plan.datasets[:2])


def test_runtime_candidate_is_bound_to_plan_but_never_execution_proof():
    service = ExternalRuntimePlanningService()
    service.start()
    plan = task()
    service.prepare(plan)
    assessment = service.assess_candidate(candidate(plan))
    assert assessment.structurally_valid
    assert not assessment.execution_verified and not assessment.canonical and not assessment.authoritative
    changed = replace(candidate(plan), plan_digest="0" * 64)
    assert service.assess_candidate(changed).reasons == ("task_or_plan_mismatch",)
    invalid = replace(candidate(plan), reported_capabilities=("shell.exec",))
    assert "capability_scope_violation" in service.assess_candidate(invalid).reasons
    with pytest.raises(ExternalRuntimeDisabledError):
        DisabledExternalRuntime().submit(plan)


def test_external_plan_timeout_cancel_restart_and_capacity():
    service = ExternalRuntimePlanningService(capacity=1)
    t = datetime(2026, 10, 8, tzinfo=timezone.utc)
    service.start()
    service.prepare(task(), now=t)
    with pytest.raises(ValueError):
        service.prepare(replace(task(), task_id="second"), now=t)
    assert service.status("task", now=t + timedelta(seconds=10)) == "expired"
    with pytest.raises(RuntimeError):
        service.assess_candidate(candidate(task()), now=t + timedelta(seconds=10))
    service.stop()
    service.start()
    assert service.diagnostic()["plan_count"] == 0
    service.prepare(task(), now=t)
    service.cancel("task")
    with pytest.raises(RuntimeError):
        service.assess_candidate(candidate(task()), now=t)


@pytest.mark.parametrize("kwargs", [
    {"readable_roots": ("../secrets",)}, {"writable_roots": ("/tmp/../secrets",)},
    {"network_hosts": ("https://example.com",)}, {"network_hosts": ("*.example.com",)},
    {"allowed_capabilities": ("x",), "forbidden_capabilities": ("x",)},
])
def test_external_scope_rejects_ambiguous_or_conflicting_constraints(kwargs):
    with pytest.raises(ValueError):
        RuntimeScope(**{"allowed_capabilities": (), **kwargs})


def test_domain_namespace_reuses_existing_implementation():
    from Cognition.WorkingMemory import WorkingMemoryService
    from Core.working_memory import WorkingMemoryService as ExistingWorkingMemoryService
    assert WorkingMemoryService is ExistingWorkingMemoryService
    for module in ("Cognition.WorldModel", "Cognition.Reasoning", "Cognition.Goals", "Cognition.Values",
                   "Cognition.Reflection", "Cognition.Experience", "Core.CoreKernel", "Capabilities.Registry",
                   "Capabilities.Native", "Neural.Data", "Neural.Training", "Neural.Evaluation",
                   "Capabilities.ExternalRuntime.Contracts", "Capabilities.ExternalRuntime.Verification"):
        importlib.import_module(module)


def test_plan_rejects_mutable_context_and_ambiguous_string_collections():
    with pytest.raises(ValueError):
        replace(task(), approval_context_reference=[])
    with pytest.raises(ValueError):
        RuntimeScope("abc")
    with pytest.raises(ValueError):
        replace(task(), structured_input=("ab",))
    with pytest.raises(ValueError):
        replace(candidate(task()), result_fields=("ab",))
