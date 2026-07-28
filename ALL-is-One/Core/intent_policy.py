"""Policy pre-gate between resolved intent and a future Operation Contract."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.canonical_intent import CanonicalIntentKind
from Core.decision import PolicyLevel
from Core.intent_resolution import IntentResolution, IntentResolutionStatus
from Core.operation_contract import OperationKind


class IntentPolicyStatus(StrEnum):
    NOT_RESOLVED = "not_resolved"
    ELIGIBLE_FOR_CONTRACT = "eligible_for_contract"
    BLOCKED = "blocked"


@dataclass(frozen=True, slots=True)
class IntentPolicyAssessment:
    """A non-authorizing policy classification for one resolved intent."""

    intent_id: str
    status: IntentPolicyStatus
    operation_kind: OperationKind | None = None
    policy_level: PolicyLevel | None = None
    reason: str = ""

    def __post_init__(self) -> None:
        eligible = self.status is IntentPolicyStatus.ELIGIBLE_FOR_CONTRACT
        if eligible != (self.operation_kind is not None and self.policy_level is not None):
            raise ValueError("Only an eligible assessment may declare an operation policy class.")


class IntentPolicyGate:
    """Admit only currently low-risk open/reveal intents to a contract bridge."""

    _RULES = {
        CanonicalIntentKind.REVEAL_LOCAL_RESOURCE: (OperationKind.REVEAL, PolicyLevel.LOW),
        CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE: (OperationKind.OPEN, PolicyLevel.LOW),
        CanonicalIntentKind.OPEN_VERIFIED_APPLICATION: (OperationKind.OPEN, PolicyLevel.LOW),
    }

    def assess(self, resolution: IntentResolution) -> IntentPolicyAssessment:
        if resolution.status is not IntentResolutionStatus.RESOLVED:
            return IntentPolicyAssessment(
                resolution.intent.intent_id,
                IntentPolicyStatus.NOT_RESOLVED,
                reason="Only one resolved, current Platform target may enter the operation-policy gate.",
            )
        rule = self._RULES.get(resolution.intent.kind)
        if rule is None:
            return IntentPolicyAssessment(
                resolution.intent.intent_id,
                IntentPolicyStatus.BLOCKED,
                reason="No adopted intent policy rule permits this canonical intent.",
            )
        operation_kind, policy_level = rule
        return IntentPolicyAssessment(
            resolution.intent.intent_id,
            IntentPolicyStatus.ELIGIBLE_FOR_CONTRACT,
            operation_kind,
            policy_level,
            "The resolved intent may be matched to a registered Operation Contract; no approval exists yet.",
        )
