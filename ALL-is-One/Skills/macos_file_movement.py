"""Core-routed macOS file movement request boundary."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.file_movement_integration import MacOSFileMovementIntegration


@dataclass(frozen=True, slots=True)
class MacOSFileMovementRequest:
    source_path: str
    target_path: str
    source: str = "interaction"


class MacOSFileMovementSkill:
    def propose(
        self,
        core: Core,
        request: MacOSFileMovementRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File movement requests require an explicit source.")
        source = self._existing_source(request.source_path)
        target = self._absent_target(request.target_path)
        return core.propose_operation(
            OperationRequest(
                MacOSFileMovementIntegration.MOVE,
                request.source,
                {"source_path": source, "target_path": target},
                authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSFileMovementIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _existing_source(value: str) -> str:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or not path.exists():
            raise ValueError("Move source must be an existing absolute path.")
        return str(path.resolve())

    @staticmethod
    def _absent_target(value: str) -> str:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("Move target must be absent and have an existing parent.")
        return str(path)
