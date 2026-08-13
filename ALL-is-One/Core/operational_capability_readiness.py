"""Truthful, payloadless operational readiness for Alpha Interaction surfaces.

Development readiness, current runtime availability and personal acceptance are
different facts.  This module keeps them separate and never turns a catalogue
entry into execution authority.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from hashlib import sha256
from types import MappingProxyType
from typing import Mapping

from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)
from Core.capability_registry import Capability
from Core.integration_catalog import IntegrationDescriptor
from Core.operation_contract import OperationContract
from Core.skill_runtime import SkillDescriptor


class OperationalAvailability(StrEnum):
    AVAILABLE = "available"
    APPROVAL_REQUIRED = "approval_required"
    OS_PERMISSION_REQUIRED = "os_permission_required"
    CONFIGURATION_REQUIRED = "configuration_required"
    BLOCKED = "blocked"
    PLANNED = "planned"
    UNSUPPORTED_ON_PLATFORM = "unsupported_on_platform"


@dataclass(frozen=True, slots=True)
class OperationalCapabilityItem:
    capability_id: str
    label: str
    category: str
    availability: OperationalAvailability
    current_platform: str
    target_platform: str | None
    requestable_now: bool
    execution_requires_approval: bool
    os_permission_required: bool
    readiness: CapabilityReadiness | None
    evidence_status: CapabilityEvidenceStatus | None
    source: str
    reason_code: str
    dependencies: tuple[str, ...] = ()
    operation_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not all((self.capability_id.strip(), self.label.strip(), self.category.strip(), self.source.strip())):
            raise ValueError("Operational capability items require identity, label, category and source.")
        if self.execution_requires_approval and self.availability is OperationalAvailability.AVAILABLE:
            raise ValueError("Approval-gated operations cannot claim immediate availability.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "capability_id": self.capability_id,
                "label": self.label,
                "category": self.category,
                "availability": self.availability.value,
                "current_platform": self.current_platform,
                "target_platform": self.target_platform,
                "requestable_now": self.requestable_now,
                "execution_requires_approval": self.execution_requires_approval,
                "os_permission_required": self.os_permission_required,
                "readiness": self.readiness.value if self.readiness is not None else None,
                "evidence_status": self.evidence_status.value if self.evidence_status is not None else None,
                "source": self.source,
                "reason_code": self.reason_code,
                "dependencies": self.dependencies,
                "operation_ids": self.operation_ids,
            }
        )


@dataclass(frozen=True, slots=True)
class OperationalCapabilityReadinessSnapshot:
    snapshot_id: str
    generated_at: datetime
    current_platform: str
    items: tuple[OperationalCapabilityItem, ...]

    def __post_init__(self) -> None:
        if self.generated_at.tzinfo is None:
            raise ValueError("Operational readiness timestamps must be timezone-aware.")
        identifiers = tuple(item.capability_id for item in self.items)
        if len(set(identifiers)) != len(identifiers):
            raise ValueError("Operational readiness identifiers must be unique.")

    def describe(self) -> Mapping[str, object]:
        counts = {state.value: 0 for state in OperationalAvailability}
        for item in self.items:
            counts[item.availability.value] += 1
        return MappingProxyType(
            {
                "schema": "operational_capability_readiness.v1",
                "snapshot_id": self.snapshot_id,
                "generated_at": self.generated_at.isoformat(),
                "current_platform": self.current_platform,
                "source": "core_operational_capability_readiness",
                "authority": "read_only_no_execution_authority",
                "counts": MappingProxyType(counts),
                "items": tuple(item.describe() for item in self.items),
            }
        )


class OperationalCapabilityReadinessService:
    """Combine only already-verified Core catalogues into one read model."""

    def build(
        self,
        *,
        platform_snapshot: Mapping[str, object],
        capabilities: Mapping[str, Capability],
        skills: tuple[SkillDescriptor, ...],
        integrations: tuple[IntegrationDescriptor, ...],
        contracts: tuple[OperationContract, ...],
        maturity: CapabilityMaturityRegistry | None = None,
        generated_at: datetime | None = None,
    ) -> OperationalCapabilityReadinessSnapshot:
        observed_at = generated_at or datetime.now(timezone.utc)
        current_platform = _platform_name(platform_snapshot)
        contract_by_id = {contract.action: contract for contract in contracts}
        items: list[OperationalCapabilityItem] = []

        for name, capability in sorted(capabilities.items()):
            permission_missing = _permission_missing(name, capability)
            availability = (
                OperationalAvailability.AVAILABLE
                if capability.available
                else OperationalAvailability.OS_PERMISSION_REQUIRED
                if permission_missing
                else OperationalAvailability.CONFIGURATION_REQUIRED
            )
            items.append(
                OperationalCapabilityItem(
                    f"runtime.{name}", _runtime_label(name), "runtime_capability", availability,
                    current_platform, current_platform, capability.available, False, permission_missing,
                    None, None, "platform_discovery+capability_registry",
                    "runtime_available" if capability.available else "os_permission_missing" if permission_missing else "runtime_unavailable",
                )
            )

        for skill in sorted(skills, key=lambda item: item.id):
            missing = tuple(name for name in skill.required_capabilities if not _available(capabilities, name))
            items.append(
                OperationalCapabilityItem(
                    f"skill.{skill.id}", skill.name, "skill",
                    OperationalAvailability.AVAILABLE if not missing else OperationalAvailability.BLOCKED,
                    current_platform, None, not missing, False, False, None, None, "skill_runtime",
                    "skill_ready" if not missing else "missing_runtime_dependency",
                    skill.required_capabilities,
                )
            )

        for integration in sorted(integrations, key=lambda item: item.integration_id):
            target_platform = _normalized_platform(integration.platform)
            platform_matches = target_platform == current_platform
            required = tuple(sorted({
                contract_by_id[operation_id].capability
                for operation_id in integration.operation_ids
                if operation_id in contract_by_id
            }))
            missing = tuple(name for name in required if not _available(capabilities, name))
            permission_missing = any(
                _permission_missing(name, capabilities[name])
                for name in missing if name in capabilities
            )
            if not platform_matches:
                availability = OperationalAvailability.UNSUPPORTED_ON_PLATFORM
                reason = "different_platform_adapter"
            elif permission_missing:
                availability = OperationalAvailability.OS_PERMISSION_REQUIRED
                reason = "os_permission_missing"
            elif missing:
                availability = OperationalAvailability.BLOCKED
                reason = "missing_runtime_dependency"
            elif integration.visible_execution:
                availability = OperationalAvailability.APPROVAL_REQUIRED
                reason = "core_approval_required"
            else:
                availability = OperationalAvailability.AVAILABLE
                reason = "read_only_integration_ready"
            requestable = platform_matches and not missing
            items.append(
                OperationalCapabilityItem(
                    f"integration.{integration.integration_id}", integration.label, "integration", availability,
                    current_platform, target_platform, requestable, integration.visible_execution,
                    permission_missing, None, None, "integration_catalog+operation_contract_catalog",
                    reason, required, integration.operation_ids,
                )
            )

        if maturity is not None:
            for entry in sorted(maturity.all().values(), key=lambda item: item.capability_id):
                contract = contract_by_id.get(entry.capability_id)
                required = (contract.capability,) if contract is not None else ()
                target_platform = _platform_from_identifier(entry.capability_id)
                platform_matches = target_platform is None or target_platform == current_platform
                missing = tuple(name for name in required if not _available(capabilities, name))
                permission_missing = any(
                    _permission_missing(name, capabilities[name])
                    for name in missing if name in capabilities
                )
                if entry.readiness is CapabilityReadiness.PLANNED:
                    availability, reason = OperationalAvailability.PLANNED, "development_planned"
                elif entry.readiness is CapabilityReadiness.UNSUPPORTED or not platform_matches:
                    availability, reason = OperationalAvailability.UNSUPPORTED_ON_PLATFORM, "different_platform_adapter"
                elif permission_missing:
                    availability, reason = OperationalAvailability.OS_PERMISSION_REQUIRED, "os_permission_missing"
                elif missing:
                    availability, reason = OperationalAvailability.BLOCKED, "missing_runtime_dependency"
                elif contract is not None:
                    availability, reason = OperationalAvailability.APPROVAL_REQUIRED, "core_approval_required"
                elif entry.readiness is not CapabilityReadiness.OPERATIONAL:
                    availability, reason = OperationalAvailability.CONFIGURATION_REQUIRED, "development_not_operational"
                else:
                    availability, reason = OperationalAvailability.AVAILABLE, "development_evidence_available"
                items.append(
                    OperationalCapabilityItem(
                        f"product.{entry.capability_id}", entry.label, "product_capability", availability,
                        current_platform, target_platform, platform_matches and not missing and (
                            contract is not None or entry.readiness is CapabilityReadiness.OPERATIONAL
                        ),
                        contract is not None, permission_missing, entry.readiness, entry.evidence_status,
                        "capability_maturity_registry", reason, required,
                        (entry.capability_id,) if contract is not None else (),
                    )
                )

        ordered = tuple(sorted(items, key=lambda item: item.capability_id))
        digest_source = "|".join(
            f"{item.capability_id}:{item.availability.value}:{item.readiness}:{item.evidence_status}"
            for item in ordered
        )
        snapshot_id = sha256(f"{current_platform}|{digest_source}".encode("utf-8")).hexdigest()[:20]
        return OperationalCapabilityReadinessSnapshot(snapshot_id, observed_at, current_platform, ordered)


def _available(capabilities: Mapping[str, Capability], name: str) -> bool:
    capability = capabilities.get(name)
    return capability.available if capability is not None else False


def _platform_name(snapshot: Mapping[str, object]) -> str:
    return _normalized_platform(str(snapshot.get("system") or snapshot.get("name") or "unknown"))


def _normalized_platform(value: str) -> str:
    normalized = value.casefold().strip()
    if normalized in {"darwin", "macos", "mac", "osx"}:
        return "macOS"
    if normalized.startswith("win"):
        return "Windows"
    if normalized in {"linux", "lubuntu", "ubuntu"}:
        return "Linux"
    return "unknown"


def _platform_from_identifier(identifier: str) -> str | None:
    prefix = identifier.split(".", 1)[0].casefold()
    return {"macos": "macOS", "windows": "Windows", "linux": "Linux"}.get(prefix)


def _permission_missing(name: str, capability: Capability) -> bool:
    details = capability.details
    if name == "window_management":
        return details.get("process_trusted") is False
    if name == "calendar":
        return details.get("authorization_status") in {"denied", "restricted", "not_determined", "unknown", None}
    if name in {"speech_input", "speech_input_permission"}:
        statuses = (
            details.get("authorization_status"), details.get("microphone_status"),
            details.get("speech_recognition_status"), details.get("status"),
        )
        return any(value in {"denied", "restricted", "not_determined", "permission_not_determined"} for value in statuses)
    return False


def _runtime_label(name: str) -> str:
    return {
        "platform": "Platformkörnyezet", "filesystem": "Fájlrendszer", "network": "Hálózat",
        "ollama": "Helyi Ollama", "applications": "Alkalmazások", "window_management": "Ablakkezelés",
        "clipboard": "Vágólap", "notifications": "Értesítések", "calendar": "Naptár",
        "developer_tools": "Fejlesztői eszközök", "speech_output": "Beszédkimenet",
        "speech_input": "Beszédbemenet", "speech_input_permission": "Beszédbemeneti engedély",
    }.get(name, name.replace("_", " ").capitalize())
