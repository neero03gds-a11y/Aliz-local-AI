"""Human-visible review for one high-policy macOS Shortcut execution."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AuthenticationContext
from Integrations.macOS.shortcuts_integration import MacOSShortcutsIntegration
from Interaction.action_review import ActionReviewResponse, ActionReviewStatus
from Skills.macos_shortcuts import MacOSShortcutRequest, MacOSShortcutsSkill


@dataclass(frozen=True, slots=True)
class _OwnerContext:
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


class MacOSShortcutsReviewService:
    """Expose a deliberate propose-then-approve surface for one Shortcut."""

    def __init__(
        self,
        *,
        skill: MacOSShortcutsSkill | None = None,
        integration: MacOSShortcutsIntegration | None = None,
    ) -> None:
        self._skill = skill or MacOSShortcutsSkill()
        self._integration = integration or MacOSShortcutsIntegration()

    def catalog(self, core: Core) -> dict[str, object]:
        """Return names only; reading the catalog never runs a Shortcut."""
        return {
            "shortcuts": core.describe_shortcuts(),
            "owner_context": self._authentication(core).as_dict(),
            "policy_level": "high",
            "human_message": "A Shortcut futtatása külön, magas kockázatú jóváhagyást igényel.",
        }

    def propose(self, core: Core, *, shortcut_name: str) -> ActionReviewResponse:
        """Prepare one exact, high-policy Core action without contacting macOS."""
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(
                authentication.status,
                authentication.human_message,
                reason=authentication.reason,
            )
        try:
            decision = self._skill.propose(
                core,
                MacOSShortcutRequest(shortcut_name, source="local_web_shortcuts_review"),
                authentication.authentication,
            )
        except ValueError as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if proposal is None:
            return ActionReviewResponse(
                ActionReviewStatus.REJECTED,
                "Az ALL-is-One nem készíthette elő a Shortcut futtatását.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Javasolt Shortcut-futtatás: magas kockázatú automatizálás. A külön jóváhagyás előtt nem történik semmi.",
            decision_id=decision.id,
            action=proposal.action,
            capability=proposal.capability,
            parameters=proposal.parameters,
            reason=decision.reason,
        )

    def approve_and_execute(self, core: Core, decision_id: str) -> ActionReviewResponse:
        """Issue and consume one explicit approval immediately before execution."""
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
        issued = core.approve_action(
            decision_id,
            ExplicitActionApproval(decision_id, context.identity_id, "local_web_shortcuts_review"),
        )
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        consumed, execution = self._skill.execute(core, issued.approved_action.id, self._integration)
        if consumed.approved_action is None or execution is None:
            return self._failed(consumed.reason)
        if execution.status is ActionExecutionStatus.SUCCESS:
            return ActionReviewResponse(
                ActionReviewStatus.EXECUTED,
                "A jóváhagyott macOS Shortcut elindult.",
                decision_id=decision_id,
                action=execution.action,
                capability=execution.capability,
                parameters=execution.parameters,
            )
        return ActionReviewResponse(
            ActionReviewStatus.FAILED,
            "A jóváhagyott macOS Shortcut nem hajtható végre.",
            decision_id=decision_id,
            action=execution.action,
            capability=execution.capability,
            parameters=execution.parameters,
            reason=execution.reason,
        )

    @staticmethod
    def _authentication(core: Core) -> _OwnerContext:
        service = core.local_platform_authentication
        if service is None:
            return _OwnerContext(
                ActionReviewStatus.UNAVAILABLE,
                "A helyi platformos tulajdonosi kontextus nem elérhető.",
                "local_platform_authentication_not_configured",
            )
        snapshot = service.inspect()
        if snapshot.authentication is None:
            return _OwnerContext(
                ActionReviewStatus.REJECTED,
                "A Shortcut futtatásához a helyi tulajdonosi munkamenetnek aktívnak kell lennie.",
                snapshot.reason,
            )
        return _OwnerContext(
            ActionReviewStatus.PROPOSED,
            "A helyi tulajdonosi kontextus aktív; a Shortcut külön, magas szintű jóváhagyást igényel.",
            authentication=snapshot.authentication,
        )

    @staticmethod
    def _failed(reason: str) -> ActionReviewResponse:
        return ActionReviewResponse(
            ActionReviewStatus.FAILED, "A Shortcut-művelet nem készíthető elő.", reason=reason
        )
