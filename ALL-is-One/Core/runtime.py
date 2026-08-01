"""Read-only runtime environment made available to the Core."""

from __future__ import annotations

from dataclasses import dataclass

from Core.Identity.Constitution.IdentityConstitution import ConstitutionReference
from Core.Identity.identity import IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Core.ai_provider import AIProviderService
from Core.ai_interaction import AIInteractionService
from Core.capability_registry import CapabilityRegistry
from Core.records import RecordStore
from Core.integrity import IntegrityService
from Core.storage import StorageService
from Core.skill_runtime import SkillRuntime
from Core.self_model import SelfModelService
from Core.session_safety import SessionSafetyService
from Core.Identity.local_platform_authentication import LocalPlatformAuthenticationService
from Engine.runtime import EngineRuntime
from Core.cognition_service import CognitionServiceBoundary


@dataclass(frozen=True, slots=True)
class CoreRuntime:
    """The Core's constitution-aligned view of the running system."""

    engine_runtime: EngineRuntime
    constitution: ConstitutionReference
    capabilities: CapabilityRegistry
    identities: IdentityRegistry
    security: SecurityFoundation
    records: RecordStore
    storage: StorageService | None = None
    ai_providers: AIProviderService | None = None
    ai_interactions: AIInteractionService | None = None
    skills: SkillRuntime | None = None
    self_model: SelfModelService | None = None
    integrity: IntegrityService | None = None
    session_safety: SessionSafetyService | None = None
    local_platform_authentication: LocalPlatformAuthenticationService | None = None
    cognition: CognitionServiceBoundary | None = None
