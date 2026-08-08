"""Explainable, non-mutating review for a future owner security-settings change."""

from __future__ import annotations

from dataclasses import dataclass

from Core.security_configuration import SecuritySettings


@dataclass(frozen=True, slots=True)
class SecuritySettingsReview:
    current: SecuritySettings
    candidate: SecuritySettings
    warnings: tuple[str, ...]
    requires_explicit_owner_confirmation: bool = True


class SecuritySettingsReviewService:
    """Describe the security impact before a later UI may request a change."""

    def prepare(self, current: SecuritySettings, candidate: SecuritySettings) -> SecuritySettingsReview:
        warnings: list[str] = []
        if candidate.high_risk_confirmation_seconds > current.high_risk_confirmation_seconds:
            warnings.append("A high-risk visszakérdezési időablak hosszabb lesz.")
        if candidate.fresh_authentication_seconds > current.fresh_authentication_seconds:
            warnings.append("A friss platformhitelesítés időablaka hosszabb lesz.")
        if candidate.high_risk_confirmation_seconds > 900:
            warnings.append(
                "A high-risk visszakérdezési időablak 15 percnél hosszabb; ez nem javasolt."
            )
        if candidate.fresh_authentication_seconds > 900:
            warnings.append(
                "A friss platformhitelesítés időablaka 15 percnél hosszabb; ez nem javasolt."
            )
        if not candidate.allow_active_owner_session_for_medium:
            warnings.append("A medium műveletek ismét külön jóváhagyást kérnek majd.")
        if candidate.profile.value == "convenient":
            warnings.append("A kényelmi profil eltérhet a javasolt biztonsági alapértéktől.")
        if candidate.profile.value == "custom":
            warnings.append("Az egyedi értékeket a tulajdonos saját felelősségre választja.")
        return SecuritySettingsReview(current, candidate, tuple(warnings))
