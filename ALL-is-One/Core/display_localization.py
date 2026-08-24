"""Locale-aware display labels for stable internal status codes.

Machine-readable codes remain language-neutral for persistence and platform
contracts. Interaction surfaces render this catalogue instead of exposing raw
codes. Hungarian is the product default; English is the first fallback pack.
"""

from __future__ import annotations

from enum import Enum, StrEnum


class DisplayLocale(StrEnum):
    HUNGARIAN = "hu-HU"
    ENGLISH = "en-US"


DEFAULT_DISPLAY_LOCALE = DisplayLocale.HUNGARIAN
FALLBACK_DISPLAY_LOCALE = DisplayLocale.ENGLISH


_STATUS_LABELS = {
    DisplayLocale.HUNGARIAN: {
        "created": "Létrehozva", "ready": "Készen áll",
        "degraded": "Korlátozottan működik", "stopped": "Leállítva",
        "starting": "Indítás folyamatban", "stopping": "Leállítás folyamatban",
        "failed": "Sikertelen", "unknown": "Ismeretlen",
        "not_configured": "Nincs beállítva", "not_implemented": "Még nincs megvalósítva",
        "not_integrated": "Még nincs bekötve", "configured": "Beállítva",
        "available": "Elérhető", "unavailable": "Nem érhető el",
        "planned": "Tervezett", "active": "Aktív", "paused": "Szüneteltetve",
        "completed": "Befejezve", "cancelled": "Megszakítva",
        "restricted": "Korlátozott", "observed": "Megfigyelve",
        "declared": "Regisztrálva", "ephemeral": "Átmeneti",
        "live": "Élő állapot", "preview": "Előnézet", "vision": "Jövőkép",
        "error": "Hiba", "answer": "Válasz elkészült",
        "local_response": "Helyi válasz elkészült",
        "waiting_for_consent": "Jóváhagyásra vár",
        "provider_handoff_ready": "AI-segítség előkészítve",
        "needs_context": "További információ szükséges",
        "needs_review": "Felülvizsgálat szükséges",
        "provider_failed": "Az AI-szolgáltató nem válaszolt",
        "proposed": "Javaslat elkészült", "approval_required": "Jóváhagyás szükséges",
        "approved": "Jóváhagyva", "rejected": "Elutasítva",
        "executed": "Végrehajtva", "success": "Sikeres",
        "permission_not_determined": "Még nincs engedélyezve",
        "ready_for_explicit_integration": "Engedélyezve és használatra kész",
        "low": "Alacsony kockázat", "medium": "Közepes kockázat",
        "high": "Magas kockázat", "none": "Nincs", "pending": "Függőben",
        "required": "Szükséges", "not_required": "Nem szükséges",
        "informational": "Tájékoztató", "warning": "Figyelmeztetés",
        "critical": "Kritikus",
    },
    DisplayLocale.ENGLISH: {
        "created": "Created", "ready": "Ready", "degraded": "Limited operation",
        "stopped": "Stopped", "starting": "Starting", "stopping": "Stopping",
        "failed": "Failed", "unknown": "Unknown", "not_configured": "Not configured",
        "not_implemented": "Not implemented", "not_integrated": "Not integrated",
        "configured": "Configured", "available": "Available", "unavailable": "Unavailable",
        "planned": "Planned", "active": "Active", "paused": "Paused",
        "completed": "Completed", "cancelled": "Cancelled", "restricted": "Restricted",
        "observed": "Observed", "declared": "Registered", "ephemeral": "Temporary",
        "live": "Live", "preview": "Preview", "vision": "Vision", "error": "Error",
        "answer": "Answer ready", "local_response": "Local answer ready",
        "waiting_for_consent": "Waiting for approval",
        "provider_handoff_ready": "AI assistance ready",
        "needs_context": "More information required", "needs_review": "Review required",
        "provider_failed": "The AI provider did not respond", "proposed": "Proposal ready",
        "approval_required": "Approval required", "approved": "Approved",
        "rejected": "Rejected", "executed": "Executed", "success": "Successful",
        "permission_not_determined": "Permission not determined",
        "ready_for_explicit_integration": "Approved and ready to use",
        "low": "Low risk", "medium": "Medium risk", "high": "High risk",
        "none": "None", "pending": "Pending", "required": "Required",
        "not_required": "Not required", "informational": "Informational",
        "warning": "Warning", "critical": "Critical",
    },
}

_ACTION_LABELS = {
    DisplayLocale.HUNGARIAN: {
        "none": "Nincs további teendő", "remote_consent": "Távoli AI-használat jóváhagyása",
        "additional_context": "További információ megadása", "review": "Felülvizsgálat",
        "retry": "Újrapróbálás",
    },
    DisplayLocale.ENGLISH: {
        "none": "No further action", "remote_consent": "Approve remote AI use",
        "additional_context": "Provide more information", "review": "Review",
        "retry": "Retry",
    },
}

_UNKNOWN_STATUS = {
    DisplayLocale.HUNGARIAN: "Ismeretlen állapot",
    DisplayLocale.ENGLISH: "Unknown status",
}
_UNKNOWN_ACTION = {
    DisplayLocale.HUNGARIAN: "Ismeretlen teendő",
    DisplayLocale.ENGLISH: "Unknown action",
}
_NO_DATA = {DisplayLocale.HUNGARIAN: "Nincs adat", DisplayLocale.ENGLISH: "No data"}

_TEXT_LABELS = {
    DisplayLocale.HUNGARIAN: {
        "domain.system": "Rendszer", "domain.security": "Biztonság és jogosultság",
        "domain.owner_session": "Tulajdonos és munkamenet",
        "domain.storage": "Kontextus, tudás és tárhely", "domain.platform": "Platform",
        "domain.ai": "AI-szolgáltatók", "domain.skills": "Képességek",
        "domain.integrations": "Integrációk", "domain.tasks": "Feladatok",
        "domain.activity": "Aktivitás", "domain.proposals": "Műveleti javaslatok",
        "domain.monitors": "Monitorok", "domain.communication": "Kommunikáció",
        "domain.session": "Munkamenet",
        "domain.capability_maturity": "Képességérettség",
        "domain.integrity": "Integritás", "domain.local_ai": "Helyi AI",
        "domain.speech": "Beszéd",
        "visibility.owner_local": "Csak a helyi tulajdonos számára látható",
        "reason.monitors_not_integrated": "A Dashboard monitor-adatforrása még nincs egységes Core-szerződésben.",
        "reason.monitors_unavailable": "A platform nem adott friss, biztonságos monitor-pillanatképet.",
        "reason.communication_planned": "A hitelesített távoli kommunikáció későbbi fejlesztési terület.",
    },
    DisplayLocale.ENGLISH: {
        "domain.system": "System", "domain.security": "Security and permissions",
        "domain.owner_session": "Owner and session", "domain.storage": "Context, knowledge and storage",
        "domain.platform": "Platform", "domain.ai": "AI providers", "domain.skills": "Capabilities",
        "domain.integrations": "Integrations", "domain.tasks": "Tasks", "domain.activity": "Activity",
        "domain.proposals": "Operation proposals", "domain.monitors": "Monitors",
        "domain.communication": "Communication",
        "domain.session": "Session",
        "domain.capability_maturity": "Capability maturity",
        "domain.integrity": "Integrity", "domain.local_ai": "Local AI",
        "domain.speech": "Speech",
        "visibility.owner_local": "Visible only to the local owner",
        "reason.monitors_not_integrated": "The Dashboard monitor data source does not yet have a unified Core contract.",
        "reason.monitors_unavailable": "The platform did not provide a fresh, safe monitor snapshot.",
        "reason.communication_planned": "Authenticated remote communication is a later development area.",
    },
}


def normalize_display_locale(locale: str | DisplayLocale | None) -> DisplayLocale:
    if isinstance(locale, DisplayLocale):
        return locale
    normalized = str(locale or "").replace("_", "-").casefold()
    if normalized.startswith("en"):
        return DisplayLocale.ENGLISH
    if normalized.startswith("hu"):
        return DisplayLocale.HUNGARIAN
    return DEFAULT_DISPLAY_LOCALE


def localized_status_label(
    value: str | Enum | None, locale: str | DisplayLocale | None = None
) -> str:
    selected = normalize_display_locale(locale)
    code = _code(value)
    if code is None:
        return _NO_DATA[selected]
    label = _STATUS_LABELS[selected].get(code)
    if label is not None:
        return label
    fallback = _STATUS_LABELS[FALLBACK_DISPLAY_LOCALE].get(code)
    return fallback or _UNKNOWN_STATUS[selected]


def localized_action_label(
    value: str | Enum | None, locale: str | DisplayLocale | None = None
) -> str:
    selected = normalize_display_locale(locale)
    code = _code(value)
    if code is None:
        return _ACTION_LABELS[selected]["none"]
    label = _ACTION_LABELS[selected].get(code)
    if label is not None:
        return label
    fallback = _ACTION_LABELS[FALLBACK_DISPLAY_LOCALE].get(code)
    return fallback or _UNKNOWN_ACTION[selected]


def localized_count_labels(
    values: dict[str, int], locale: str | DisplayLocale | None = None
) -> dict[str, int]:
    return {localized_status_label(code, locale): count for code, count in values.items()}


def localized_text(key: str, locale: str | DisplayLocale | None = None) -> str:
    selected = normalize_display_locale(locale)
    label = _TEXT_LABELS[selected].get(key)
    if label is not None:
        return label
    fallback = _TEXT_LABELS[FALLBACK_DISPLAY_LOCALE].get(key)
    return fallback or _UNKNOWN_STATUS[selected]


def hungarian_status_label(value: str | Enum | None) -> str:
    """Compatibility shortcut for explicitly Hungarian surfaces."""
    return localized_status_label(value, DisplayLocale.HUNGARIAN)


def hungarian_action_label(value: str | Enum | None) -> str:
    return localized_action_label(value, DisplayLocale.HUNGARIAN)


def hungarian_count_labels(values: dict[str, int]) -> dict[str, int]:
    return localized_count_labels(values, DisplayLocale.HUNGARIAN)


def _code(value: str | Enum | None) -> str | None:
    if value is None:
        return None
    raw = value.value if isinstance(value, Enum) else value
    normalized = str(raw).strip().casefold()
    return normalized or None
