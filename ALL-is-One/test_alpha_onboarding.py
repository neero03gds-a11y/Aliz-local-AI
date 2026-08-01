from pathlib import Path
from subprocess import CompletedProcess, TimeoutExpired

import pytest

from Development.Alpha.onboarding import (
    AlphaOnboardingCoordinator,
    OnboardingStepState,
)


def _source_runtime(tmp_path: Path) -> Path:
    source = tmp_path / "ALL-is-One"
    (source / ".venv" / "bin").mkdir(parents=True)
    (source / ".venv" / "bin" / "python").write_text("", encoding="utf-8")
    (source / "main.py").write_text("", encoding="utf-8")
    return source


def test_onboarding_requires_owner_and_binding_but_not_remote_provider(tmp_path: Path) -> None:
    source = _source_runtime(tmp_path)

    def runner(command, **_kwargs):
        status = command[-1]
        return CompletedProcess(command, 0 if status == "local-owner-status" else 1, "", "")

    report = AlphaOnboardingCoordinator(source, runner=runner).inspect()

    assert report.ready is False
    states = {step.identifier: step.state for step in report.steps}
    assert states == {
        "owner": OnboardingStepState.READY,
        "macos_owner_binding": OnboardingStepState.ACTION_REQUIRED,
        "openai": OnboardingStepState.OPTIONAL,
    }


def test_onboarding_runs_only_fixed_reviewed_commands(tmp_path: Path) -> None:
    source = _source_runtime(tmp_path)
    calls = []

    def runner(command, **kwargs):
        calls.append((command, kwargs))
        return CompletedProcess(command, 0, "", "")

    coordinator = AlphaOnboardingCoordinator(source, runner=runner)
    assert coordinator.run_step("macos_owner_binding") == 0
    assert calls[0][0][-1] == "configure-macos-owner-binding"
    assert calls[0][1]["capture_output"] is False

    with pytest.raises(ValueError, match="Unknown onboarding step"):
        coordinator.run_step("arbitrary-shell-command")


def test_onboarding_status_timeout_becomes_action_required(tmp_path: Path) -> None:
    source = _source_runtime(tmp_path)

    def runner(command, **_kwargs):
        if command[-1] == "macos-owner-session-status":
            raise TimeoutExpired(command, 3)
        return CompletedProcess(command, 0, "", "")

    report = AlphaOnboardingCoordinator(source, runner=runner).inspect()
    binding = next(step for step in report.steps if step.identifier == "macos_owner_binding")
    assert binding.state is OnboardingStepState.ACTION_REQUIRED
    assert "időkorlátba" in binding.detail
