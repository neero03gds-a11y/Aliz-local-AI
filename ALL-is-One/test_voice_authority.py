from Core.decision import PolicyLevel
from Core.voice_authority import (
    SpeakerRecognitionState, VoiceAuthorityProfile, VoiceAuthorityRegistry,
    VoiceAuthorityRole, VoiceDirectiveGate, VoiceDirectiveStatus,
)


def test_unknown_or_unverified_speakers_are_conversation_only() -> None:
    profile = VoiceAuthorityProfile("guest-1", "Vendég", VoiceAuthorityRole.LIMITED_OPERATOR, "opaque-ref")
    gate = VoiceDirectiveGate()
    assert gate.assess(None, SpeakerRecognitionState.UNKNOWN, PolicyLevel.LOW) is VoiceDirectiveStatus.CONVERSATION_ONLY
    assert gate.assess(profile, SpeakerRecognitionState.RECOGNIZED, PolicyLevel.LOW) is VoiceDirectiveStatus.CONVERSATION_ONLY


def test_verified_roles_remain_bounded_by_policy_level() -> None:
    gate = VoiceDirectiveGate()
    limited = VoiceAuthorityProfile("operator", "Kezelő", VoiceAuthorityRole.LIMITED_OPERATOR)
    owner = VoiceAuthorityProfile("owner", "Tulajdonos", VoiceAuthorityRole.OWNER)
    assert gate.assess(limited, SpeakerRecognitionState.VERIFIED, PolicyLevel.LOW) is VoiceDirectiveStatus.ALLOWED_FOR_POLICY_REVIEW
    assert gate.assess(limited, SpeakerRecognitionState.VERIFIED, PolicyLevel.MEDIUM) is VoiceDirectiveStatus.CONVERSATION_ONLY
    assert gate.assess(owner, SpeakerRecognitionState.VERIFIED, PolicyLevel.HIGH) is VoiceDirectiveStatus.FRESH_AUTHENTICATION_REQUIRED


def test_registry_holds_only_explicit_metadata_and_can_remove_a_profile() -> None:
    registry = VoiceAuthorityRegistry()
    profile = registry.register(VoiceAuthorityProfile("owner", "Gábor", VoiceAuthorityRole.OWNER))
    assert registry.get("owner") is profile
    assert registry.remove("owner") is profile
    assert registry.get("owner") is None
