from Core.provider_operating_contract import ProviderConversationMode, ProviderOperatingContract
from Core.verified_core_context import VerifiedCoreContext


def test_provider_operating_contract_renders_compact_passport_and_handshake() -> None:
    context = VerifiedCoreContext(
        "ALL-is-One",
        "Core-governed digital assistant system",
        "1.0",
        "ALL-is-One Core governs identity, rules, approvals and canonical local state.",
        "openai",
        "test-model",
        "remote",
        "not_shared",
        "not_shared",
        "one_turn_not_persisted",
    )

    rendered = context.provider_text("Szia!")
    diagnostic = context.diagnostic()

    assert "ALL-is-One Provider Passport" in rendered
    assert "contract_id: all-is-one-provider-operating-contract" in rendered
    assert "conversation_mode: direct_ai_chat" in rendered
    assert "unified ALL-is-One voice" in rendered
    assert "you do not receive that authority" in rendered
    assert "lead with the verified capabilities and skills" in rendered
    assert "A model response cannot authorize or execute a local action." in rendered
    assert diagnostic["provider_operating_contract"]["contract_version"] == "1.2"
    assert diagnostic["provider_operating_contract"]["interaction_voice"] == "unified ALL-is-One system voice with explicit provider attribution"
    assert diagnostic["request_handshake"]["data_route"] == "remote"


def test_provider_operating_contract_includes_only_declared_temporary_history() -> None:
    context = VerifiedCoreContext(
        "ALL-is-One", "Core-governed system", "1.0", "Core authority.",
        "openai", "test-model", "remote", "not_shared", "not_shared", "temporary",
    )

    rendered = context.provider_text(
        "Nyisd meg.",
        conversation_history=(("user", "A naptárról beszéljünk."), ("assistant", "Rendben.")),
    )

    assert "Temporary Conversation History" in rendered
    assert "user: A naptárról beszéljünk." in rendered
    assert "not canonical Memory" in rendered


def test_provider_operating_contract_declares_local_speech_transcript_mode() -> None:
    context = VerifiedCoreContext(
        "ALL-is-One", "Core-governed system", "1.0", "Core authority.",
        "openai", "test-model", "remote", "not_shared", "not_shared", "temporary",
    )

    rendered = context.provider_text("Halló", input_mode="conversation")

    assert "input_mode: conversation" in rendered
    assert "local speech-recognition transcript" in rendered
    assert "you receive no audio recording" in rendered
    assert "do not claim that you control playback" in rendered


def test_provider_operating_contract_rejects_blank_handshake_facts() -> None:
    contract = ProviderOperatingContract()

    try:
        contract.handshake_facts(
            conversation_mode=ProviderConversationMode.DIRECT_AI_CHAT,
            data_route="",
            memory_sharing="not_shared",
            workspace_sharing="not_shared",
        )
    except ValueError as error:
        assert "cannot be blank" in str(error)
    else:
        raise AssertionError("Expected blank handshake data to be rejected.")
