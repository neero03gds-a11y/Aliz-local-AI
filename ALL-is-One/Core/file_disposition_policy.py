"""Core-owned policy model for user-visible file removal semantics.

This module declares defaults and risk boundaries only. It does not touch the
filesystem, register executable operations or grant authority to an adapter.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class FileRemovalMode(StrEnum):
    TRASH = "trash"
    PERMANENT = "permanent"


class FileRemovalRisk(StrEnum):
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True, slots=True)
class FileRemovalSettings:
    """User-configurable removal preference with a recoverable default."""

    default_mode: FileRemovalMode = FileRemovalMode.TRASH


@dataclass(frozen=True, slots=True)
class FileRemovalRequirements:
    mode: FileRemovalMode
    risk: FileRemovalRisk
    recoverable: bool
    requires_explicit_confirmation: bool
    requires_fresh_authentication: bool
    warning_code: str | None = None


class FileDispositionPolicy:
    """Resolve removal wording into policy requirements, never execution."""

    def requirements(
        self,
        *,
        requested_mode: FileRemovalMode | None = None,
        settings: FileRemovalSettings = FileRemovalSettings(),
    ) -> FileRemovalRequirements:
        mode = requested_mode or settings.default_mode
        if mode is FileRemovalMode.PERMANENT:
            return FileRemovalRequirements(
                mode=mode,
                risk=FileRemovalRisk.HIGH,
                recoverable=False,
                requires_explicit_confirmation=True,
                requires_fresh_authentication=True,
                warning_code="permanent_deletion_not_recommended",
            )
        return FileRemovalRequirements(
            mode=FileRemovalMode.TRASH,
            risk=FileRemovalRisk.MEDIUM,
            recoverable=True,
            requires_explicit_confirmation=False,
            requires_fresh_authentication=False,
        )
