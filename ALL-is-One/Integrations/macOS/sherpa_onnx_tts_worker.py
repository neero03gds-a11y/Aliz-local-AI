"""Isolated local Sherpa-ONNX synthesis worker for one approved utterance."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import sherpa_onnx
import soundfile as sf


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--speed", required=True, type=float)
    parser.add_argument("--volume", required=True, type=float)
    parser.add_argument("--text", required=True)
    arguments = parser.parse_args()
    model_dir = Path(arguments.model_dir)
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
    audio = sherpa_onnx.OfflineTts(config).generate(
        text=arguments.text,
        sid=0,
        speed=arguments.speed,
    )
    sf.write(arguments.output, audio.samples, samplerate=audio.sample_rate)
    os.execv("/usr/bin/afplay", ("afplay", "-v", str(arguments.volume), arguments.output))


if __name__ == "__main__":
    main()
