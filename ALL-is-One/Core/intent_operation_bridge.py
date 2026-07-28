"""Build a validated OperationRequest draft from a policy-eligible intent."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.intent_policy import IntentPolicyAssessment, IntentPolicyStatus
from Core.intent_resolution import IntentResolution, VerifiedIntentTargetKind
from Core.operation_contract import OperationContractCatalog, OperationRequest


class IntentOperationBridgeStatus(StrEnum):
    NOT_ELIGIBLE = "not_eligible"
    UNSUPPORTED_PLATFORM = "unsupported_platform"
    SUPPORTING_TARGET_MISSING = "supporting_target_missing"
    READY_FOR_PROPOSAL = "ready_for_proposal"


@dataclass(frozen=True, slots=True)
class IntentOperationDraft:
    """A validated request draft; it is not a Core decision or approval."""

    status: IntentOperationBridgeStatus
    reason: str
    request: OperationRequest | None = None

    def __post_init__(self) -> None:
        if (self.status is IntentOperationBridgeStatus.READY_FOR_PROPOSAL) != (self.request is not None):
            raise ValueError("Only a ready bridge result may contain an operation request.")


class IntentOperationBridge:
    """Map only the adopted low-risk intent vocabulary to registered contracts."""

    def __init__(self, contracts: OperationContractCatalog | None = None) -> None:
        self._contracts = contracts or OperationContractCatalog()

    def build(
        self,
        resolution: IntentResolution,
        assessment: IntentPolicyAssessment,
        *,
        platform_system: str,
        vscode_application_path: str | None = None,
    ) -> IntentOperationDraft:
        if assessment.status is not IntentPolicyStatus.ELIGIBLE_FOR_CONTRACT:
            return IntentOperationDraft(IntentOperationBridgeStatus.NOT_ELIGIBLE, assessment.reason)
        if len(resolution.candidates) != 1:
            return IntentOperationDraft(IntentOperationBridgeStatus.NOT_ELIGIBLE, "The intent has no single verified target.")
        prefix = self._platform_prefix(platform_system)
        if prefix is None:
            return IntentOperationDraft(IntentOperationBridgeStatus.UNSUPPORTED_PLATFORM, "No registered platform contract applies.")
        target = resolution.candidates[0]
        if target.kind is VerifiedIntentTargetKind.VERIFIED_APPLICATION:
            request = OperationRequest(f"{prefix}.application.open", "canonical_intent", {"application_path": target.reference})
        elif assessment.operation_kind.value == "reveal":
            request = OperationRequest(f"{prefix}.finder.reveal" if prefix == "macos" else f"{prefix}.explorer.reveal", "canonical_intent", {"target_path": target.reference})
        elif vscode_application_path and prefix == "macos":
            request = OperationRequest("macos.document.open", "canonical_intent", {"target_path": target.reference, "application_path": vscode_application_path})
        elif prefix == "windows":
            request = OperationRequest("windows.document.open", "canonical_intent", {"target_path": target.reference})
        else:
            return IntentOperationDraft(IntentOperationBridgeStatus.SUPPORTING_TARGET_MISSING, "The verified VS Code application target is missing.")
        self._contracts.resolve(request)
        return IntentOperationDraft(IntentOperationBridgeStatus.READY_FOR_PROPOSAL, "The request matches a registered Operation Contract.", request)

    @staticmethod
    def _platform_prefix(system: str) -> str | None:
        normalized = system.strip().casefold()
        if normalized in {"darwin", "macos"}:
            return "macos"
        if normalized == "windows":
            return "windows"
        return None
