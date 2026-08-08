"""Small, owner-controlled security settings model for future Interaction surfaces."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class SecurityExperienceProfile(StrEnum):
    RECOMMENDED = "recommended"
    CONVENIENT = "convenient"
    STRICT = "strict"
    CUSTOM = "custom"


@dataclass(frozen=True, slots=True)
class SecuritySettings:
    """Manual owner settings; encrypted saving is separate from any UI surface."""

    profile: SecurityExperienceProfile = SecurityExperienceProfile.RECOMMENDED
    high_risk_confirmation_seconds: int = 120
    fresh_authentication_seconds: int = 120
    allow_active_owner_session_for_medium: bool = True

    MINIMUM_SECONDS = 30
    # A finite technical ceiling prevents overflow and accidental permanent
    # authority. Values above 15 minutes remain strongly discouraged.
    MAXIMUM_SECONDS = 30 * 24 * 60 * 60

    def __post_init__(self) -> None:
        for label, value in (
            ("High-risk confirmation", self.high_risk_confirmation_seconds),
            ("Fresh authentication", self.fresh_authentication_seconds),
        ):
            if not self.MINIMUM_SECONDS <= value <= self.MAXIMUM_SECONDS:
                raise ValueError(
                    f"{label} must be between {self.MINIMUM_SECONDS} and {self.MAXIMUM_SECONDS} seconds."
                )

    def describe(self) -> dict[str, object]:
        return {
            "profile": self.profile.value,
            "high_risk_confirmation_seconds": self.high_risk_confirmation_seconds,
            "fresh_authentication_seconds": self.fresh_authentication_seconds,
            "allow_active_owner_session_for_medium": self.allow_active_owner_session_for_medium,
            "manual_change_required": True,
        }
