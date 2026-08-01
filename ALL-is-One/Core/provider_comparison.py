"""Non-authoritative comparison of AI provider suggestions for Cognition 20.17."""

from __future__ import annotations

from dataclasses import dataclass

from Core.provider_result_ingestion import ProviderIngestionResult


@dataclass(frozen=True, slots=True)
class ProviderSuggestionEntry:
    statement_id: str
    provider_id: str
    model_id: str
    model_version: str
    confidence: float


@dataclass(frozen=True, slots=True)
class ProviderComparison:
    entries: tuple[ProviderSuggestionEntry, ...]
    has_content_difference: bool

    @property
    def selected_winner(self) -> None:
        return None


class ProviderComparisonService:
    def compare(self, results: tuple[ProviderIngestionResult, ...]) -> ProviderComparison:
        if len(results) < 2:
            raise ValueError("Provider comparison requires at least two suggestions.")
        statement_ids = [item.statement.statement_id for item in results]
        if len(set(statement_ids)) != len(statement_ids):
            raise ValueError("Provider comparison requires distinct statements.")
        entries = tuple(
            ProviderSuggestionEntry(
                item.statement.statement_id,
                item.attribution.origin.provider_id,
                item.attribution.origin.model_id,
                item.attribution.origin.model_version,
                item.statement.confidence,
            )
            for item in results
        )
        values = tuple(item.statement.payload.get("provider_response") for item in results)
        return ProviderComparison(entries, len(set(values)) > 1)
