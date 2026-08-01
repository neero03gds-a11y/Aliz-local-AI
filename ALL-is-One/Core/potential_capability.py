"""Declared development paths from current state to potential capabilities."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class PotentialCapabilityStatus(StrEnum):
    CURRENT = "current"
    POTENTIAL = "potential"
    VISION = "vision"


class CapabilityRequirementKind(StrEnum):
    COMPONENT = "component"
    CAPABILITY = "capability"
    SKILL = "skill"
    INTEGRATION = "integration"
    OPERATION_CONTRACT = "operation_contract"
    POLICY = "policy"
    TEST_EVIDENCE = "test_evidence"
    PLATFORM = "platform"


@dataclass(frozen=True, slots=True)
class CapabilityRequirement:
    kind: CapabilityRequirementKind
    identifier: str

    def __post_init__(self) -> None:
        if not self.identifier.strip():
            raise ValueError("Capability requirements need an identifier.")


@dataclass(frozen=True, slots=True)
class PotentialCapabilityDefinition:
    capability_id: str
    label: str
    requirements: tuple[CapabilityRequirement, ...]
    implementation_path_verified: bool = True

    def __post_init__(self) -> None:
        if not self.capability_id.strip() or not self.label.strip() or not self.requirements:
            raise ValueError("Potential capabilities require identity, label and requirements.")


@dataclass(frozen=True, slots=True)
class PotentialCapabilityAssessment:
    definition: PotentialCapabilityDefinition
    status: PotentialCapabilityStatus
    satisfied: tuple[CapabilityRequirement, ...]
    missing: tuple[CapabilityRequirement, ...]


class PotentialCapabilityService:
    def assess(
        self,
        definition: PotentialCapabilityDefinition,
        *,
        available: frozenset[tuple[CapabilityRequirementKind, str]],
    ) -> PotentialCapabilityAssessment:
        satisfied = tuple(item for item in definition.requirements if (item.kind, item.identifier) in available)
        missing = tuple(item for item in definition.requirements if (item.kind, item.identifier) not in available)
        status = (
            PotentialCapabilityStatus.CURRENT
            if not missing
            else PotentialCapabilityStatus.POTENTIAL
            if definition.implementation_path_verified
            else PotentialCapabilityStatus.VISION
        )
        return PotentialCapabilityAssessment(definition, status, satisfied, missing)


def macos_full_use_definition() -> PotentialCapabilityDefinition:
    """Declared completion target; it grants no macOS authority by itself."""
    requirements = (
        CapabilityRequirement(CapabilityRequirementKind.PLATFORM, "macOS"),
        CapabilityRequirement(CapabilityRequirementKind.CAPABILITY, "filesystem"),
        CapabilityRequirement(CapabilityRequirementKind.CAPABILITY, "applications"),
        CapabilityRequirement(CapabilityRequirementKind.CAPABILITY, "speech_output"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.visual_use"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.file_disposition"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.file_creation"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.file_movement"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.file_copying"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.file_editing"),
        CapabilityRequirement(CapabilityRequirementKind.INTEGRATION, "macos.shortcuts_execution"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.finder.reveal"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.application.open"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.document.open"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.create_file"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.create_text_file"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.create_folder"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.move"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.copy_file"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.replace_text"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.trash"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.files.restore_from_trash"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.window.manage"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.notifications.read"),
        CapabilityRequirement(CapabilityRequirementKind.OPERATION_CONTRACT, "macos.clipboard.use"),
        CapabilityRequirement(CapabilityRequirementKind.POLICY, "macos.risk_levels.configured"),
        CapabilityRequirement(CapabilityRequirementKind.POLICY, "files.removal_mode.configured"),
        CapabilityRequirement(CapabilityRequirementKind.TEST_EVIDENCE, "macos.full_use.acceptance"),
    )
    return PotentialCapabilityDefinition(
        "macos.full_use",
        "Teljes, natív és policy-vezérelt macOS-használat",
        requirements,
        implementation_path_verified=True,
    )
