"""Core-routed Windows regular-file copy request boundary."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.windows.file_copying_integration import WindowsFileCopyingIntegration


@dataclass(frozen=True, slots=True)
class WindowsFileCopyingRequest:
    source_path: str
    target_path: str
    source: str = "interaction"


class WindowsFileCopyingSkill:
    def propose(
        self,
        core: Core,
        request: WindowsFileCopyingRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File-copy requests require an explicit source.")
        source = self._regular_source(request.source_path)
        target = self._absent_target(request.target_path)
        content = source.read_bytes()
        return core.propose_operation(
            OperationRequest(
                WindowsFileCopyingIntegration.COPY_FILE,
                request.source,
                {
                    "source_path": str(source),
                    "target_path": str(target),
                    "source_sha256": sha256(content).hexdigest(),
                    "source_bytes": str(len(content)),
                },
                authentication,
            )
        )

    def execute(
        self, core: Core, action_id: str, integration: WindowsFileCopyingIntegration
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _regular_source(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.is_symlink() or not path.is_file():
            raise ValueError("Copy source must be an existing, non-symlink regular file.")
        return path.resolve()

    @staticmethod
    def _absent_target(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("Copy target must be absent and have an existing parent.")
        return path
