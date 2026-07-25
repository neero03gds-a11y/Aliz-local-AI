"""Read-only summary of the Core's currently verifiable operating state."""

from __future__ import annotations

from datetime import datetime, timezone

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
        available_capabilities = tuple(name for name, available in payload["capabilities"].items() if available)
        skill_ids = tuple(str(skill) for skill in runtime_state["skill_ids"])
        payload["human_summary"] = (
            "ALL-is-One jelenlegi, ellenőrzött képességei:\n\n"
            f"- Platformképességek: {', '.join(available_capabilities) or 'nincs igazolt aktív képesség'}\n"
            f"- Elérhető Skill-ek: {', '.join(skill_ids) or 'nincs'}\n"
            f"- Tárolás: {runtime_state['storage_status']}\n"
            f"- Biztonság: {runtime_state['security_status']}\n"
            f"- Helyi munkamenet-biztonság: {runtime_state['session_safety']['state']}\n"
            f"- Integritás: {snapshot.integrity.details.get('technical_status', 'unknown')}\n"
            "A felsorolás kizárólag a Core által jelenleg ellenőrizhető állapotot tartalmazza."
        )
        return SkillResult(
            request.id,
            self.descriptor.id,
            SkillStatus.SUCCESS,
            datetime.now(timezone.utc),
            payload,
        )
