"""Explicitly proposed inferred meaning."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.INFERENCE, (StageName.INTENT,), 'Explicitly proposed inferred meaning')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
