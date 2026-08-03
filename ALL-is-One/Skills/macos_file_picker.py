"""Core-routed request for one explicit native macOS file picker."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.file_picker_integration import FilePickerResult, MacOSFilePickerIntegration


class FilePickerSelectionKind(StrEnum):
    FILE = "file"
    FOLDER = "folder"
    EITHER = "either"


@dataclass(frozen=True, slots=True)
class MacOSFilePickerRequest:
    selection_kind: FilePickerSelectionKind
    authentication: AuthenticationContext
    allows_multiple: bool = False
    maximum_results: int = 1
    source: str = "interaction"


class MacOSFilePickerSkill:
    def propose(self, core: Core, request: MacOSFilePickerRequest) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File picker requests require an explicit source.")
        if not 1 <= request.maximum_results <= MacOSFilePickerIntegration.MAXIMUM_RESULTS:
            raise ValueError("File picker result limit is outside the supported range.")
        if not request.allows_multiple and request.maximum_results != 1:
            raise ValueError("A single-selection picker must request exactly one result.")
        return core.propose_operation(
            OperationRequest(
                MacOSFilePickerIntegration.ACTION,
                request.source,
                {
                    "selection_kind": request.selection_kind.value,
                    "allows_multiple": "true" if request.allows_multiple else "false",
                    "maximum_results": str(request.maximum_results),
                },
                request.authentication,
            )
        )

    @staticmethod
    def execute(
        core: Core,
        action_id: str,
        integration: MacOSFilePickerIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None, FilePickerResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        execution, result = integration.execute(consumable.approved_action)
        core.record_action_execution(execution)
        return consumable, execution, result
