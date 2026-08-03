"""Core-routed macOS regular-file copy request boundary."""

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
from Integrations.macOS.file_copying_integration import MacOSFileCopyingIntegration


@dataclass(frozen=True, slots=True)
class MacOSFileCopyingRequest:
    source_path: str
    target_path: str
    source: str = "interaction"
    copy_folder: bool = False


class MacOSFileCopyingSkill:
    def propose(
        self,
        core: Core,
        request: MacOSFileCopyingRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File-copy requests require an explicit source.")
        source = self._folder_source(request.source_path) if request.copy_folder else self._regular_source(request.source_path)
        target = self._absent_target(request.target_path)
        if request.copy_folder:
            evidence = MacOSFileCopyingIntegration.inspect_folder(source)
            action = MacOSFileCopyingIntegration.COPY_FOLDER
            evidence_parameters = {
                "source_manifest_sha256": evidence.manifest_sha256,
                "source_item_count": str(evidence.item_count),
                "source_bytes": str(evidence.byte_count),
            }
        else:
            content = source.read_bytes()
            action = MacOSFileCopyingIntegration.COPY_FILE
            evidence_parameters = {
                "source_sha256": sha256(content).hexdigest(),
                "source_bytes": str(len(content)),
            }
        return core.propose_operation(
            OperationRequest(
                action,
                request.source,
                {
                    "source_path": str(source),
                    "target_path": str(target),
                    **evidence_parameters,
                },
                authentication,
            )
        )

    def execute(
        self, core: Core, action_id: str, integration: MacOSFileCopyingIntegration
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
    def _folder_source(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.is_symlink() or not path.is_dir():
            raise ValueError("Copy source must be an existing, non-symlink directory.")
        return path.resolve()

    @staticmethod
    def _absent_target(value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("Copy target must be absent and have an existing parent.")
        return path
