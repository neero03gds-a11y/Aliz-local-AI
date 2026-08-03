"""ALL-is-One lifecycle infrastructure with cycle-safe public exports."""

from __future__ import annotations

from typing import Any

__all__ = ["ConfigLoader", "Engine", "EngineConfig", "EngineRuntime", "EngineState"]


def __getattr__(name: str) -> Any:
    if name in {"ConfigLoader", "EngineConfig"}:
        from Engine.config import ConfigLoader, EngineConfig
        return {"ConfigLoader": ConfigLoader, "EngineConfig": EngineConfig}[name]
    if name in {"Engine", "EngineState"}:
        from Engine.engine import Engine, EngineState
        return {"Engine": Engine, "EngineState": EngineState}[name]
    if name == "EngineRuntime":
        from Engine.runtime import EngineRuntime
        return EngineRuntime
    raise AttributeError(name)
