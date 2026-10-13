"""Model-independent preparation contracts. No model loading or training code.

The records below describe reviewed inputs and resource estimates, not runtime
permissions. Even a complete plan leaves NeuralRuntime disabled.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import math
import re
from threading import RLock
from types import MappingProxyType
from typing import Mapping


class DatasetSplit(StrEnum):
    TRAIN = "train"
    VALIDATION = "validation"
    TEST = "test"


@dataclass(frozen=True, slots=True)
class DatasetReference:
    dataset_id: str
    version: str
    sha256: str
    language: str
    split: DatasetSplit
    resource_id: str
    license_review_reference: str
    example_count: int

    def __post_init__(self) -> None:
        if any(not isinstance(x, str) or not x.strip() for x in (
            self.dataset_id, self.version, self.language, self.resource_id,
            self.license_review_reference,
        )):
            raise ValueError("Dataset references require version, language and reviewed provenance.")
        if not re.fullmatch(r"[a-f0-9]{64}", self.sha256):
            raise ValueError("Dataset references require a lowercase SHA-256 digest.")
        if not isinstance(self.split, DatasetSplit):
            raise ValueError("A declared dataset split is required.")
        if type(self.example_count) is not int or self.example_count < 1:
            raise ValueError("Dataset example count must be a positive integer.")


@dataclass(frozen=True, slots=True)
class ResourceEstimate:
    memory_bytes: int
    disk_bytes: int
    runtime: str
    device: str
    measurement_reference: str

    def __post_init__(self) -> None:
        if any(type(x) is not int or x <= 0 for x in (self.memory_bytes, self.disk_bytes)):
            raise ValueError("Resource estimates require positive byte counts.")
        if any(not x.strip() for x in (self.runtime, self.device, self.measurement_reference)):
            raise ValueError("Resource estimates require a runtime and measurement provenance.")


@dataclass(frozen=True, slots=True)
class EvaluationEvidence:
    model_digest: str
    dataset_digest: str
    test_suite_version: str
    metric: str
    value: float
    evidence_reference: str

    def __post_init__(self) -> None:
        if any(not re.fullmatch(r"[a-f0-9]{64}", x) for x in (self.model_digest, self.dataset_digest)):
            raise ValueError("Evaluation evidence must bind model and held-out data digests.")
        if any(not x.strip() for x in (self.test_suite_version, self.metric, self.evidence_reference)):
            raise ValueError("Evaluation evidence needs a named metric and provenance.")
        if isinstance(self.value, bool) or not isinstance(self.value, (int, float)) or not math.isfinite(self.value):
            raise ValueError("Evaluation metric must be finite.")


@dataclass(frozen=True, slots=True)
class NeuralPreparationPlan:
    plan_id: str
    architecture_reference: str
    datasets: tuple[DatasetReference, ...]
    resources: ResourceEstimate
    evaluation_suite_reference: str
    primary_language: str = "hu"

    def __post_init__(self) -> None:
        object.__setattr__(self, "datasets", tuple(self.datasets))
        if any(not x.strip() for x in (self.plan_id, self.architecture_reference, self.evaluation_suite_reference)):
            raise ValueError("A preparation plan needs architecture and evaluation specifications.")
        if self.primary_language != "hu" or not isinstance(self.resources, ResourceEstimate):
            raise ValueError("This milestone prepares Hungarian language reasoning first.")
        if not self.datasets or not all(isinstance(x, DatasetReference) for x in self.datasets):
            raise ValueError("A plan needs declared dataset references.")
        digests = [x.sha256 for x in self.datasets]
        if len(digests) != len(set(digests)):
            raise ValueError("Dataset contents cannot be reused across declared splits.")
        if {x.split for x in self.datasets} != set(DatasetSplit):
            raise ValueError("Train, validation and held-out test splits are all required.")
        if not any(x.language == "hu" and x.split is DatasetSplit.TRAIN for x in self.datasets):
            raise ValueError("Hungarian training data must be explicitly declared.")


class NeuralPreparationService:
    """Bounded transient planning, deliberately disconnected from activation."""

    def __init__(self) -> None:
        self._plan: NeuralPreparationPlan | None = None
        self._ready = False
        self._lock = RLock()

    def start(self) -> None:
        with self._lock:
            self._ready = True

    def stop(self) -> None:
        with self._lock:
            self._plan = None
            self._ready = False

    def prepare(self, plan: NeuralPreparationPlan) -> None:
        with self._lock:
            if not self._ready:
                raise RuntimeError("Neural preparation requires a started domain.")
            if not isinstance(plan, NeuralPreparationPlan):
                raise ValueError("A typed preparation plan is required.")
            self._plan = plan

    def assess_resources(self, *, available_memory_bytes: int, available_disk_bytes: int) -> Mapping[str, object]:
        with self._lock:
            if not self._ready or self._plan is None:
                raise RuntimeError("Resource assessment requires a prepared plan.")
            if any(type(x) is not int or x < 0 for x in (available_memory_bytes, available_disk_bytes)):
                raise ValueError("Available resources must be non-negative byte counts.")
            return MappingProxyType({
                "memory_fits_estimate": available_memory_bytes >= self._plan.resources.memory_bytes,
                "disk_fits_estimate": available_disk_bytes >= self._plan.resources.disk_bytes,
                "measured_runtime_capacity": False,
                "activation_authorized": False,
            })

    def diagnostic(self) -> Mapping[str, object]:
        with self._lock:
            return MappingProxyType({
                "state": "ready" if self._ready else "stopped",
                "plan_prepared": self._plan is not None,
                "dataset_reference_count": len(self._plan.datasets) if self._plan else 0,
                "data_loaded": False, "training_enabled": False, "inference_enabled": False,
            })
