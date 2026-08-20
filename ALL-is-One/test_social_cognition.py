import pytest

from Core.social_cognition import SocialCognitionEntry, SocialCognitionService, SocialTruthStatus


def test_social_cognition_is_evidence_labeled_and_does_not_grant_authority() -> None:
    entry = SocialCognitionEntry("person:gabor", "owner", "primary_user", "pref.hu", SocialTruthStatus.OBSERVED, ("e1",), 1.0, True)
    diagnostic = SocialCognitionService().snapshot((entry,))
    assert diagnostic["authority_is_external"] is True
    assert diagnostic["grants_authority"] is False


def test_inferred_person_cannot_receive_instruction_authority() -> None:
    with pytest.raises(ValueError, match="cannot gain instruction authority"):
        SocialCognitionEntry("person:x", "guest", "unknown", None, SocialTruthStatus.INFERRED, ("e1",), 0.4, True)
