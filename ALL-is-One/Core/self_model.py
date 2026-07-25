"""Read-only, evidence-labelled model of the current ALL-is-One runtime."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping, Protocol

from Core.ai_provider import AIProviderError, ProviderNotFoundError, ProviderStatus

if TYPE_CHECKING:
    from Core.runtime import CoreRuntime


class _SkillDescriptor(Protocol):
    id: str


class SelfModelStatus(StrEnum):
    OBSERVED = "observed"
    DECLARED = "declared"
    NOT_CONFIGURED = "not_configured"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"
    NOT_IMPLEMENTED = "not_implemented"


@dataclass(frozen=True, slots=True)
class SelfModelEntry:
    """One status claim with its source and observation time."""

    name: str
    status: SelfModelStatus
    source: str
    observed_at: datetime
    details: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.source.strip():
            raise ValueError("Self Model entries require a name and source.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Self Model observation times must be timezone-aware.")
        object.__setattr__(self, "details", _freeze_mapping(self.details))


@dataclass(frozen=True, slots=True)
class SelfModelSnapshot:
    """An immutable, non-persistent view of distinct ALL-is-One state domains."""

    created_at: datetime
    identity: SelfModelEntry
    configuration: SelfModelEntry
    capabilities: SelfModelEntry
    runtime_state: SelfModelEntry
    integrity: SelfModelEntry
    components: tuple[SelfModelEntry, ...]

    def __post_init__(self) -> None:
        if self.created_at.tzinfo is None:
            raise ValueError("Self Model snapshot times must be timezone-aware.")


class SelfModelService:
    """Build a truthful Self Model from explicit Core Runtime sources only."""

    def inspect(self, runtime: "CoreRuntime", *, core_state: str = "ready") -> SelfModelSnapshot:
        now = datetime.now(timezone.utc)
        capabilities = runtime.capabilities.all()
        capability_details = {
            name: {
                "available": capability.available,
                "details": dict(capability.details),
            }
            for name, capability in capabilities.items()
        }
        ai = self._ai_state(runtime)
        integrity = runtime.integrity.inspect() if runtime.integrity is not None else None
        storage_status = runtime.storage.info.status.value if runtime.storage is not None else "not_configured"
        security_status = "configured" if runtime.security.is_configured else "not_configured"
        session = runtime.session_safety.snapshot if runtime.session_safety is not None else None
        local_authentication = (
            runtime.local_platform_authentication.inspect()
            if runtime.local_platform_authentication is not None
            else None
        )
        skills = runtime.skills.descriptors() if runtime.skills is not None else ()
        identity_status = (
            SelfModelStatus.OBSERVED if runtime.identities.is_configured else SelfModelStatus.NOT_CONFIGURED
        )
        return SelfModelSnapshot(
            now,
            SelfModelEntry(
                "identity",
                identity_status,
                "identity_registry",
                now,
                {
                    "configured": runtime.identities.is_configured,
                    "owner_topology": runtime.security.topology.value,
                },
            ),
            SelfModelEntry(
                "configuration",
                SelfModelStatus.OBSERVED,
                "engine_config",
                now,
                {
                    "log_level": runtime.engine_runtime.config.log_level,
                    "log_file_configured": runtime.engine_runtime.config.log_file is not None,
                    "filesystem_watch_enabled": bool(runtime.engine_runtime.config.filesystem_watch_paths),
                    "filesystem_watch_path_count": len(runtime.engine_runtime.config.filesystem_watch_paths),
                    "local_ollama_enabled": runtime.engine_runtime.config.local_ollama_enabled,
                    "local_ollama_loopback": runtime.engine_runtime.config.local_ollama_enabled,
                },
            ),
            SelfModelEntry("capabilities", SelfModelStatus.OBSERVED, "capability_registry", now, capability_details),
            SelfModelEntry(
                "runtime_state",
                SelfModelStatus.OBSERVED,
                "core_runtime",
                now,
                {
                    "core_state": core_state,
                    "engine_runtime": "ready",
                    "storage_status": storage_status,
                    "security_status": security_status,
                    "session_safety": (
                        {
                            "state": session.state.value,
                            "source": session.source,
                            "observed_at": session.observed_at.isoformat(),
                            "reason": session.reason,
                        }
                        if session is not None
                        else {"state": "not_implemented"}
                    ),
                    "local_platform_authentication": (
                        {
                            "status": local_authentication.status.value,
                            "reason": local_authentication.reason,
                            "assurance": (
                                local_authentication.authentication.assurance.name.lower()
                                if local_authentication.authentication is not None
                                else "none"
                            ),
                        }
                        if local_authentication is not None
                        else {"status": "not_implemented", "assurance": "none"}
                    ),
                    "ai": ai,
                    "skill_ids": tuple(descriptor.id for descriptor in skills),
                },
            ),
            SelfModelEntry(
                "integrity",
                SelfModelStatus.OBSERVED if integrity is not None else SelfModelStatus.NOT_IMPLEMENTED,
                "integrity_service" if integrity is not None else "self_model_service",
                integrity.observed_at if integrity is not None else now,
                (
                    integrity.summary()
                    if integrity is not None
                    else {"reason": "System Integrity Foundation has not been implemented."}
                ),
            ),
            self._components(now, storage_status, security_status, ai, skills),
        )

    @staticmethod
    def _components(
        now: datetime,
        storage_status: str,
        security_status: str,
        ai: Mapping[str, object],
        skills: tuple[_SkillDescriptor, ...],
    ) -> tuple[SelfModelEntry, ...]:
        provider_status = str(ai["provider_status"])
        provider_component_status = (
            SelfModelStatus.NOT_CONFIGURED
            if provider_status == "not_configured"
            else SelfModelStatus.UNAVAILABLE if provider_status == "unavailable" else SelfModelStatus.OBSERVED
        )
        entries = (
            SelfModelEntry("engine", SelfModelStatus.OBSERVED, "engine_runtime", now),
            SelfModelEntry("core", SelfModelStatus.OBSERVED, "core_runtime", now),
            SelfModelEntry("platform", SelfModelStatus.OBSERVED, "capability_registry", now),
            SelfModelEntry("storage", SelfModelStatus.OBSERVED, "storage_service", now, {"runtime_status": storage_status}),
            SelfModelEntry("security", SelfModelStatus.OBSERVED, "security_foundation", now, {"runtime_status": security_status}),
            SelfModelEntry("ai_provider", provider_component_status, "ai_provider_service", now, {"runtime_status": provider_status}),
            SelfModelEntry("skill_runtime", SelfModelStatus.OBSERVED, "skill_runtime", now),
        )
        skill_entries = tuple(
            SelfModelEntry(f"skill:{descriptor.id}", SelfModelStatus.DECLARED, "skill_runtime", now)
            for descriptor in skills
        )
        return entries + skill_entries

    @staticmethod
    def _ai_state(runtime: "CoreRuntime") -> Mapping[str, object]:
        result: dict[str, object] = {
            "provider_status": "not_configured",
            "models": (),
            "installed": runtime.capabilities.is_available("ollama"),
        }
        if runtime.ai_providers is None:
            return MappingProxyType(result)
        try:
            availability = runtime.ai_providers.availability("ollama")
            result["provider_status"] = availability.status.value
            if availability.status is ProviderStatus.AVAILABLE:
                result["models"] = tuple(model.name for model in runtime.ai_providers.list_models("ollama"))
        except (ProviderNotFoundError, AIProviderError):
            result["provider_status"] = "unavailable"
        return MappingProxyType(result)


def _freeze_mapping(value: Mapping[str, object]) -> Mapping[str, object]:
    return MappingProxyType({key: _freeze_value(item) for key, item in value.items()})


def _freeze_value(value: object) -> object:
    if isinstance(value, Mapping):
        return _freeze_mapping(value)
    if isinstance(value, (list, tuple)):
        return tuple(_freeze_value(item) for item in value)
    return value
