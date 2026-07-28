"""Preparation-only voice authority model; no audio or biometric data is stored."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.decision import PolicyLevel


class VoiceAuthorityRole(StrEnum):
    GUEST = "guest"
    LIMITED_OPERATOR = "limited_operator"
    DELEGATED_CONTROLLER = "delegated_controller"
    OWNER = "owner"


class SpeakerRecognitionState(StrEnum):
    UNKNOWN = "unknown"
    RECOGNIZED = "recognized"
    VERIFIED = "verified"


class VoiceDirectiveStatus(StrEnum):
    CONVERSATION_ONLY = "conversation_only"
    ALLOWED_FOR_POLICY_REVIEW = "allowed_for_policy_review"
    FRESH_AUTHENTICATION_REQUIRED = "fresh_authentication_required"


@dataclass(frozen=True, slots=True)
class VoiceAuthorityProfile:
    """One owner-managed authority record, without a voiceprint or recording."""

    profile_id: str
    display_name: str
    role: VoiceAuthorityRole
    voice_profile_reference: str | None = None

    def __post_init__(self) -> None:
        if not self.profile_id.strip() or not self.display_name.strip():
            raise ValueError("A voice authority profile requires an identifier and display name.")
        if self.voice_profile_reference is not None and not self.voice_profile_reference.strip():
            raise ValueError("A voice profile reference must be opaque and non-empty when supplied.")


class VoiceAuthorityRegistry:
    """Explicit profiles only; actual speaker recognition is a future adapter concern."""

    def __init__(self) -> None:
        self._profiles: dict[str, VoiceAuthorityProfile] = {}

    def register(self, profile: VoiceAuthorityProfile) -> VoiceAuthorityProfile:
        existing = self._profiles.get(profile.profile_id)
        if existing is not None and existing != profile:
            raise ValueError("Replace or remove an existing voice authority profile explicitly.")
        self._profiles[profile.profile_id] = profile
        return profile

    def get(self, profile_id: str) -> VoiceAuthorityProfile | None:
        return self._profiles.get(profile_id)

    def remove(self, profile_id: str) -> VoiceAuthorityProfile | None:
        return self._profiles.pop(profile_id, None)


class VoiceDirectiveGate:
    """Separate conversation participation from control authority."""

    def assess(
        self, profile: VoiceAuthorityProfile | None, recognition: SpeakerRecognitionState, policy_level: PolicyLevel
    ) -> VoiceDirectiveStatus:
        if profile is None or recognition is not SpeakerRecognitionState.VERIFIED:
            return VoiceDirectiveStatus.CONVERSATION_ONLY
        if policy_level is PolicyLevel.HIGH:
            return VoiceDirectiveStatus.FRESH_AUTHENTICATION_REQUIRED
        if profile.role is VoiceAuthorityRole.GUEST:
            return VoiceDirectiveStatus.CONVERSATION_ONLY
        if profile.role is VoiceAuthorityRole.LIMITED_OPERATOR and policy_level is not PolicyLevel.LOW:
            return VoiceDirectiveStatus.CONVERSATION_ONLY
        return VoiceDirectiveStatus.ALLOWED_FOR_POLICY_REVIEW
