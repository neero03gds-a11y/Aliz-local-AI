from Core.cognition_interaction_contract import (
    CognitionInteractionContractService,
    CognitionInteractionStatus,
)
from Core.display_localization import (
    DisplayLocale,
    hungarian_action_label,
    hungarian_status_label,
    localized_action_label,
    localized_status_label,
    normalize_display_locale,
)
from Core.response_composition import ResponseLanguage


def test_common_machine_statuses_have_hungarian_display_labels() -> None:
    assert hungarian_status_label("ready") == "Készen áll"
    assert hungarian_status_label("provider_failed") == "Az AI-szolgáltató nem válaszolt"
    assert hungarian_status_label("not_configured") == "Nincs beállítva"
    assert hungarian_action_label("additional_context") == "További információ megadása"


def test_unknown_machine_code_is_never_exposed_as_snake_case() -> None:
    assert hungarian_status_label("future_status") == "Ismeretlen állapot"


def test_locale_catalog_uses_hungarian_default_and_english_pack() -> None:
    assert normalize_display_locale(None) is DisplayLocale.HUNGARIAN
    assert normalize_display_locale("en_GB") is DisplayLocale.ENGLISH
    assert normalize_display_locale("de-DE") is DisplayLocale.HUNGARIAN
    assert localized_status_label("ready", "en-US") == "Ready"
    assert localized_action_label("retry", "en-US") == "Retry"


def test_cognition_diagnostic_keeps_code_and_adds_hungarian_display_text() -> None:
    view = CognitionInteractionContractService().provider_failure(
        language=ResponseLanguage.HUNGARIAN
    )
    diagnostic = dict(view.diagnostic())

    assert view.status is CognitionInteractionStatus.PROVIDER_FAILED
    assert diagnostic["status"] == "provider_failed"
    assert diagnostic["status_label"] == "Az AI-szolgáltató nem válaszolt"
    assert diagnostic["required_user_action"] == "retry"
    assert diagnostic["required_user_action_label"] == "Újrapróbálás"


def test_cognition_diagnostic_uses_selected_english_language_pack() -> None:
    view = CognitionInteractionContractService().provider_failure(
        language=ResponseLanguage.ENGLISH
    )
    diagnostic = dict(view.diagnostic())

    assert diagnostic["status"] == "provider_failed"
    assert diagnostic["status_label"] == "The AI provider did not respond"
    assert diagnostic["required_user_action_label"] == "Retry"
