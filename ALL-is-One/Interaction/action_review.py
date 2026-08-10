"""Human-visible review of a narrowly scoped macOS Use action.

Interaction coordinates an explicit user request with the public Core and Skill
boundaries.  It never creates an authentication context, decides policy or
calls a macOS API directly: the Skill proposes through the Core, and the
Integration receives only a Core-consumed ApprovedAction.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Mapping

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.decision import CoreDecision, DecisionStatus
from Core.core import Core
from Core.Identity.identity import AuthenticationContext
from Integrations.macOS.use_integration import MacOSUseIntegration
from Integrations.macOS.application_lifecycle_integration import MacOSApplicationLifecycleIntegration
from Integrations.macOS.window_management_integration import MacOSWindowManagementIntegration
from Integrations.macOS.file_disposition_integration import MacOSFileDispositionIntegration
from Integrations.macOS.file_creation_integration import MacOSFileCreationIntegration
from Integrations.macOS.file_copying_integration import MacOSFileCopyingIntegration
from Integrations.macOS.file_movement_integration import MacOSFileMovementIntegration
from Integrations.macOS.file_editing_integration import MacOSFileEditingIntegration
from Integrations.macOS.file_picker_integration import FilePickerResult, MacOSFilePickerIntegration
from Integrations.windows.use_integration import WindowsUseIntegration
from Skills.macos_use import MacOSUseAction, MacOSUseRequest, MacOSUseSkill
from Skills.macos_application_lifecycle import MacOSApplicationLifecycleSkill
from Skills.macos_window_management import (
    MacOSWindowAction,
    MacOSWindowManagementSkill,
    MacOSWindowRequest,
)
from Skills.macos_file_disposition import (
    MacOSFileDispositionAction,
    MacOSFileDispositionRequest,
    MacOSFileDispositionSkill,
)
from Skills.macos_file_creation import (
    MacOSFileCreationAction,
    MacOSFileCreationRequest,
    MacOSFileCreationSkill,
)
from Skills.macos_file_copying import MacOSFileCopyingRequest, MacOSFileCopyingSkill
from Skills.macos_file_movement import MacOSFileMovementRequest, MacOSFileMovementSkill
from Skills.macos_file_editing import MacOSFileEditingRequest, MacOSFileEditingSkill
from Skills.macos_file_picker import (
    FilePickerSelectionKind,
    MacOSFilePickerRequest,
    MacOSFilePickerSkill,
)
from Skills.windows_use import WindowsUseAction, WindowsUseRequest, WindowsUseSkill


class ActionReviewStatus(StrEnum):
    """User-facing, non-authoritative state of one review interaction."""

    PROPOSED = "proposed"
    REJECTED = "rejected"
    EXECUTED = "executed"
    FAILED = "failed"
    UNAVAILABLE = "unavailable"


@dataclass(frozen=True, slots=True)
class ActionReviewResponse:
    """A renderable result with no hidden action capability."""

    status: ActionReviewStatus
    human_message: str
    decision_id: str | None = None
    action: str | None = None
    capability: str | None = None
    parameters: Mapping[str, object] | None = None
    reason: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "status": self.status.value,
            "human_message": self.human_message,
            "decision_id": self.decision_id,
            "action": self.action,
            "capability": self.capability,
            "parameters": dict(self.parameters or {}),
            "reason": self.reason,
        }


@dataclass(frozen=True, slots=True)
class _OwnerContext:
    """Private authentication result; the raw context never reaches the UI."""

    status: ActionReviewStatus
    human_message: str
    reason: str | None = None
    authentication: AuthenticationContext | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "status": self.status.value,
            "human_message": self.human_message,
            "reason": self.reason,
            "assurance": self.authentication.assurance.name.lower() if self.authentication else None,
        }


class MacOSActionReviewService:
    """Review bounded macOS use, foreground-window and normal-quit actions."""

    _ACTIONS = {
        MacOSUseAction.REVEAL_IN_FINDER.value: (MacOSUseAction.REVEAL_IN_FINDER, "Megmutatás a Finderben"),
        MacOSUseAction.OPEN_DOCUMENT.value: (MacOSUseAction.OPEN_DOCUMENT, "Dokumentum megnyitása"),
        MacOSUseAction.OPEN_APPLICATION.value: (MacOSUseAction.OPEN_APPLICATION, "Alkalmazás megnyitása"),
        MacOSWindowAction.MINIMIZE.value: (MacOSWindowAction.MINIMIZE, "Aktív ablak minimalizálása"),
        MacOSWindowAction.RESTORE.value: (MacOSWindowAction.RESTORE, "Aktív ablak visszaállítása"),
        MacOSWindowAction.SET_BOUNDS.value: (MacOSWindowAction.SET_BOUNDS, "Aktív ablak áthelyezése és méretezése"),
        MacOSWindowAction.ENTER_FULLSCREEN.value: (MacOSWindowAction.ENTER_FULLSCREEN, "Teljes képernyő bekapcsolása"),
        MacOSWindowAction.EXIT_FULLSCREEN.value: (MacOSWindowAction.EXIT_FULLSCREEN, "Teljes képernyő kikapcsolása"),
        "macos.application.quit": ("macos.application.quit", "Aktív alkalmazás szabályos bezárása"),
        MacOSFileDispositionAction.TRASH.value: (MacOSFileDispositionAction.TRASH, "Áthelyezés a Kukába"),
        MacOSFileDispositionAction.RESTORE.value: (MacOSFileDispositionAction.RESTORE, "Visszaállítás a Kukából"),
        MacOSFileCreationAction.CREATE_FILE.value: (MacOSFileCreationAction.CREATE_FILE, "Üres fájl létrehozása"),
        MacOSFileCreationAction.CREATE_TEXT_FILE.value: (MacOSFileCreationAction.CREATE_TEXT_FILE, "Szövegfájl létrehozása"),
        MacOSFileCreationAction.CREATE_FOLDER.value: (MacOSFileCreationAction.CREATE_FOLDER, "Mappa létrehozása"),
        MacOSFileCopyingIntegration.COPY_FILE: (MacOSFileCopyingIntegration.COPY_FILE, "Fájl másolása"),
        MacOSFileCopyingIntegration.COPY_FOLDER: (MacOSFileCopyingIntegration.COPY_FOLDER, "Mappa másolása"),
        MacOSFileMovementIntegration.MOVE: (MacOSFileMovementIntegration.MOVE, "Fájl vagy mappa áthelyezése"),
        MacOSFileEditingIntegration.REPLACE_TEXT: (MacOSFileEditingIntegration.REPLACE_TEXT, "Szövegfájl ellenőrzött módosítása"),
        MacOSFilePickerIntegration.ACTION: (MacOSFilePickerIntegration.ACTION, "Fájl vagy mappa kiválasztása"),
    }

    def __init__(
        self,
        *,
        skill: MacOSUseSkill | None = None,
        integration: MacOSUseIntegration | None = None,
        window_skill: MacOSWindowManagementSkill | None = None,
        window_integration: MacOSWindowManagementIntegration | None = None,
        lifecycle_skill: MacOSApplicationLifecycleSkill | None = None,
        lifecycle_integration: MacOSApplicationLifecycleIntegration | None = None,
        file_disposition_skill: MacOSFileDispositionSkill | None = None,
        file_disposition_integration: MacOSFileDispositionIntegration | None = None,
        file_creation_skill: MacOSFileCreationSkill | None = None,
        file_creation_integration: MacOSFileCreationIntegration | None = None,
        file_copying_skill: MacOSFileCopyingSkill | None = None,
        file_copying_integration: MacOSFileCopyingIntegration | None = None,
        file_movement_skill: MacOSFileMovementSkill | None = None,
        file_movement_integration: MacOSFileMovementIntegration | None = None,
        file_editing_skill: MacOSFileEditingSkill | None = None,
        file_editing_integration: MacOSFileEditingIntegration | None = None,
        file_editing_recovery_root: Path | None = None,
        file_picker_skill: MacOSFilePickerSkill | None = None,
        file_picker_integration: MacOSFilePickerIntegration | None = None,
    ) -> None:
        self._skill = skill or MacOSUseSkill()
        self._integration = integration or MacOSUseIntegration()
        self._window_skill = window_skill or MacOSWindowManagementSkill()
        self._window_integration = window_integration or MacOSWindowManagementIntegration()
        self._lifecycle_skill = lifecycle_skill or MacOSApplicationLifecycleSkill()
        self._lifecycle_integration = lifecycle_integration or MacOSApplicationLifecycleIntegration()
        self._file_disposition_skill = file_disposition_skill or MacOSFileDispositionSkill()
        self._file_disposition_integration = file_disposition_integration or MacOSFileDispositionIntegration()
        self._file_creation_skill = file_creation_skill or MacOSFileCreationSkill()
        self._file_creation_integration = file_creation_integration or MacOSFileCreationIntegration()
        self._file_copying_skill = file_copying_skill or MacOSFileCopyingSkill()
        self._file_copying_integration = file_copying_integration or MacOSFileCopyingIntegration()
        self._file_movement_skill = file_movement_skill or MacOSFileMovementSkill()
        self._file_movement_integration = file_movement_integration or MacOSFileMovementIntegration()
        self._file_editing_skill = file_editing_skill or MacOSFileEditingSkill()
        self._file_editing_integration = file_editing_integration or MacOSFileEditingIntegration()
        self._file_editing_recovery_root = file_editing_recovery_root
        self._file_picker_skill = file_picker_skill or MacOSFilePickerSkill()
        self._file_picker_integration = file_picker_integration or MacOSFilePickerIntegration()

    def catalog(self, core: Core) -> dict[str, object]:
        """Return fixed action choices and Core-discovered application choices only."""
        authentication = self._authentication(core)
        applications: list[dict[str, str]] = []
        capability = core.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        for item in catalog:
            path = item.get("path") if isinstance(item, Mapping) else None
            name = item.get("name") if isinstance(item, Mapping) else None
            if isinstance(path, str) and isinstance(name, str) and path.endswith(".app"):
                applications.append({"name": name, "path": path})
        return {
            "actions": tuple(
                {"id": action.value if isinstance(action, StrEnum) else action, "label": label}
                for action, label in self._ACTIONS.values()
            ),
            "applications": tuple(applications),
            "owner_context": authentication.as_dict(),
        }

    def propose(
        self,
        core: Core,
        *,
        action: str,
        target_path: str | None = None,
        application_path: str | None = None,
        target_bounds: tuple[float, float, float, float] | None = None,
        trash_path: str | None = None,
        restore_path: str | None = None,
        source_path: str | None = None,
        text: str | None = None,
        selection_kind: str | None = None,
        allows_multiple: bool = False,
        maximum_results: int = 1,
    ) -> ActionReviewResponse:
        """Ask the Core for a proposal; no Integration is contacted here."""
        selected = self._ACTIONS.get(action)
        if selected is None:
            return self._failed("Ez a macOS-művelet nem támogatott.")
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(
                authentication.status,
                authentication.human_message,
                reason=authentication.reason,
            )
        action_kind, label = selected
        try:
            if isinstance(action_kind, MacOSUseAction):
                if target_bounds is not None:
                    raise ValueError("Ez a macOS-művelet nem fogad ablakgeometriát.")
                decision = self._skill.propose(
                    core,
                    MacOSUseRequest(
                        action_kind,
                        target_path=target_path,
                        application_path=application_path,
                        source="local_web_action_review",
                    ),
                    authentication.authentication,
                )
            elif isinstance(action_kind, MacOSFileDispositionAction):
                if target_bounds is not None:
                    raise ValueError("A fájlművelet nem fogad ablakgeometriát.")
                decision = self._file_disposition_skill.propose(
                    core,
                    MacOSFileDispositionRequest(
                        action_kind,
                        target_path=target_path,
                        trash_path=trash_path,
                        restore_path=restore_path,
                        source="local_web_action_review",
                    ),
                    authentication.authentication,
                )
            elif isinstance(action_kind, MacOSFileCreationAction):
                if target_path is None:
                    raise ValueError("A létrehozáshoz hiányzik a pontos célútvonal.")
                decision = self._file_creation_skill.propose(
                    core,
                    MacOSFileCreationRequest(
                        action_kind,
                        target_path,
                        text=text,
                        source="local_web_action_review",
                    ),
                    authentication.authentication,
                )
            elif action_kind in {
                MacOSFileCopyingIntegration.COPY_FILE,
                MacOSFileCopyingIntegration.COPY_FOLDER,
            }:
                if source_path is None or target_path is None:
                    raise ValueError("A másoláshoz pontos forrás- és célútvonal szükséges.")
                decision = self._file_copying_skill.propose(
                    core,
                    MacOSFileCopyingRequest(
                        source_path,
                        target_path,
                        source="local_web_action_review",
                        copy_folder=action_kind == MacOSFileCopyingIntegration.COPY_FOLDER,
                    ),
                    authentication.authentication,
                )
            elif action_kind == MacOSFileMovementIntegration.MOVE:
                if source_path is None or target_path is None:
                    raise ValueError("Az áthelyezéshez pontos forrás- és célútvonal szükséges.")
                decision = self._file_movement_skill.propose(
                    core,
                    MacOSFileMovementRequest(
                        source_path,
                        target_path,
                        source="local_web_action_review",
                    ),
                    authentication.authentication,
                )
            elif action_kind == MacOSFileEditingIntegration.REPLACE_TEXT:
                if target_path is None or text is None:
                    raise ValueError("A szövegmódosításhoz pontos célútvonal és új szöveg szükséges.")
                decision = self._file_editing_skill.propose(
                    core,
                    MacOSFileEditingRequest(
                        target_path,
                        text,
                        source="local_web_action_review",
                    ),
                    authentication.authentication,
                    recovery_root=self._file_editing_recovery_root,
                )
            elif action_kind == MacOSFilePickerIntegration.ACTION:
                if selection_kind is None:
                    raise ValueError("A választóhoz fájl-, mappa- vagy vegyes cél szükséges.")
                decision = self._file_picker_skill.propose(
                    core,
                    MacOSFilePickerRequest(
                        FilePickerSelectionKind(selection_kind),
                        authentication.authentication,
                        allows_multiple=allows_multiple,
                        maximum_results=maximum_results,
                        source="local_web_action_review",
                    ),
                )
            else:
                snapshot = core.runtime.engine_runtime.platform.read_foreground_application()
                if isinstance(action_kind, MacOSWindowAction):
                    decision = self._window_skill.propose(
                        core,
                        MacOSWindowRequest(
                            action_kind,
                            snapshot,
                            target_bounds=target_bounds,
                            source="local_web_action_review",
                        ),
                        authentication.authentication,
                    )
                else:
                    if target_bounds is not None:
                        raise ValueError("Az alkalmazásbezárás nem fogad ablakgeometriát.")
                    decision = self._lifecycle_skill.propose_quit(
                        core,
                        snapshot,
                        authentication.authentication,
                        source="local_web_action_review",
                    )
        except ValueError as error:
            return self._failed(str(error))
        return self._from_decision(decision, label)

    def approve_and_execute(self, core: Core, decision_id: str) -> ActionReviewResponse:
        """Re-check owner context, then issue and consume one explicit approval."""
        if not decision_id.strip():
            return self._failed("A jóváhagyáshoz hiányzik a műveleti javaslat azonosítója.")
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(
                authentication.status,
                authentication.human_message,
                reason=authentication.reason,
            )
        context = authentication.authentication
        picker_result: FilePickerResult | None = None
        issued = core.approve_action(
            decision_id,
            ExplicitActionApproval(decision_id, context.identity_id, "local_web_action_review"),
        )
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        action = issued.approved_action.action
        if action.startswith("macos.window."):
            consumed, execution = self._window_skill.execute(
                core, issued.approved_action.id, self._window_integration
            )
        elif action == "macos.application.quit":
            consumed, execution = self._lifecycle_skill.execute(
                core, issued.approved_action.id, self._lifecycle_integration
            )
        elif action in {
            MacOSFileDispositionAction.TRASH.value,
            MacOSFileDispositionAction.RESTORE.value,
        }:
            consumed, execution = self._file_disposition_skill.execute(
                core, issued.approved_action.id, self._file_disposition_integration
            )
        elif action in {item.value for item in MacOSFileCreationAction}:
            consumed, execution = self._file_creation_skill.execute(
                core, issued.approved_action.id, self._file_creation_integration
            )
        elif action in {
            MacOSFileCopyingIntegration.COPY_FILE,
            MacOSFileCopyingIntegration.COPY_FOLDER,
        }:
            consumed, execution = self._file_copying_skill.execute(
                core, issued.approved_action.id, self._file_copying_integration
            )
        elif action == MacOSFileMovementIntegration.MOVE:
            consumed, execution = self._file_movement_skill.execute(
                core, issued.approved_action.id, self._file_movement_integration
            )
        elif action == MacOSFileEditingIntegration.REPLACE_TEXT:
            consumed, execution = self._file_editing_skill.execute(
                core, issued.approved_action.id, self._file_editing_integration
            )
        elif action == MacOSFilePickerIntegration.ACTION:
            consumed, execution, picker_result = self._file_picker_skill.execute(
                core, issued.approved_action.id, self._file_picker_integration
            )
        else:
            consumed, execution = self._skill.execute(core, issued.approved_action.id, self._integration)
        if consumed.approved_action is None or execution is None:
            return self._failed(consumed.reason)
        if execution.status is ActionExecutionStatus.SUCCESS:
            if picker_result is not None:
                return ActionReviewResponse(
                    ActionReviewStatus.EXECUTED,
                    "A kiválasztás megszakítva." if picker_result.cancelled else "A kiválasztás befejeződött.",
                    decision_id=decision_id,
                    action=execution.action,
                    capability=execution.capability,
                    parameters={
                        **execution.parameters,
                        "selected_paths": picker_result.selected_paths,
                        "cancelled": picker_result.cancelled,
                    },
                )
            return ActionReviewResponse(
                ActionReviewStatus.EXECUTED,
                "A jóváhagyott macOS-művelet láthatóan elindult.",
                decision_id=decision_id,
                action=execution.action,
                capability=execution.capability,
                parameters=execution.parameters,
            )
        return ActionReviewResponse(
            ActionReviewStatus.FAILED,
            "A jóváhagyott macOS-művelet nem hajtható végre.",
            decision_id=decision_id,
            action=execution.action,
            capability=execution.capability,
            parameters=execution.parameters,
            reason=execution.reason,
        )

    def reveal_selected_candidate(self, core: Core, target_path: str) -> ActionReviewResponse:
        """Use one precise, visible candidate click as explicit reveal approval."""
        proposal = self.propose(
            core,
            action=MacOSUseAction.REVEAL_IN_FINDER.value,
            target_path=target_path,
        )
        if proposal.status is not ActionReviewStatus.PROPOSED or proposal.decision_id is None:
            return proposal
        return self.approve_and_execute(core, proposal.decision_id)

    def open_selected_candidate_in_application(
        self, core: Core, target_path: str, application_path: str
    ) -> ActionReviewResponse:
        """Open one visible local candidate with one Platform-discovered app.

        The button click identifies the exact directory or document; the
        existing Core proposal and single-use approval remain mandatory before
        the Integration may ask macOS to visibly open it.
        """
        proposal = self.propose(
            core,
            action=MacOSUseAction.OPEN_DOCUMENT.value,
            target_path=target_path,
            application_path=application_path,
        )
        if proposal.status is not ActionReviewStatus.PROPOSED or proposal.decision_id is None:
            return proposal
        return self.approve_and_execute(core, proposal.decision_id)

    def open_selected_application(self, core: Core, application_path: str) -> ActionReviewResponse:
        """Treat one visible application choice as an explicit low-risk approval.

        The candidate must originate from Platform Discovery and still passes
        the Core proposal, owner-context and single-use authorisation chain.
        """
        proposal = self.propose(
            core,
            action=MacOSUseAction.OPEN_APPLICATION.value,
            application_path=application_path,
        )
        if proposal.status is not ActionReviewStatus.PROPOSED or proposal.decision_id is None:
            return proposal
        return self.approve_and_execute(core, proposal.decision_id)

    @staticmethod
    def _authentication(core: Core) -> _OwnerContext:
        service = core.local_platform_authentication
        if service is None:
            return _OwnerContext(
                ActionReviewStatus.UNAVAILABLE,
                "A helyi platformos tulajdonosi kontextus nem elérhető.",
                reason="local_platform_authentication_not_configured",
            )
        snapshot = service.inspect()
        if snapshot.authentication is None:
            return _OwnerContext(
                ActionReviewStatus.REJECTED,
                "A művelethez a helyi tulajdonosi munkamenetnek aktívnak kell lennie.",
                reason=snapshot.reason,
            )
        return _OwnerContext(
            ActionReviewStatus.PROPOSED,
            "A helyi tulajdonosi kontextus aktív; a művelet még külön jóváhagyást igényel.",
            authentication=snapshot.authentication,
        )

    @staticmethod
    def _from_decision(decision: CoreDecision, label: str) -> ActionReviewResponse:
        proposal = decision.action_proposal
        if decision.status not in (DecisionStatus.PROPOSED, DecisionStatus.APPROVAL_REQUIRED) or proposal is None:
            return ActionReviewResponse(
                ActionReviewStatus.REJECTED,
                "Az ALL-is-One nem javasolja ezt a műveletet.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            f"Javasolt művelet: {label}. A cél és a következmény az alábbiakban látható. Jóváhagyás nélkül nem történik semmi.",
            decision_id=decision.id,
            action=proposal.action,
            capability=proposal.capability,
            parameters=proposal.parameters,
            reason=decision.reason,
        )

    @staticmethod
    def _failed(reason: str) -> ActionReviewResponse:
        return ActionReviewResponse(ActionReviewStatus.FAILED, "A művelet nem készíthető elő.", reason=reason)


class WindowsActionReviewService:
    """Review the three fixed Windows visual-use actions through Core."""

    _ACTIONS = {
        WindowsUseAction.REVEAL_IN_EXPLORER.value: (WindowsUseAction.REVEAL_IN_EXPLORER, "Megmutatás az Explorerben"),
        WindowsUseAction.OPEN_DOCUMENT.value: (WindowsUseAction.OPEN_DOCUMENT, "Dokumentum megnyitása"),
        WindowsUseAction.OPEN_APPLICATION.value: (WindowsUseAction.OPEN_APPLICATION, "Alkalmazás megnyitása"),
    }

    def __init__(self, *, skill: WindowsUseSkill | None = None, integration: WindowsUseIntegration | None = None) -> None:
        self._skill = skill or WindowsUseSkill()
        self._integration = integration or WindowsUseIntegration()
        self._handled_decision_ids: set[str] = set()

    def catalog(self, core: Core) -> dict[str, object]:
        authentication = self._authentication(core)
        capability = core.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        applications = tuple(
            {"name": item["name"], "path": item["launch_path"]}
            for item in catalog
            if isinstance(item, Mapping)
            and isinstance(item.get("name"), str)
            and isinstance(item.get("launch_path"), str)
            and item["launch_path"].lower().endswith(".exe")
        )
        return {
            "actions": tuple({"id": action.value, "label": label} for action, label in self._ACTIONS.values()),
            "applications": applications,
            "owner_context": authentication.as_dict(),
        }

    def propose(self, core: Core, *, action: str, target_path: str | None = None, application_path: str | None = None) -> ActionReviewResponse:
        selected = self._ACTIONS.get(action)
        if selected is None:
            return self._failed("Ez a Windows-művelet nem támogatott.")
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(authentication.status, authentication.human_message, reason=authentication.reason)
        action_kind, label = selected
        try:
            decision = self._skill.propose(
                core,
                WindowsUseRequest(action_kind, target_path=target_path, application_path=application_path, source="local_web_action_review"),
                authentication.authentication,
            )
        except ValueError as error:
            return self._failed(str(error))
        return self._from_decision(decision, label)

    def approve_and_execute(self, core: Core, decision_id: str) -> ActionReviewResponse:
        if not decision_id.strip():
            return self._failed("A jóváhagyáshoz hiányzik a műveleti javaslat azonosítója.")
        if decision_id in self._handled_decision_ids:
            return self._failed("Ezt a műveleti javaslatot már feldolgoztuk; új javaslat szükséges.")
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(authentication.status, authentication.human_message, reason=authentication.reason)
        context = authentication.authentication
        issued = core.approve_action(decision_id, ExplicitActionApproval(decision_id, context.identity_id, "local_web_action_review"))
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        self._handled_decision_ids.add(decision_id)
        consumed, execution = self._skill.execute(core, issued.approved_action.id, self._integration)
        if consumed.approved_action is None or execution is None:
            return self._failed(consumed.reason)
        if execution.status is ActionExecutionStatus.SUCCESS:
            return ActionReviewResponse(
                ActionReviewStatus.EXECUTED,
                "A jóváhagyott Windows-művelet láthatóan elindult.",
                decision_id=decision_id,
                action=execution.action,
                capability=execution.capability,
                parameters=execution.parameters,
            )
        return ActionReviewResponse(
            ActionReviewStatus.FAILED,
            "A jóváhagyott Windows-művelet nem hajtható végre.",
            decision_id=decision_id,
            action=execution.action,
            capability=execution.capability,
            parameters=execution.parameters,
            reason=execution.reason,
        )

    @staticmethod
    def _authentication(core: Core) -> _OwnerContext:
        return MacOSActionReviewService._authentication(core)

    @staticmethod
    def _from_decision(decision: CoreDecision, label: str) -> ActionReviewResponse:
        return MacOSActionReviewService._from_decision(decision, label)

    @staticmethod
    def _failed(reason: str) -> ActionReviewResponse:
        return ActionReviewResponse(ActionReviewStatus.FAILED, "A művelet nem készíthető elő.", reason=reason)
