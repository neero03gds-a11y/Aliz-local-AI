"""Fail-closed placeholder; it cannot load, train or invoke a model."""

from __future__ import annotations

from Neural.contracts import NeuralRuntimeSnapshot
from Neural.planning import NeuralPreparationService


class NeuralRuntimeDisabledError(RuntimeError):
    """Raised when code attempts to use the unimplemented neural runtime."""


class NeuralRuntime:
    def __init__(self) -> None:
        self.preparation = NeuralPreparationService()

    @property
    def snapshot(self) -> NeuralRuntimeSnapshot:
        return NeuralRuntimeSnapshot()

    def start(self) -> NeuralRuntimeSnapshot:
        self.preparation.start()
        return self.snapshot

    def stop(self) -> NeuralRuntimeSnapshot:
        self.preparation.stop()
        return self.snapshot

    def infer(self, _: object) -> None:
        raise NeuralRuntimeDisabledError(
            "The Alíz neural language runtime is designed but not implemented."
        )
