"""Fail-closed external runtime: no discovery, process, network or file access."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


class ExternalRuntimeDisabledError(RuntimeError):
    """Raised for every attempted external-agent operation."""


@dataclass(frozen=True, slots=True)
class DisabledExternalRuntime:
    reason: str = "not_integrated"

    @property
    def snapshot(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": "disabled",
                "reason": self.reason,
                "network_enabled": False,
                "execution_enabled": False,
                "filesystem_write_enabled": False,
            }
        )

    def discover(self) -> tuple[object, ...]:
        return ()

    def submit(self, *_: object, **__: object) -> None:
        raise ExternalRuntimeDisabledError("External agent runtimes are not integrated.")

    cancel = submit
    status = submit
    result = submit
