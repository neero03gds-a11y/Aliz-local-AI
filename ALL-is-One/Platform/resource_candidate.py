"""Platform-neutral, read-only local resource search data contracts.

The Platform layer reports filesystem facts only.  A candidate is not an
instruction to open, reveal or otherwise use a resource; those later actions
remain subject to the Core, Skills and Integrations boundaries.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class LocalResourceKind(StrEnum):
    """Kinds that can be established without reading a resource's content."""

    FILE = "file"
    DIRECTORY = "directory"


@dataclass(frozen=True, slots=True)
class LocalResourceCandidate:
    """One read-only local filesystem match supplied by a Platform adapter."""

    display_name: str
    absolute_path: str
    relative_path: str
    kind: LocalResourceKind
