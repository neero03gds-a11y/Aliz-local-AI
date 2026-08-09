"""Isolated local Sherpa-ONNX synthesis worker for one approved utterance."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import sherpa_onnx
import soundfile as sf


def _create_tts(model_dir: Path) -> sherpa_onnx.OfflineTts:
    """Load and validate the model once for one or more utterances."""
    config = sherpa_onnx.OfflineTtsConfig(
        model=sherpa_onnx.OfflineTtsModelConfig(
            vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                model=str(model_dir / "hu_HU-berta-medium.onnx"),
                data_dir=str(model_dir / "espeak-ng-data"),
                tokens=str(model_dir / "tokens.txt"),
            ),
            num_threads=2,
        )
    )
    if not config.validate():
        raise RuntimeError("The local neural speech configuration is invalid.")
    return sherpa_onnx.OfflineTts(config)


def _speak(tts: sherpa_onnx.OfflineTts, *, text: str, output: Path, speed: float, volume: float) -> None:
    audio = tts.generate(text=text, sid=0, speed=speed)
    sf.write(output, audio.samples, samplerate=audio.sample_rate)
    subprocess.run(("/usr/bin/afplay", "-v", str(volume), str(output)), check=True)


def _serve(model_dir: Path) -> None:
    """Keep the expensive neural model warm between approved utterances."""
    tts = _create_tts(model_dir)
    print(json.dumps({"status": "ready"}), flush=True)
    for line in sys.stdin:
        try:
            request = json.loads(line)
            _speak(
                tts,
                text=str(request["text"]),
                output=Path(request["output"]),
                speed=float(request["speed"]),
                volume=float(request["volume"]),
            )
            print(json.dumps({"status": "completed"}), flush=True)
        except Exception as error:  # isolated worker reports, Core decides the outcome
            print(json.dumps({"status": "failed", "reason": str(error)}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--output")
    parser.add_argument("--speed", type=float)
    parser.add_argument("--volume", type=float)
    parser.add_argument("--text")
    parser.add_argument("--server", action="store_true")
    arguments = parser.parse_args()
    model_dir = Path(arguments.model_dir)
    if arguments.server:
        _serve(model_dir)
        return
    if None in (arguments.output, arguments.speed, arguments.volume, arguments.text):
        parser.error("--output, --speed, --volume and --text are required outside server mode")
    tts = _create_tts(model_dir)
    audio = tts.generate(text=arguments.text, sid=0, speed=arguments.speed)
    sf.write(arguments.output, audio.samples, samplerate=audio.sample_rate)
    os.execv("/usr/bin/afplay", ("afplay", "-v", str(arguments.volume), arguments.output))


if __name__ == "__main__":
    main()
