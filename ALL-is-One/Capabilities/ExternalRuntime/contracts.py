"""Provider-neutral contracts for a future supervised agent runtime."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class AgentTask:
    capability_id: str
    objective: str
    source: str
    task_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if any(not value.strip() for value in (self.capability_id, self.objective, self.source)):
            raise ValueError("External agent tasks require capability, objective and source.")


@dataclass(frozen=True, slots=True)
class RuntimePolicyEnvelope:
    task_id: str
    approved_action_id: str | None = None
    network_allowed: bool = False
    filesystem_write_allowed: bool = False

    def __post_init__(self) -> None:
        if not self.task_id.strip():
            raise ValueError("Runtime policy envelopes require a task id.")
        if self.approved_action_id is not None or self.network_allowed is not False or self.filesystem_write_allowed is not False:
            raise ValueError("The disabled runtime cannot carry execution authority.")


@dataclass(frozen=True, slots=True)
class AgentResult:
    task_id: str
    status: str = "not_executed"
    output: str | None = None

    def __post_init__(self) -> None:
        if not self.task_id.strip() or self.status != "not_executed" or self.output is not None:
            raise ValueError("Disabled-runtime results cannot claim execution or output.")


@dataclass(frozen=True, slots=True)
class ExecutionReceipt:
    task_id: str
    executed: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.task_id.strip() or self.executed is not False or self.created_at.tzinfo is None:
            raise ValueError("Disabled-runtime receipts must be non-executed and timestamped.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {"task_id": self.task_id, "executed": False, "created_at": self.created_at.isoformat()}
        )
