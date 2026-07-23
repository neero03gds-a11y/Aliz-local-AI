"""Read-only summary of the Core's currently verifiable operating state."""

from __future__ import annotations

from datetime import datetime, timezone

from Core.ai_provider import AIProviderError, ProviderNotFoundError, ProviderStatus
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
        platform = runtime.capabilities.get("platform")
        payload: dict[str, object] = {
            "platform": dict(platform.details) if platform is not None else {},
            "capabilities": {
                name: capability.available for name, capability in runtime.capabilities.all().items()
            },
            "storage": self._storage_status(runtime),
            "security": "configured" if runtime.security.is_configured else "not_configured",
            "integrity": "not_implemented",
            "skills": tuple(descriptor.id for descriptor in (runtime.skills or self._empty_skills()).descriptors()),
            "ai": self._ai_status(runtime),
        }
        return SkillResult(
            request.id,
            self.descriptor.id,
            SkillStatus.SUCCESS,
            datetime.now(timezone.utc),
            payload,
        )

    @staticmethod
    def _storage_status(runtime: CoreRuntime) -> str:
        return runtime.storage.info.status.value if runtime.storage is not None else "not_configured"

    @staticmethod
    def _empty_skills():
        from Core.skill_runtime import SkillRuntime

        return SkillRuntime()

    @staticmethod
    def _ai_status(runtime: CoreRuntime) -> dict[str, object]:
        ollama_capability = runtime.capabilities.get("ollama")
        result: dict[str, object] = {
            "installed": ollama_capability.available if ollama_capability is not None else False,
            "provider_status": "not_configured",
            "models": (),
        }
        if runtime.ai_providers is None:
            return result
        try:
            availability = runtime.ai_providers.availability("ollama")
            result["provider_status"] = availability.status.value
            if availability.status is ProviderStatus.AVAILABLE:
                result["models"] = tuple(model.name for model in runtime.ai_providers.list_models("ollama"))
        except (ProviderNotFoundError, AIProviderError):
            result["provider_status"] = "unavailable"
        return result
