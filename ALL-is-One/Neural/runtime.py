"""Fail-closed placeholder; it cannot load, train or invoke a model."""

from __future__ import annotations

from Neural.contracts import NeuralRuntimeSnapshot


class NeuralRuntimeDisabledError(RuntimeError):
    """Raised when code attempts to use the unimplemented neural runtime."""


class NeuralRuntime:
    @property
    def snapshot(self) -> NeuralRuntimeSnapshot:
        return NeuralRuntimeSnapshot()

    def start(self) -> NeuralRuntimeSnapshot:
        return self.snapshot

    def stop(self) -> NeuralRuntimeSnapshot:
        return self.snapshot

    def infer(self, _: object) -> None:
        raise NeuralRuntimeDisabledError(
            "The Alíz neural language runtime is designed but not implemented."
        )
