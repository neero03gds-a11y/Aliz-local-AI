from Core.dictation_draft import DictationDraftService


def test_dictation_remains_an_editable_unsent_local_draft() -> None:
    service = DictationDraftService()
    draft = service.create("Nyisd meg a naptárat")
    edited = service.replace_text(draft, "Nyisd meg a Calendar alkalmazást")
    assert edited.draft_id == draft.draft_id
    assert edited.source == "user_edited"
    assert edited.text == "Nyisd meg a Calendar alkalmazást"
