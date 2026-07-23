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
            "integrity": dict(snapshot.integrity.details),
            "skills": runtime_state["skill_ids"],
            "ai": runtime_state["ai"],
            "self_model_created_at": snapshot.created_at.isoformat(),
        }
        return SkillResult(
            request.id,
            self.descriptor.id,
            SkillStatus.SUCCESS,
            datetime.now(timezone.utc),
            payload,
        )
