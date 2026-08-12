"""Core-routed Windows file and folder movement request boundary."""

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
from Integrations.windows.file_movement_integration import WindowsFileMovementIntegration


@dataclass(frozen=True, slots=True)
class WindowsFileMovementRequest:
    source_path: str
    target_path: str
    source: str = "interaction"


class WindowsFileMovementSkill:
    def propose(
        self,
        core: Core,
        request: WindowsFileMovementRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File movement requests require an explicit source.")
        source = self._existing_source(request.source_path)
        target = self._absent_target(request.target_path)
        parameters = {"source_path": str(source), "target_path": str(target)}
        if source.is_file():
            if source.stat().st_size > WindowsFileMovementIntegration.DEFAULT_MAX_FILE_BYTES:
                raise ValueError("Move source exceeds the file-move size limit.")
            content = source.read_bytes()
            parameters.update(
                source_sha256=sha256(content).hexdigest(), source_bytes=str(len(content))
            )
        return core.propose_operation(
            OperationRequest(
                WindowsFileMovementIntegration.MOVE,
                request.source,
                parameters,
                authentication,
            )
        )

    def execute(
        self, core: Core, action_id: str, integration: WindowsFileMovementIntegration
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _existing_source(value: str) -> Path:
        path = Path(value)
        if (
            not value.strip()
            or not path.is_absolute()
            or path.is_symlink()
            or not (path.is_file() or path.is_dir())
        ):
            raise ValueError("Move source must be an existing non-link file or folder.")
        return path.resolve()

    @staticmethod
    def _absent_target(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.is_dir():
            raise ValueError("Move target must be absent and have an existing parent folder.")
        return path
