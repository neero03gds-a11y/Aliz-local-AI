"""Read-only discovery for optional, locally installed neural speech engines."""

from __future__ import annotations

import platform
from pathlib import Path
from typing import Mapping


class LocalNeuralVoiceDiscovery:
    """Expose only complete, known local neural voice installations.

    Model binaries remain outside the source tree.  The Alpha installer can
    place them in the platform application-data directory; source control
    stores only the adapter and the expected model identity.
    """

    BERTA_NAME = "Berta (Neural Offline)"
    BERTA_MODEL_ID = "vits-piper-hu_HU-berta-medium"
    BERTA_MODEL_SHA256 = "fbb95cdd0d7c061005431f32b562f6a7f809959d1b3f65fc8a3001632b1557be"

    def __init__(self, *, root: Path | None = None, platform_name: str | None = None) -> None:
        self._platform_name = platform_name or platform.system()
        self._root = root or self.default_root(self._platform_name)

    @staticmethod
    def default_root(platform_name: str | None = None) -> Path:
        selected = platform_name or platform.system()
        if selected == "Darwin":
            return Path.home() / "Library" / "Application Support" / "ALL-is-One" / "speech"
        if selected == "Windows":
            return Path.home() / "AppData" / "Local" / "ALL-is-One" / "speech"
        return Path.home() / ".local" / "share" / "all-is-one" / "speech"

    @property
    def runtime_python(self) -> Path:
        executable = "python.exe" if self._platform_name == "Windows" else "python"
        scripts = "Scripts" if self._platform_name == "Windows" else "bin"
        return self._root / "engines" / "sherpa-onnx" / "venv" / scripts / executable

    @property
    def berta_model_directory(self) -> Path:
        return self._root / "models" / self.BERTA_MODEL_ID

    def voices(self) -> tuple[Mapping[str, str], ...]:
        model = self.berta_model_directory / "hu_HU-berta-medium.onnx"
        tokens = self.berta_model_directory / "tokens.txt"
        data = self.berta_model_directory / "espeak-ng-data"
        if not (self.runtime_python.is_file() and model.is_file() and tokens.is_file() and data.is_dir()):
            return ()
        return ({
            "name": self.BERTA_NAME,
            "locale": "hu_HU",
            "sample": "Szia Gábor! Berta vagyok, az ALL-is-One helyi neurális hangja.",
            "engine_id": "sherpa_onnx",
            "model_id": self.BERTA_MODEL_ID,
            "model_sha256": self.BERTA_MODEL_SHA256,
            "data_route": "local",
            "supports_pitch": "false",
        },)
