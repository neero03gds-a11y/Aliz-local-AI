"""Generic result boundary for an Integration's one approved action attempt."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class ActionExecutionStatus(StrEnum):
    """Technical outcome reported after an Integration's one allowed attempt."""

    SUCCESS = "success"
    FAILED = "failed"
    NOT_EXECUTABLE = "not_executable"


@dataclass(frozen=True, slots=True)
class ActionExecutionResult:
    """An Integration result, never an instruction for further action."""

    approved_action_id: str
    action: str
    capability: str
    parameters: Mapping[str, str]
    status: ActionExecutionStatus
    reason: str | None = None
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.approved_action_id, self.action, self.capability)):
            raise ValueError("Execution results require an approved action, action and capability.")
        if self.occurred_at.tzinfo is None:
            raise ValueError("Execution result time must be timezone-aware.")
        if any(not key.strip() or not value.strip() for key, value in self.parameters.items()):
            raise ValueError("Execution result parameters require non-empty string keys and values.")
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))


class ActionExecutionAuditLog:
    """In-memory execution evidence; durable audit storage remains separate work."""

    def __init__(self) -> None:
        self._results: list[ActionExecutionResult] = []

    def append(self, result: ActionExecutionResult) -> None:
        self._results.append(result)

    def all(self) -> tuple[ActionExecutionResult, ...]:
        return tuple(self._results)

    def clear(self) -> None:
        self._results.clear()
