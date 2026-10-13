"""Alíz-owned language contracts and passive lifecycle boundary."""

from Language.contracts import (
    InputModality,
    InputFinality,
    LanguagePreparation,
    MeaningDiff,
    MeaningDiffStatus,
    ResponsePlan,
    ResponsePlanStatus,
    StructuredLanguageInput,
    StructuredMeaning,
    StructuredMeaningStatus,
)
from Language.domain import LanguageDomain, LanguageDomainSnapshot, LanguageDomainState

__all__ = [
    "InputModality",
    "InputFinality",
    "LanguageDomain",
    "LanguageDomainSnapshot",
    "LanguageDomainState",
    "LanguagePreparation",
    "MeaningDiff",
    "MeaningDiffStatus",
    "ResponsePlan",
    "ResponsePlanStatus",
    "StructuredLanguageInput",
    "StructuredMeaning",
    "StructuredMeaningStatus",
]

# Framework additions preserve every legacy import above.
from Language.Runtime import LanguagePipeline, PipelineResult, CancellationToken, StageRequest
from Language.Contracts import StageName, ProcessingStatus, LanguageCandidate, StageResult, TextSpan, LanguageStageAdapter
from Language.Dialogue import DialogueSnapshot, DialogueField, OpenQuestion
from Language.Multilingual import LanguagePreference, LanguageScope, LanguageSpan, MultilingualInput
from Language.Input.Speech import Transcript, TranscriptFinality, SpeechState, ResponseDelivery, DeliveryStatus

__all__ += ["LanguagePipeline", "PipelineResult", "CancellationToken", "StageRequest", "StageName", "ProcessingStatus", "LanguageCandidate", "StageResult", "TextSpan", "LanguageStageAdapter", "DialogueSnapshot", "DialogueField", "OpenQuestion", "LanguagePreference", "LanguageScope", "LanguageSpan", "MultilingualInput", "Transcript", "TranscriptFinality", "SpeechState", "ResponseDelivery", "DeliveryStatus"]
