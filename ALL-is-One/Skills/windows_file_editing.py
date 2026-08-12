"""Core-routed Windows UTF-8 text replacement with recovery evidence."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from uuid import uuid4

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.windows.file_editing_integration import WindowsFileEditingIntegration


@dataclass(frozen=True, slots=True)
class WindowsFileEditingRequest:
    target_path: str
    text: str
    source: str = "interaction"


class WindowsFileEditingSkill:
    def propose(
        self,
        core: Core,
        request: WindowsFileEditingRequest,
        authentication: AuthenticationContext,
        *,
        recovery_root: Path | None = None,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File editing requests require an explicit source.")
        target = self._regular_utf8_target(request.target_path)
        if target.stat().st_size > WindowsFileEditingIntegration.DEFAULT_MAX_ORIGINAL_BYTES:
            raise ValueError("Edit target exceeds the recoverable edit size limit.")
        original = target.read_bytes()
        payload = core.stage_file_write_payload(
            target_path=str(target), owner_id=authentication.identity_id, text=request.text
        )
        recovery_base = recovery_root or Path.home() / ".all-is-one" / "recovery" / "file-edits"
        recovery_path = recovery_base / f"{uuid4().hex}-{target.name}"
        return core.propose_operation(
            OperationRequest(
                WindowsFileEditingIntegration.REPLACE_TEXT,
                request.source,
                {
                    "target_path": str(target),
                    "recovery_path": str(recovery_path),
                    "original_sha256": sha256(original).hexdigest(),
                    "original_bytes": str(len(original)),
                    "payload_id": payload.id,
                    "payload_sha256": payload.sha256,
                    "payload_bytes": str(payload.byte_count),
                },
                authentication,
            )
        )

    def execute(
        self, core: Core, action_id: str, integration: WindowsFileEditingIntegration
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        try:
            text = core.consume_file_write_payload(consumable.approved_action)
        except ValueError as error:
            result = ActionExecutionResult(
                consumable.approved_action.id, consumable.approved_action.action,
                consumable.approved_action.capability, consumable.approved_action.parameters,
                ActionExecutionStatus.NOT_EXECUTABLE, str(error),
            )
            core.record_action_execution(result)
            return consumable, result
        result = integration.execute(consumable.approved_action, text=text)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _regular_utf8_target(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.is_symlink() or not path.is_file():
            raise ValueError("Edit target must be an existing non-link regular file.")
        resolved = path.resolve()
        content = resolved.read_bytes()
        if content.startswith(b"\xef\xbb\xbf"):
            raise ValueError("UTF-8 BOM text is unsupported and will not be converted.")
        try:
            content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError("Edit target must contain valid UTF-8 text.") from error
        return resolved
