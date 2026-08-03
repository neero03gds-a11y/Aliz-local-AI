from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Core.document_support import DocumentSupportCatalog, DocumentSupportDescriptor
from test_core import FakePlatform, _constitution, _engine_runtime


def test_text_support_is_bounded_and_does_not_claim_understanding() -> None:
    assessment = DocumentSupportCatalog().assess("README.MD")

    assert assessment.family_id == "plain_text"
    assert assessment.known_type is True
    assert assessment.declared_operations == (
        "macos.document.open", "macos.files.replace_text",
    )
    assert assessment.bounded_text is True
    assert assessment.content_understanding is False
    assert assessment.dedicated_application_adapter is False


def test_binary_and_unknown_documents_claim_opening_only() -> None:
    catalog = DocumentSupportCatalog()

    pdf = catalog.assess("report.pdf")
    unknown = catalog.assess("design.proprietary")

    assert pdf.family_id == "pdf" and pdf.declared_operations == ("macos.document.open",)
    assert pdf.bounded_text is False and pdf.content_understanding is False
    assert unknown.known_type is False and unknown.family_id == "unknown"
    assert "dedikált adapter" in unknown.limitation


def test_compound_extension_and_duplicate_registration_are_deterministic() -> None:
    assessment = DocumentSupportCatalog().assess("backup.TAR.GZ")
    assert assessment.family_id == "archive"

    duplicate = DocumentSupportDescriptor("duplicate", ("pdf",), ("macos.document.open",))
    try:
        DocumentSupportCatalog((duplicate, duplicate))
    except ValueError as error:
        assert "one family" in str(error)
    else:
        raise AssertionError("Duplicate document extension registration was accepted.")


def test_core_exposes_document_support_only_while_ready() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        try:
            core.inspect_document_support("note.txt")
        except RuntimeError as error:
            assert "READY" in str(error)
        else:
            raise AssertionError("A stopped Core exposed document support.")
        core.start(_engine_runtime(FakePlatform()))
        description = core.inspect_document_support("sheet.xlsx").describe()
        assert description["family_id"] == "office"
        assert description["content_understanding"] is False
        core.stop()
