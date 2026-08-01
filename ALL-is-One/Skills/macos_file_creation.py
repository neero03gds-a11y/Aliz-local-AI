"""Core-routed intent boundary for empty macOS file and folder creation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.file_creation_integration import MacOSFileCreationIntegration


class MacOSFileCreationAction(StrEnum):
    CREATE_FILE = "macos.files.create_file"
    CREATE_TEXT_FILE = "macos.files.create_text_file"
    CREATE_FOLDER = "macos.files.create_folder"


@dataclass(frozen=True, slots=True)
class MacOSFileCreationRequest:
    action: MacOSFileCreationAction
    target_path: str
    text: str | None = None
    source: str = "interaction"


class MacOSFileCreationSkill:
    def propose(
        self,
        core: Core,
        request: MacOSFileCreationRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File creation requests require an explicit source.")
        target = self._absent_target(request.target_path)
        parameters = {"target_path": target}
        if request.action is MacOSFileCreationAction.CREATE_TEXT_FILE:
            if request.text is None:
                raise ValueError("Text-file creation requires explicit text, including an empty string.")
            payload = core.stage_file_write_payload(
                target_path=target,
                owner_id=authentication.identity_id,
                text=request.text,
            )
            parameters.update(
                {
                    "payload_id": payload.id,
                    "payload_sha256": payload.sha256,
                    "payload_bytes": str(payload.byte_count),
                }
            )
        elif request.text is not None:
            raise ValueError("Only text-file creation accepts a text payload.")
        return core.propose_operation(
            OperationRequest(
                request.action.value,
                request.source,
                parameters,
                authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSFileCreationIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        text: str | None = None
        if consumable.approved_action.action == MacOSFileCreationAction.CREATE_TEXT_FILE.value:
            try:
                text = core.consume_file_write_payload(consumable.approved_action)
            except ValueError as error:
                result = ActionExecutionResult(
                    consumable.approved_action.id,
                    consumable.approved_action.action,
                    consumable.approved_action.capability,
                    consumable.approved_action.parameters,
                    ActionExecutionStatus.NOT_EXECUTABLE,
                    str(error),
                )
                core.record_action_execution(result)
                return consumable, result
        result = integration.execute(consumable.approved_action, text=text)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _absent_target(value: str) -> str:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("Creation target must be an absent absolute path with an existing parent.")
        return str(path)
