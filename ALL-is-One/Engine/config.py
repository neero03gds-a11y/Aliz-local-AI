"""Validated configuration used by the ALL-is-One Engine."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


class ConfigurationError(ValueError):
    """Raised when an Engine configuration source is invalid."""


@dataclass(frozen=True, slots=True)
class EngineConfig:
    """The only configuration object consumed by the Engine."""

    log_level: str
    log_file: Path | None
    filesystem_watch_paths: tuple[Path, ...] = ()
    local_ollama_enabled: bool = False
    local_ollama_base_url: str = "http://127.0.0.1:11434/api"
    local_ollama_timeout_seconds: float = 30.0

    def __post_init__(self) -> None:
        level = self.log_level.upper()
        if level not in logging.getLevelNamesMapping():
            raise ConfigurationError(f"Unsupported log level: {self.log_level!r}")
        object.__setattr__(self, "log_level", level)
        object.__setattr__(
            self,
            "filesystem_watch_paths",
            tuple(Path(path).expanduser().resolve() for path in self.filesystem_watch_paths),
        )
        if self.log_file is not None:
            object.__setattr__(self, "log_file", Path(self.log_file).expanduser().resolve())
        if not self.local_ollama_base_url.strip():
            raise ConfigurationError("'local_ollama_base_url' cannot be empty.")
        if self.local_ollama_timeout_seconds <= 0:
            raise ConfigurationError("'local_ollama_timeout_seconds' must be positive.")
        if self.local_ollama_enabled:
            parsed = urlparse(self.local_ollama_base_url)
            if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "::1", "localhost"}:
                raise ConfigurationError("'local_ollama_base_url' must be an HTTP loopback URL.")


class ConfigLoader:
    """Load the current JSON configuration source into ``EngineConfig``."""

    _ALLOWED_KEYS = {
        "log_level",
        "log_file",
        "filesystem_watch_paths",
        "local_ollama_enabled",
        "local_ollama_base_url",
        "local_ollama_timeout_seconds",
    }

    def __init__(self, application_root: str | Path) -> None:
        self._application_root = Path(application_root).expanduser().resolve()
        self._default_path = self._application_root / "config" / "engine.json"

    def load(self, path: str | Path | None = None) -> EngineConfig:
        """Load a supplied JSON file, or safe defaults when no local file exists."""
        config_path = self._default_path if path is None else Path(path).expanduser().resolve()
        if not config_path.is_file():
            if path is None:
                return self._defaults()
            raise ConfigurationError(f"Engine configuration does not exist: {config_path}")
        try:
            raw_config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ConfigurationError(f"Could not read Engine configuration: {config_path}") from error
        return self._parse(raw_config)

    def _defaults(self) -> EngineConfig:
        return EngineConfig(
            log_level="INFO",
            log_file=self._application_root / "Logs" / "all-is-one.log",
        )

    def _parse(self, raw_config: Any) -> EngineConfig:
        if not isinstance(raw_config, dict):
            raise ConfigurationError("Engine configuration must be a JSON object.")
        unknown_keys = set(raw_config) - self._ALLOWED_KEYS
        if unknown_keys:
            raise ConfigurationError(f"Unsupported Engine configuration keys: {sorted(unknown_keys)}")

        log_level = raw_config.get("log_level", "INFO")
        if not isinstance(log_level, str):
            raise ConfigurationError("'log_level' must be a string.")

        log_file = raw_config.get("log_file", "Logs/all-is-one.log")
        if log_file is not None and not isinstance(log_file, str):
            raise ConfigurationError("'log_file' must be a string or null.")

        watch_paths = raw_config.get("filesystem_watch_paths", [])
        if not isinstance(watch_paths, list) or not all(isinstance(path, str) for path in watch_paths):
            raise ConfigurationError("'filesystem_watch_paths' must be a list of strings.")

        local_ollama_enabled = raw_config.get("local_ollama_enabled", False)
        if not isinstance(local_ollama_enabled, bool):
            raise ConfigurationError("'local_ollama_enabled' must be a boolean.")
        local_ollama_base_url = raw_config.get("local_ollama_base_url", "http://127.0.0.1:11434/api")
        if not isinstance(local_ollama_base_url, str):
            raise ConfigurationError("'local_ollama_base_url' must be a string.")
        local_ollama_timeout_seconds = raw_config.get("local_ollama_timeout_seconds", 30.0)
        if not isinstance(local_ollama_timeout_seconds, (int, float)) or isinstance(local_ollama_timeout_seconds, bool):
            raise ConfigurationError("'local_ollama_timeout_seconds' must be a number.")

        return EngineConfig(
            log_level=log_level,
            log_file=None if log_file is None else self._resolve_path(log_file),
            filesystem_watch_paths=tuple(self._resolve_path(path) for path in watch_paths),
            local_ollama_enabled=local_ollama_enabled,
            local_ollama_base_url=local_ollama_base_url,
            local_ollama_timeout_seconds=float(local_ollama_timeout_seconds),
        )

    def _resolve_path(self, value: str) -> Path:
        path = Path(value).expanduser()
        if not path.is_absolute():
            path = self._application_root / path
        return path.resolve()
