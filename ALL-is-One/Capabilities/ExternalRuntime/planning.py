"""Bounded external-runtime contracts and untrusted-result validation.

This module neither dispatches a task nor issues execution authority. A future
backend still requires Core-issued single-use authorization. Structural result
validation does not authenticate a backend or prove an action happened.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import PurePosixPath
from threading import RLock
from types import MappingProxyType
from typing import Mapping


def _names(values: tuple[str, ...]) -> tuple[str, ...]:
    if not isinstance(values, (tuple, list)):
        raise ValueError("Scope collections must be tuple/list values, not strings.")
    values = tuple(values)
    if any(not isinstance(x, str) or not x.strip() for x in values) or len(values) != len(set(values)):
        raise ValueError("Scope names must be non-empty and unique.")
    return values


def _roots(values: tuple[str, ...]) -> tuple[str, ...]:
    values = _names(values)
    if any(not PurePosixPath(x).is_absolute() or ".." in PurePosixPath(x).parts or "*" in x for x in values):
        raise ValueError("File scopes require explicit absolute roots without traversal or wildcards.")
    return values


@dataclass(frozen=True, slots=True)
class RuntimeScope:
    allowed_capabilities: tuple[str, ...]
    forbidden_capabilities: tuple[str, ...] = ()
    readable_roots: tuple[str, ...] = ()
    writable_roots: tuple[str, ...] = ()
    network_hosts: tuple[str, ...] = ()
    credential_references: tuple[str, ...] = ()
    data_scope: str = "none"
    allow_subagents: bool = False
    allow_browser: bool = False
    allow_terminal: bool = False

    def __post_init__(self) -> None:
        for name in ("allowed_capabilities", "forbidden_capabilities", "network_hosts", "credential_references"):
            object.__setattr__(self, name, _names(getattr(self, name)))
        for name in ("readable_roots", "writable_roots"):
            object.__setattr__(self, name, _roots(getattr(self, name)))
        if set(self.allowed_capabilities) & set(self.forbidden_capabilities):
            raise ValueError("A capability cannot be both allowed and forbidden.")
        if not self.data_scope.strip():
            raise ValueError("An explicit data scope is required.")
        if any(type(x) is not bool for x in (self.allow_subagents, self.allow_browser, self.allow_terminal)):
            raise ValueError("Runtime switches must be booleans.")
        if any("*" in x or "/" in x or ":" in x or "@" in x or any(c.isspace() for c in x) for x in self.network_hosts):
            raise ValueError("Network scope requires host names, not URLs, credentials or wildcards.")


@dataclass(frozen=True, slots=True)
class ExternalTaskPlan:
    task_id: str
    goal: str
    structured_input: tuple[tuple[str, str], ...]
    scope: RuntimeScope
    timeout_seconds: int
    maximum_cost: float
    expected_result_fields: tuple[str, ...]
    provenance_reference: str
    approval_context_reference: str | None = None

    def __post_init__(self) -> None:
        if any(not isinstance(x, str) or not x.strip() for x in (self.task_id, self.goal, self.provenance_reference)):
            raise ValueError("A task needs identity, goal and provenance.")
        if self.approval_context_reference is not None and (not isinstance(self.approval_context_reference, str) or not self.approval_context_reference.strip()):
            raise ValueError("Approval context must be a non-empty immutable reference or None.")
        if not isinstance(self.scope, RuntimeScope):
            raise ValueError("A typed runtime scope is required.")
        if type(self.timeout_seconds) is not int or not 1 <= self.timeout_seconds <= 3600:
            raise ValueError("Task timeout must be bounded to 1..3600 seconds.")
        if isinstance(self.maximum_cost, bool) or not isinstance(self.maximum_cost, (int, float)) or not math.isfinite(self.maximum_cost) or self.maximum_cost < 0:
            raise ValueError("Cost budget must be finite and non-negative.")
        if not isinstance(self.structured_input, (tuple, list)) or any(not isinstance(x, (tuple, list)) for x in self.structured_input):
            raise ValueError("Structured input must contain explicit key/value pairs.")
        pairs = tuple(tuple(x) for x in self.structured_input)
        if any(len(x) != 2 or any(not isinstance(v, str) for v in x) or not x[0].strip() for x in pairs):
            raise ValueError("Structured input requires string key/value pairs.")
        if len({x[0] for x in pairs}) != len(pairs):
            raise ValueError("Structured input keys must be unique.")
        if len(pairs) > 128 or sum(len(k) + len(v) for k, v in pairs) > 65536:
            raise ValueError("Structured input exceeds planning limits.")
        object.__setattr__(self, "structured_input", pairs)
        object.__setattr__(self, "expected_result_fields", _names(self.expected_result_fields))

    @property
    def digest(self) -> str:
        from dataclasses import asdict
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


@dataclass(frozen=True, slots=True)
class RuntimeResultCandidate:
    task_id: str
    plan_digest: str
    backend: str
    backend_version: str
    result_fields: tuple[tuple[str, str], ...]
    reported_capabilities: tuple[str, ...] = ()
    source_references: tuple[str, ...] = ()
    artifact_references: tuple[str, ...] = ()
    receipt_references: tuple[str, ...] = ()
    errors: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if any(not isinstance(x, str) or not x.strip() for x in (self.task_id, self.plan_digest, self.backend, self.backend_version)):
            raise ValueError("Result candidates require task and backend provenance.")
        for name in ("reported_capabilities", "source_references", "artifact_references", "receipt_references", "errors"):
            object.__setattr__(self, name, _names(getattr(self, name)))
        if not isinstance(self.result_fields, (tuple, list)) or any(not isinstance(x, (tuple, list)) for x in self.result_fields):
            raise ValueError("Result fields must contain explicit key/value pairs.")
        pairs = tuple(tuple(x) for x in self.result_fields)
        if any(len(x) != 2 or any(not isinstance(v, str) for v in x) or not x[0].strip() for x in pairs):
            raise ValueError("Results require named string fields.")
        if len({x[0] for x in pairs}) != len(pairs) or sum(len(k) + len(v) for k, v in pairs) > 65536:
            raise ValueError("Result fields are duplicated or exceed limits.")
        object.__setattr__(self, "result_fields", pairs)


@dataclass(frozen=True, slots=True)
class ResultAssessment:
    task_id: str
    structurally_valid: bool
    reasons: tuple[str, ...]
    execution_verified: bool = False
    authoritative: bool = False
    canonical: bool = False

    def __post_init__(self) -> None:
        if any(x is not False for x in (self.execution_verified, self.authoritative, self.canonical)):
            raise ValueError("A structural assessment cannot establish execution or authority.")


class ResultVerifier:
    def assess(self, plan: ExternalTaskPlan, result: RuntimeResultCandidate) -> ResultAssessment:
        reasons: list[str] = []
        if result.task_id != plan.task_id or result.plan_digest != plan.digest:
            reasons.append("task_or_plan_mismatch")
        if {x[0] for x in result.result_fields} != set(plan.expected_result_fields):
            reasons.append("result_schema_mismatch")
        if not set(result.reported_capabilities) <= set(plan.scope.allowed_capabilities):
            reasons.append("capability_scope_violation")
        if set(result.reported_capabilities) & set(plan.scope.forbidden_capabilities):
            reasons.append("forbidden_capability")
        if result.errors:
            reasons.append("backend_reported_errors")
        # Receipts, sources and artifact references are claims, never proof here.
        return ResultAssessment(plan.task_id, not reasons, tuple(reasons))


class ExternalRuntimePlanningService:
    """Lifecycle/cancellation/timeout for plans only, with no backend dispatch."""

    def __init__(self, *, capacity: int = 128) -> None:
        if type(capacity) is not int or not 1 <= capacity <= 4096:
            raise ValueError("Planning capacity must be bounded.")
        self._capacity = capacity
        self._plans: dict[str, tuple[ExternalTaskPlan, datetime, str]] = {}
        self._ready = False
        self._lock = RLock()
        self.verifier = ResultVerifier()

    def start(self) -> None:
        with self._lock:
            self._ready = True

    def stop(self) -> None:
        with self._lock:
            self._plans.clear()
            self._ready = False

    def _now(self, now: datetime | None) -> datetime:
        now = now or datetime.now(timezone.utc)
        if now.tzinfo is None or now.utcoffset() is None:
            raise ValueError("Planning timestamps must be timezone aware.")
        return now

    def prepare(self, plan: ExternalTaskPlan, *, now: datetime | None = None) -> None:
        with self._lock:
            if not self._ready:
                raise RuntimeError("External planning requires a started domain.")
            if not isinstance(plan, ExternalTaskPlan):
                raise ValueError("A typed task plan is required.")
            if plan.task_id in self._plans or len(self._plans) >= self._capacity:
                raise ValueError("Duplicate task or planning capacity reached.")
            self._plans[plan.task_id] = (plan, self._now(now), "prepared")

    def status(self, task_id: str, *, now: datetime | None = None) -> str:
        with self._lock:
            if not self._ready:
                raise RuntimeError("External planning requires a started domain.")
            plan, created, status = self._plans[task_id]
            observed = self._now(now)
            if observed < created:
                raise ValueError("Time cannot precede task creation.")
            if status == "prepared" and (observed - created).total_seconds() >= plan.timeout_seconds:
                status = "expired"
                self._plans[task_id] = (plan, created, status)
            return status

    def cancel(self, task_id: str) -> None:
        with self._lock:
            if not self._ready:
                raise RuntimeError("External planning requires a started domain.")
            plan, created, _ = self._plans[task_id]
            self._plans[task_id] = (plan, created, "cancelled")

    def assess_candidate(self, result: RuntimeResultCandidate, *, now: datetime | None = None) -> ResultAssessment:
        with self._lock:
            if self.status(result.task_id, now=now) != "prepared":
                raise RuntimeError("Only a live plan can receive a result candidate.")
            return self.verifier.assess(self._plans[result.task_id][0], result)

    def diagnostic(self) -> Mapping[str, object]:
        with self._lock:
            return MappingProxyType({"state": "ready" if self._ready else "stopped",
                "plan_count": len(self._plans), "backend_connected": False,
                "execution_enabled": False, "result_validation": "structural_only"})
