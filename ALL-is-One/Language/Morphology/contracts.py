"""Morphological analyses, not lexical truth."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.MORPHOLOGY, (), 'Morphological analyses, not lexical truth')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
