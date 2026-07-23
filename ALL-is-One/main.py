"""Command-line entry point for ALL-is-One."""

from __future__ import annotations

import argparse
import signal
import sys
from pathlib import Path
from typing import Sequence

from Engine.config import ConfigLoader, ConfigurationError
from Engine.engine import Engine
from Core.core import Core
from Core.ai_provider import AIProviderService
from Platform.ollama_provider import LocalOllamaProvider
from Core.skill_runtime import SkillRuntime
from Skills.system_orientation import SystemOrientationSkill
from Interaction.local_cli import LocalCLIAdapter


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Start ALL-is-One.")
    parser.add_argument("--config", type=Path, help="Path to an Engine JSON configuration file.")
    arguments, interaction_argv = parser.parse_known_args(argv)

    application_root = Path(__file__).resolve().parent
    try:
        config = ConfigLoader(application_root).load(arguments.config)
    except ConfigurationError as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2

    engine = Engine(config=config, application_root=application_root)
    providers = (
        AIProviderService((LocalOllamaProvider(config.local_ollama_base_url),))
        if config.local_ollama_enabled
        else None
    )
    core = Core(
        ai_provider_service=providers,
        skill_runtime=SkillRuntime((SystemOrientationSkill(),)),
    )
    previous_handlers = {
        signal.SIGINT: signal.getsignal(signal.SIGINT),
        signal.SIGTERM: signal.getsignal(signal.SIGTERM),
    }

    def request_shutdown(_signal_number: int, _frame: object) -> None:
        engine.request_shutdown()

    try:
        signal.signal(signal.SIGINT, request_shutdown)
        signal.signal(signal.SIGTERM, request_shutdown)
        runtime = engine.start()
        core.start(runtime)
        if interaction_argv:
            adapter = LocalCLIAdapter()
            result = (
                adapter.run_session(core, interaction_argv[1:])
                if interaction_argv[0] == "session"
                else adapter.execute(core, interaction_argv)
            )
            if result.output:
                print(result.output)
            core.stop()
            engine.stop()
            return result.exit_code
        engine.wait_for_shutdown()
        core.stop()
        engine.stop()
        return 0
    except KeyboardInterrupt:
        engine.request_shutdown()
        core.stop()
        engine.stop()
        return 0
    except Exception as error:
        print(f"Engine error: {error}", file=sys.stderr)
        core.stop()
        engine.stop()
        return 1
    finally:
        for signal_number, previous_handler in previous_handlers.items():
            signal.signal(signal_number, previous_handler)


if __name__ == "__main__":
    raise SystemExit(main())
