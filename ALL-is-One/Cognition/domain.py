"""Narrow local-only Cognition facade.

The wrapped foundation remains the existing Core cognition service.  This
facade intentionally exposes no provider request, escalation policy or runtime
service handle, so it cannot open an alternate remote-provider path.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping, TYPE_CHECKING

if TYPE_CHECKING:
    from Core.cognition_evidence import CognitionStatement
    from Core.cognition_service import CognitionServiceBoundary, CognitionServiceSnapshot
    from Core.hybrid_cognition import HybridCognitionResult
    from Core.response_composition import ResponseLanguage


@dataclass(frozen=True, slots=True)
class LocalCognitionDomainSnapshot:
    state: str
    reason: str
    request_count: int
    provider_access_exposed: bool = False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state,
                "reason": self.reason,
                "request_count": self.request_count,
                "provider_access_exposed": self.provider_access_exposed,
            }
        )


class LocalCognitionDomain:
    """Lifecycle and deterministic/local response access only."""

    def __init__(self, boundary: CognitionServiceBoundary) -> None:
        self.__boundary = boundary

    def start(self) -> LocalCognitionDomainSnapshot:
        return self._snapshot(self.__boundary.start())

    def stop(self) -> LocalCognitionDomainSnapshot:
        return self._snapshot(self.__boundary.stop())

    @property
    def snapshot(self) -> LocalCognitionDomainSnapshot:
        return self._snapshot(self.__boundary.snapshot)

    def respond_local(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        language: ResponseLanguage | None = None,
    ) -> HybridCognitionResult:
        """Use the existing cognition foundation without escalation arguments."""
        from Core.response_composition import ResponseLanguage
        return self.__boundary.respond(statements, language=language or ResponseLanguage.HUNGARIAN)

    @staticmethod
    def _snapshot(value: CognitionServiceSnapshot) -> LocalCognitionDomainSnapshot:
        return LocalCognitionDomainSnapshot(
            value.status.value, value.reason, value.request_count
        )
