"""Truthful contracts for the future Alíz-owned neural language layer."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class NeuralRole(StrEnum):
    LANGUAGE_REASONING = "language_reasoning"


class NeuralRuntimeStatus(StrEnum):
    DISABLED = "disabled"


@dataclass(frozen=True, slots=True)
class NeuralRuntimeSnapshot:
    status: NeuralRuntimeStatus = NeuralRuntimeStatus.DISABLED
    role: NeuralRole = NeuralRole.LANGUAGE_REASONING
    primary_language: str = "hu"
    multilingual_planned: bool = True
    model_loaded: bool = False
    training_enabled: bool = False
    inference_enabled: bool = False

    def __post_init__(self) -> None:
        if self.status is not NeuralRuntimeStatus.DISABLED or self.role is not NeuralRole.LANGUAGE_REASONING:
            raise ValueError("Only the disabled neural-language role is implemented.")
        if any(value is not False for value in (self.model_loaded, self.training_enabled, self.inference_enabled)):
            raise ValueError("Neural activation and training are outside this milestone.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "role": self.role.value,
                "primary_language": self.primary_language,
                "multilingual_planned": self.multilingual_planned,
                "model_loaded": self.model_loaded,
                "training_enabled": self.training_enabled,
                "inference_enabled": self.inference_enabled,
            }
        )
