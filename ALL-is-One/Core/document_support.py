"""Truthful, non-executable document handling declarations."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


@dataclass(frozen=True, slots=True)
class DocumentSupportDescriptor:
    family_id: str
    extensions: tuple[str, ...]
    declared_operations: tuple[str, ...]
    bounded_text: bool = False
    content_understanding: bool = False
    dedicated_application_adapter: bool = False

    def __post_init__(self) -> None:
        if not self.family_id.strip() or not self.extensions or not self.declared_operations:
            raise ValueError("Document support descriptors require identity, extensions and operations.")
        normalized = tuple(item.casefold().lstrip(".") for item in self.extensions)
        if any(not item for item in normalized) or len(set(normalized)) != len(normalized):
            raise ValueError("Document extensions must be non-empty and unique.")
        object.__setattr__(self, "extensions", normalized)


@dataclass(frozen=True, slots=True)
class DocumentSupportAssessment:
    filename: str
    family_id: str
    known_type: bool
    declared_operations: tuple[str, ...]
    bounded_text: bool
    content_understanding: bool
    dedicated_application_adapter: bool
    limitation: str

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType({
            "filename": self.filename,
            "family_id": self.family_id,
            "known_type": self.known_type,
            "declared_operations": self.declared_operations,
            "bounded_text": self.bounded_text,
            "content_understanding": self.content_understanding,
            "dedicated_application_adapter": self.dedicated_application_adapter,
            "limitation": self.limitation,
        })


class DocumentSupportCatalog:
    """Describe current contracts without claiming an installed editor or file comprehension."""

    GENERIC_OPEN = ("macos.document.open",)

    def __init__(self, descriptors: tuple[DocumentSupportDescriptor, ...] | None = None) -> None:
        registered = descriptors or self.default_descriptors()
        self._by_extension: dict[str, DocumentSupportDescriptor] = {}
        for descriptor in registered:
            for extension in descriptor.extensions:
                if extension in self._by_extension:
                    raise ValueError("Document extensions must belong to one family only.")
                self._by_extension[extension] = descriptor

    def assess(self, filename: str) -> DocumentSupportAssessment:
        name = filename.strip()
        if not name:
            raise ValueError("Document support assessment requires a filename.")
        normalized = name.casefold()
        extension = next(
            (item for item in sorted(self._by_extension, key=len, reverse=True)
             if normalized.endswith(f".{item}")),
            "",
        )
        descriptor = self._by_extension.get(extension)
        if descriptor is None:
            return DocumentSupportAssessment(
                name, "unknown", False, self.GENERIC_OPEN, False, False, False,
                "A rendszer csak az alapértelmezett alkalmazással való megnyitást kérheti; "
                "tartalomkezeléshez dedikált adapter szükséges.",
            )
        limitation = (
            "Korlátozott UTF-8 szövegcsere helyreállítási másolattal; nincs dokumentumszemantika."
            if descriptor.bounded_text else
            "Csak megnyitási szerződés; olvasáshoz vagy módosításhoz dedikált adapter szükséges."
        )
        return DocumentSupportAssessment(
            name,
            descriptor.family_id,
            True,
            descriptor.declared_operations,
            descriptor.bounded_text,
            descriptor.content_understanding,
            descriptor.dedicated_application_adapter,
            limitation,
        )

    @staticmethod
    def default_descriptors() -> tuple[DocumentSupportDescriptor, ...]:
        text_operations = ("macos.document.open", "macos.files.replace_text")
        return (
            DocumentSupportDescriptor(
                "plain_text", ("txt", "md", "log", "csv"), text_operations, bounded_text=True,
            ),
            DocumentSupportDescriptor(
                "structured_text", ("json", "yaml", "yml", "toml", "xml"),
                text_operations, bounded_text=True,
            ),
            DocumentSupportDescriptor(
                "source_code",
                ("py", "js", "jsx", "ts", "tsx", "html", "css", "sh", "swift"),
                text_operations,
                bounded_text=True,
            ),
            DocumentSupportDescriptor("pdf", ("pdf",), DocumentSupportCatalog.GENERIC_OPEN),
            DocumentSupportDescriptor(
                "image", ("png", "jpg", "jpeg", "heic", "gif", "webp", "svg"),
                DocumentSupportCatalog.GENERIC_OPEN,
            ),
            DocumentSupportDescriptor(
                "office", ("docx", "xlsx", "pptx"), DocumentSupportCatalog.GENERIC_OPEN,
            ),
            DocumentSupportDescriptor(
                "apple_productivity", ("pages", "numbers", "key"),
                DocumentSupportCatalog.GENERIC_OPEN,
            ),
            DocumentSupportDescriptor(
                "archive", ("zip", "tar", "tar.gz", "tgz"), DocumentSupportCatalog.GENERIC_OPEN,
            ),
        )
