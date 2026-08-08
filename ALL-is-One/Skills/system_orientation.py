"""Read-only summary of the Core's currently verifiable operating state."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Mapping

from Core.capability_maturity import CapabilityMaturity, CapabilityMaturityRegistry
from Core.development_self_knowledge import DevelopmentSelfKnowledgeService
from Core.runtime import CoreRuntime
from Core.skill_runtime import SkillDescriptor, SkillRequest, SkillResult, SkillStatus


class SystemOrientationSkill:
    """Describe available ALL-is-One capabilities without direct platform access."""

    descriptor = SkillDescriptor(
        id="system.orientation",
        name="System Orientation",
        description="Reports the Core's current, read-only verifiable state.",
        required_capabilities=("platform",),
    )

    def __init__(
        self,
        maturity_registry: CapabilityMaturityRegistry | None = None,
        development_self_knowledge: DevelopmentSelfKnowledgeService | None = None,
    ) -> None:
        self._maturity_registry = maturity_registry
        self._development_self_knowledge = development_self_knowledge

    def execute(self, runtime: CoreRuntime, request: SkillRequest) -> SkillResult:
        if runtime.self_model is None:
            return SkillResult(
                request.id,
                self.descriptor.id,
                SkillStatus.FAILED,
                datetime.now(timezone.utc),
                reason="Self Model Service is unavailable.",
            )
        snapshot = runtime.self_model.inspect(runtime)
        capabilities = snapshot.capabilities.details
        platform_details = capabilities.get("platform", {}).get("details", {})
        runtime_state = snapshot.runtime_state.details
        payload: dict[str, object] = {
            "platform": dict(platform_details),
            "capabilities": {
                name: bool(value.get("available")) for name, value in capabilities.items()
            },
            "storage": runtime_state["storage_status"],
            "security": runtime_state["security_status"],
            "session_safety": runtime_state["session_safety"],
            "integrity": dict(snapshot.integrity.details),
            "skills": runtime_state["skill_ids"],
            "ai": runtime_state["ai"],
            "self_model_created_at": snapshot.created_at.isoformat(),
        }
        maturity = self._maturity_payload()
        payload["operational_maturity"] = maturity
        payload["operational_summary"] = self._maturity_summary(maturity)
        if self._development_self_knowledge is not None:
            payload["development_self_knowledge"] = dict(
                self._development_self_knowledge.inspect().describe()
            )
        available_capabilities = tuple(name for name, available in payload["capabilities"].items() if available)
        skill_ids = tuple(str(skill) for skill in runtime_state["skill_ids"])
        maturity_lines = self._maturity_human_lines(maturity)
        payload["human_summary"] = (
            "ALL-is-One jelenlegi, ellenőrzött képességei:\n\n"
            f"- Felismert platformadottságok: {', '.join(available_capabilities) or 'nincs igazolt adottság'}\n"
            f"- Elérhető Skill-ek: {', '.join(skill_ids) or 'nincs'}\n"
            f"- Tárolás: {runtime_state['storage_status']}\n"
            f"- Biztonság: {runtime_state['security_status']}\n"
            f"- Helyi munkamenet-biztonság: {runtime_state['session_safety']['state']}\n"
            f"- Integritás: {snapshot.integrity.details.get('technical_status', 'unknown')}\n"
            f"{maturity_lines}"
            "A platformadottság felismerése önmagában nem jelenti, hogy a funkció "
            "már teljesen bekötött vagy személyesen elfogadott."
        )
        return SkillResult(
            request.id,
            self.descriptor.id,
            SkillStatus.SUCCESS,
            datetime.now(timezone.utc),
            payload,
        )

    def _maturity_payload(self) -> tuple[Mapping[str, object], ...]:
        if self._maturity_registry is None:
            return ()
        return tuple(self._maturity_registry.describe())

    @staticmethod
    def _maturity_summary(
        entries: tuple[Mapping[str, object], ...],
    ) -> Mapping[str, tuple[str, ...]]:
        grouped: dict[str, list[str]] = {state.value: [] for state in CapabilityMaturity}
        for entry in entries:
            state = str(entry["maturity"])
            grouped.setdefault(state, []).append(str(entry["capability_id"]))
        return {state: tuple(values) for state, values in grouped.items()}

    @staticmethod
    def _maturity_human_lines(entries: tuple[Mapping[str, object], ...]) -> str:
        if not entries:
            return "- Működési érettség: nincs csatolt kiadási nyilvántartás\n"
        labels: dict[str, list[str]] = {state.value: [] for state in CapabilityMaturity}
        for entry in entries:
            if entry.get("alpha_visible") is True:
                labels.setdefault(str(entry["maturity"]), []).append(str(entry["label"]))
        descriptions = (
            (CapabilityMaturity.VERIFIED.value, "Ellenőrzötten használható"),
            (CapabilityMaturity.INTEGRATED.value, "Bekötött, további Alpha-elfogadást igényel"),
            (CapabilityMaturity.IMPLEMENTED.value, "Megvalósított, még nem teljesen bekötött"),
            (CapabilityMaturity.PLANNED.value, "Tervezett"),
            (CapabilityMaturity.UNSUPPORTED.value, "Nem támogatott"),
        )
        lines = [f"- {title}: {', '.join(labels[state])}" for state, title in descriptions if labels[state]]
        return "\n".join(lines) + ("\n" if lines else "")
