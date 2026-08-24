from __future__ import annotations

from Core.integration_catalog import IntegrationCatalog, IntegrationDescriptor


def test_default_integration_catalog_describes_existing_visual_use_boundaries() -> None:
    catalog = IntegrationCatalog()

    assert catalog.supports("macos.visual_use", "macos.finder.reveal")
    assert catalog.supports("windows.visual_use", "windows.application.open")
    assert catalog.supports("linux.visual_use", "linux.application.open")
    assert catalog.supports("linux.window_management", "linux.window.minimize")
    assert catalog.supports("linux.clipboard_write", "linux.clipboard.write_text")
    assert catalog.supports("linux.notification_delivery", "linux.notification.deliver")
    assert catalog.supports("windows.file_creation", "windows.files.create_text_file")
    assert catalog.supports("windows.file_copying", "windows.files.copy_file")
    assert not catalog.supports("macos.visual_use", "windows.application.open")
    assert catalog.supports("macos.file_disposition", "macos.files.trash")
    assert catalog.supports("macos.file_disposition", "macos.files.restore_from_trash")
    assert [item.integration_id for item in catalog.all(platform="macos")] == [
        "macos.visual_use",
        "macos.window_management",
        "macos.application_lifecycle",
        "macos.file_disposition",
        "macos.file_creation",
        "macos.file_movement",
        "macos.file_copying",
        "macos.file_picker",
        "macos.file_editing",
        "macos.clipboard_read",
        "macos.clipboard_write",
        "macos.calendar_read",
        "macos.calendar_write",
        "macos.shortcuts_catalog",
        "macos.shortcuts_execution",
        "macos.speech_preview",
        "macos.speech_input_permission",
        "macos.speech_transcription",
    ]
    assert catalog.supports("macos.shortcuts_execution", "macos.shortcuts.run")
    assert catalog.supports("macos.file_editing", "macos.files.replace_text")
    assert catalog.supports("macos.file_copying", "macos.files.copy_file")
    assert catalog.supports("macos.file_picker", "macos.files.present_picker")
    assert catalog.supports("macos.clipboard_read", "macos.clipboard.read_text")
    assert catalog.supports("macos.clipboard_write", "macos.clipboard.write_text")
    assert catalog.supports("macos.calendar_read", "macos.calendar.read_events")
    assert catalog.supports("macos.calendar_write", "macos.calendar.create_event")
    assert catalog.supports("macos.calendar_write", "macos.calendar.update_event")
    assert catalog.supports("macos.calendar_write", "macos.calendar.delete_event")
    assert catalog.supports("macos.speech_preview", "macos.speech.preview_voice")
    assert catalog.supports("macos.speech_input_permission", "macos.speech.request_input_access")
    assert catalog.supports("macos.speech_transcription", "macos.speech.transcribe_once")


def test_integration_catalog_rejects_duplicate_identity_and_empty_operations() -> None:
    descriptor = IntegrationDescriptor("example", "test", "Example", ("example.open",))
    try:
        IntegrationCatalog((descriptor, descriptor))
    except ValueError as error:
        assert "unique" in str(error)
    else:
        raise AssertionError("Duplicate Integration ids must be rejected.")

    try:
        IntegrationDescriptor("empty", "test", "Empty", ())
    except ValueError as error:
        assert "operation" in str(error)
    else:
        raise AssertionError("An Integration must declare supported operations.")
