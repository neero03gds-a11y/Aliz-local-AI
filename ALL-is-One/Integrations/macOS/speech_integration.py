"""Bounded macOS voice-preview execution after Core approval.

This Integration can speak a macOS voice sample or one bounded fragment that
the local Web UI user explicitly selected and the Core approved. It cannot
read files, the clipboard or arbitrary application content.
"""

from __future__ import annotations

import platform
import hashlib
import json
import subprocess
import tempfile
from threading import Lock
from collections.abc import Callable
from pathlib import Path
from typing import Mapping

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.macOS.voice_discovery import MacOSVoiceDiscovery
from Platform.local_neural_voice import LocalNeuralVoiceDiscovery


class MacOSSpeechPreviewIntegration:
    """Speak one revalidated, operating-system supplied voice sample."""

    VOICE_PREVIEW = "macos.speech.preview_voice"
    TEXT_READBACK = "macos.speech.read_text"
    MAX_READBACK_CHARACTERS = 12_000

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        catalog_provider: Callable[[], tuple[Mapping[str, str], ...]] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._runner = runner
        self._catalog_provider = catalog_provider or self._list_voices
        self._platform_name = platform_name or platform.system()
        self._process: subprocess.Popen[bytes] | None = None
        self._process_lock = Lock()
        self._neural_io_lock = Lock()
        self._temporary_directory = tempfile.TemporaryDirectory(prefix="allisone-speech-")

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(
                approved_action, ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS speech preview is available only on macOS.",
            )
        try:
            command = self._command_for(approved_action)
        except (ValueError, OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            if self._runner is not None:
                self._runner(command)
            else:
                self._launch_speech(command)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def stop(self) -> bool:
        """Stop only the readback process launched by this Integration."""
        with self._process_lock:
            process = self._process
            self._process = None
        if process is None or process.poll() is not None:
            return False
        process.terminate()
        return True

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        if approved_action.action not in {self.VOICE_PREVIEW, self.TEXT_READBACK}:
            raise ValueError("The approved action is not a supported macOS speech preview.")
        if approved_action.capability != "speech_output":
            raise ValueError("The approved action capability does not match macOS speech preview.")
        voice_name = approved_action.parameters.get("voice_name")
        if not voice_name:
            raise ValueError("The approved action is missing 'voice_name'.")
        voice = next((item for item in self._catalog_provider() if item.get("name") == voice_name), None)
        if voice is None:
            raise ValueError("The approved macOS voice is no longer present in the local catalog.")
        if approved_action.action == self.VOICE_PREVIEW:
            text = voice.get("sample")
            if not text:
                raise ValueError("The selected macOS voice has no local preview sample.")
        else:
            text = approved_action.parameters.get("text")
            if not text:
                raise ValueError("The approved text readback is missing text.")
            if len(text) > self.MAX_READBACK_CHARACTERS:
                raise ValueError("The approved text readback exceeds the local safety limit.")
            rate = self._bounded_integer(approved_action.parameters, "rate", 80, 260)
            pitch = self._bounded_integer(approved_action.parameters, "pitch", 0, 100)
            volume = self._bounded_integer(approved_action.parameters, "volume", 0, 100)
            if voice.get("engine_id") == "sherpa_onnx":
                return self._neural_command(approved_action, voice, text, rate, pitch, volume)
            # macOS speech commands keep pitch and volume inside the local
            # synthesizer; the exact approved text remains separately audited.
            text = f"[[pbas {pitch}]][[volm {volume / 100:.2f}]]{text}"
            return ("/usr/bin/say", "-v", voice_name, "-r", str(rate), "--", text)
        if voice.get("engine_id") == "sherpa_onnx":
            return self._neural_command(approved_action, voice, text, 175, 50, 80)
        return ("/usr/bin/say", "-v", voice_name, "--", text)

    def _neural_command(
        self,
        approved_action: ApprovedAction,
        voice: Mapping[str, str],
        text: str,
        rate: int,
        pitch: int,
        volume: int,
    ) -> tuple[str, ...]:
        if approved_action.parameters.get("engine_id") != "sherpa_onnx":
            raise ValueError("The approved neural speech engine does not match local discovery.")
        if approved_action.parameters.get("model_id") != LocalNeuralVoiceDiscovery.BERTA_MODEL_ID:
            raise ValueError("The approved neural speech model does not match local discovery.")
        if voice.get("model_id") != LocalNeuralVoiceDiscovery.BERTA_MODEL_ID:
            raise ValueError("The discovered neural speech model identity changed.")
        if pitch != 50:
            raise ValueError("The Berta neural voice does not support pitch adjustment.")
        discovery = LocalNeuralVoiceDiscovery()
        model = discovery.berta_model_directory / "hu_HU-berta-medium.onnx"
        digest = self._sha256(model)
        if digest != LocalNeuralVoiceDiscovery.BERTA_MODEL_SHA256:
            raise ValueError("The Berta neural speech model failed integrity verification.")
        output = Path(self._temporary_directory.name) / "berta-readback.wav"
        worker = Path(__file__).with_name("sherpa_onnx_tts_worker.py")
        return (
            str(discovery.runtime_python), str(worker),
            "--model-dir", str(discovery.berta_model_directory),
            "--output", str(output),
            "--speed", f"{rate / 175:.4f}",
            "--volume", f"{volume / 100:.2f}",
            "--text", text,
        )

    @staticmethod
    def _sha256(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()

    @staticmethod
    def _bounded_integer(parameters: Mapping[str, object], name: str, minimum: int, maximum: int) -> int:
        value = parameters.get(name)
        try:
            parsed = int(value) if isinstance(value, str) else -1
        except ValueError:
            parsed = -1
        if not minimum <= parsed <= maximum:
            raise ValueError(f"The approved speech parameter '{name}' is outside its allowed range.")
        return parsed

    @staticmethod
    def _list_voices() -> tuple[Mapping[str, str], ...]:
        return MacOSVoiceDiscovery().list_output_voices()

    def _launch_speech(self, command: tuple[str, ...]) -> None:
        if len(command) > 1 and Path(command[1]).name == "sherpa_onnx_tts_worker.py":
            self._launch_neural_speech(command)
            return
        self.stop()
        process = subprocess.Popen(command, shell=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with self._process_lock:
            self._process = process
        return_code = process.wait()
        with self._process_lock:
            intentionally_stopped = self._process is not process
            if self._process is process:
                self._process = None
        if return_code != 0 and not intentionally_stopped:
            raise subprocess.CalledProcessError(return_code, command)

    def _launch_neural_speech(self, command: tuple[str, ...]) -> None:
        """Reuse one isolated worker so the neural model stays warm."""
        request = {
            "output": self._argument(command, "--output"),
            "speed": self._argument(command, "--speed"),
            "volume": self._argument(command, "--volume"),
            "text": self._argument(command, "--text"),
        }
        server_command = (
            command[0], command[1], "--model-dir",
            self._argument(command, "--model-dir"), "--server",
        )
        with self._neural_io_lock:
            with self._process_lock:
                process = self._process
            if process is None or process.poll() is not None:
                process = subprocess.Popen(
                    server_command,
                    shell=False,
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    text=True,
                    bufsize=1,
                )
                ready = process.stdout.readline() if process.stdout is not None else ""
                if not ready or json.loads(ready).get("status") != "ready":
                    process.terminate()
                    raise subprocess.SubprocessError("The local neural speech worker did not become ready.")
                with self._process_lock:
                    self._process = process
            if process.stdin is None or process.stdout is None:
                raise subprocess.SubprocessError("The local neural speech worker has no control channel.")
            process.stdin.write(json.dumps(request, ensure_ascii=False) + "\n")
            process.stdin.flush()
            response_line = process.stdout.readline()
            if not response_line:
                raise subprocess.SubprocessError("The local neural speech worker stopped unexpectedly.")
            response = json.loads(response_line)
            if response.get("status") != "completed":
                raise subprocess.SubprocessError(
                    str(response.get("reason") or "The local neural speech worker failed.")
                )

    @staticmethod
    def _argument(command: tuple[str, ...], name: str) -> str:
        try:
            return command[command.index(name) + 1]
        except (ValueError, IndexError) as error:
            raise subprocess.SubprocessError(f"Missing neural speech argument: {name}") from error

    @staticmethod
    def _result(
        approved_action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id, approved_action.action, approved_action.capability,
            approved_action.parameters, status, reason,
        )
