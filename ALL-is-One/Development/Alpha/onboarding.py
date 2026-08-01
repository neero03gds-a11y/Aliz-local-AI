"""Explicit Developer Alpha onboarding built on existing security commands."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from dataclasses import asdict, dataclass
from enum import StrEnum
from pathlib import Path
from typing import Callable, Sequence


class OnboardingRequirement(StrEnum):
    REQUIRED = "required"
    OPTIONAL = "optional"


class OnboardingStepState(StrEnum):
    READY = "ready"
    ACTION_REQUIRED = "action_required"
    OPTIONAL = "optional"


@dataclass(frozen=True, slots=True)
class OnboardingStep:
    identifier: str
    title_hu: str
    requirement: OnboardingRequirement
    state: OnboardingStepState
    setup_command: tuple[str, ...]
    status_command: tuple[str, ...]
    detail: str

    def to_dict(self) -> dict[str, object]:
        payload = asdict(self)
        payload["setup_command"] = list(self.setup_command)
        payload["status_command"] = list(self.status_command)
        return payload


@dataclass(frozen=True, slots=True)
class OnboardingReport:
    schema: str
    ready: bool
    steps: tuple[OnboardingStep, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "schema": self.schema,
            "ready": self.ready,
            "steps": [step.to_dict() for step in self.steps],
        }


Runner = Callable[..., subprocess.CompletedProcess[str]]


class AlphaOnboardingCoordinator:
    """Inspect or run only the fixed, reviewed local onboarding steps."""

    _STEP_COMMANDS = {
        "owner": (("configure-local-owner",), ("local-owner-status",)),
        "macos_owner_binding": (
            ("configure-macos-owner-binding",),
            ("macos-owner-session-status",),
        ),
        "openai": (("configure-openai",), ("openai-credential-status",)),
    }

    def __init__(self, source_root: Path, *, runner: Runner = subprocess.run) -> None:
        self._source_root = source_root.expanduser().resolve()
        self._runner = runner
        self._python = self._source_root / ".venv" / "bin" / "python"
        self._main = self._source_root / "main.py"
        if not self._python.is_file() or not self._main.is_file():
            raise ValueError("The Developer Alpha source runtime is incomplete.")

    def inspect(self) -> OnboardingReport:
        owner = self._inspect_step(
            "owner",
            "Helyi tulajdonosi identitás",
            OnboardingRequirement.REQUIRED,
            "Nem tárol jelszót, biometrikus adatot vagy macOS-fióknevet.",
        )
        binding = self._inspect_step(
            "macos_owner_binding",
            "Tulajdonos és a helyi Mac összerendelése",
            OnboardingRequirement.REQUIRED,
            "Csak egy titkosított, átlátszatlan helyi platformazonosító kerül tárolásra.",
        )
        openai = self._inspect_step(
            "openai",
            "OpenAI szolgáltató",
            OnboardingRequirement.OPTIONAL,
            "Az API-kulcsot a macOS Keychain tárolja; az onboarding nem olvassa vissza.",
        )
        steps = (owner, binding, openai)
        ready = all(
            step.state is OnboardingStepState.READY
            for step in steps
            if step.requirement is OnboardingRequirement.REQUIRED
        )
        return OnboardingReport("developer_alpha_onboarding.v1", ready, steps)

    def run_step(self, identifier: str) -> int:
        try:
            setup, _status = self._STEP_COMMANDS[identifier]
        except KeyError as error:
            raise ValueError(f"Unknown onboarding step: {identifier}") from error
        completed = self._run(setup, capture_output=False)
        return completed.returncode

    def _inspect_step(
        self,
        identifier: str,
        title_hu: str,
        requirement: OnboardingRequirement,
        detail: str,
    ) -> OnboardingStep:
        setup, status = self._STEP_COMMANDS[identifier]
        try:
            completed = self._run(status, capture_output=True)
        except subprocess.TimeoutExpired:
            completed = None
            detail = f"{detail} Az állapotlekérdezés időkorlátba ütközött."
        if completed is not None and completed.returncode == 0:
            state = OnboardingStepState.READY
        elif requirement is OnboardingRequirement.OPTIONAL:
            state = OnboardingStepState.OPTIONAL
        else:
            state = OnboardingStepState.ACTION_REQUIRED
        return OnboardingStep(identifier, title_hu, requirement, state, setup, status, detail)

    def _run(self, command: Sequence[str], *, capture_output: bool) -> subprocess.CompletedProcess[str]:
        return self._runner(
            (str(self._python), str(self._main), *command),
            cwd=self._source_root,
            text=True,
            capture_output=capture_output,
            check=False,
            timeout=3 if capture_output else None,
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ALL-is-One Developer Alpha onboarding")
    parser.add_argument("command", choices=("status", "run-step"))
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--step", choices=tuple(AlphaOnboardingCoordinator._STEP_COMMANDS))
    arguments = parser.parse_args(argv)
    coordinator = AlphaOnboardingCoordinator(arguments.source_root)
    if arguments.command == "status":
        report = coordinator.inspect()
        print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
        return 0 if report.ready else 1
    if arguments.step is None:
        parser.error("run-step requires --step")
    return coordinator.run_step(arguments.step)


if __name__ == "__main__":
    raise SystemExit(main())
