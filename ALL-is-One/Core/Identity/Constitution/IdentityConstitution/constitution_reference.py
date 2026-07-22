"""Read-only runtime reference to the adopted ALL-is-One Constitution."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re


class ConstitutionReferenceError(RuntimeError):
    """Raised when the canonical Constitution cannot be read."""


@dataclass(frozen=True, slots=True)
class ConstitutionReference:
    """Identify the human-readable Constitution used by this Core runtime."""

    path: Path
    version: str
    content_digest: str

    @classmethod
    def load(cls, path: str | Path) -> "ConstitutionReference":
        constitution_path = Path(path).expanduser().resolve()
        try:
            content = constitution_path.read_text(encoding="utf-8")
        except OSError as error:
            raise ConstitutionReferenceError(
                f"Could not read the ALL-is-One Constitution: {constitution_path}"
            ) from error
        match = re.search(r"\*\*Verzió:\*\*\s*([^\n]+)", content)
        if match is None:
            raise ConstitutionReferenceError("The Constitution does not declare a version.")
        return cls(
            path=constitution_path,
            version=match.group(1).strip(),
            content_digest=sha256(content.encode("utf-8")).hexdigest(),
        )
