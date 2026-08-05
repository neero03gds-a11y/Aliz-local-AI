from __future__ import annotations

from Core.intent_translation import AIIntentTranslator, LocalIntentKind


def test_intent_translator_accepts_only_the_declared_json_contract() -> None:
    translated = AIIntentTranslator.parse(
        '{"intent":"open_in_vscode","target_name":"ALL-is-One"}'
    )

    assert translated is not None
    assert translated.kind is LocalIntentKind.OPEN_IN_VSCODE
    assert translated.target_name == "ALL-is-One"
    finder = AIIntentTranslator.parse(
        '{"intent":"reveal_in_finder","target_name":"ALL-is-One"}'
    )
    assert finder is not None and finder.kind is LocalIntentKind.REVEAL_IN_FINDER
    application = AIIntentTranslator.parse(
        '{"intent":"open_application","target_name":"Calendar"}'
    )
    assert application is not None and application.kind is LocalIntentKind.OPEN_APPLICATION
    assert application.target_name == "Calendar"
    assert AIIntentTranslator.parse('{"intent":"open_in_vscode","target_name":"/Users/example"}') is None
    assert AIIntentTranslator.parse('```json\n{"intent":"unknown","target_name":null}\n```') is None
    assert AIIntentTranslator.parse('{"intent":"open_in_terminal","target_name":"ALL-is-One"}') is None
    assert AIIntentTranslator.parse('{"intent":"unknown","target_name":null,"command":"open"}') is None


def test_intent_translation_prompt_exposes_only_bounded_application_names() -> None:
    prompt = AIIntentTranslator.prompt(
        "Nyisd meg a naptárat.", known_application_names=("Calendar", "Code")
    )

    assert "Calendar" in prompt
    assert "Code" in prompt
    assert "open_application" in prompt
    assert "/Applications" not in prompt


def test_intent_translation_prompt_can_resolve_a_bounded_conversation_follow_up() -> None:
    prompt = AIIntentTranslator.prompt(
        "Akkor nyisd meg.",
        known_application_names=("Calendar",),
        conversation_history=(("user", "A naptárral szeretnék dolgozni."),),
    )

    assert "Temporary conversation history" in prompt
    assert "A naptárral szeretnék dolgozni." in prompt
    assert "Akkor nyisd meg." in prompt
