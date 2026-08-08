"""One visible macOS speech-input permission request after Core approval."""

from __future__ import annotations

import platform
import plistlib
import shutil
import subprocess
import tempfile
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSSpeechInputPermissionIntegration:
    ACTION = "macos.speech.request_input_access"

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        swift_binary: str | None = None,
        platform_name: str | None = None,
        command_builder: Callable[[str, Path], tuple[str, ...]] | None = None,
    ) -> None:
        self._runner = runner or self._run
        self._swift_binary = swift_binary if swift_binary is not None else shutil.which("swift")
        self._platform_name = platform_name or platform.system()
        self._command_builder = command_builder or self._build_bundle_command

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "Speech input permission is available only on macOS.")
        if approved_action.action != self.ACTION or approved_action.capability != "speech_input_permission":
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "The approved action is not a speech-input permission request.")
        if self._swift_binary is None:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "Swift is unavailable for the native permission request.")
        try:
            self._runner(self._command_builder(self._swift_binary, self._helper_path()))
        except (OSError, RuntimeError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("speech_input_permission.swift")

    @staticmethod
    def _run(command: tuple[str, ...]) -> None:
        subprocess.run(command, check=True, shell=False, timeout=60)

    @staticmethod
    def _build_bundle_command(swift_binary: str, helper_path: Path) -> tuple[str, ...]:
        """Build a minimal local app bundle so macOS can present TCC consent.

        A raw `swift helper.swift` process has no Info.plist usage descriptions
        and macOS terminates it before the consent sheet.  The bundle is
        ephemeral support material under the system temporary directory; it
        never contains audio or a transcription.
        """
        compiler = shutil.which("swiftc") or str(Path(swift_binary).with_name("swiftc"))
        if not Path(compiler).is_file():
            raise RuntimeError("Swift compiler is unavailable for the native permission request.")
        app, _executable = MacOSSpeechInputPermissionIntegration._ensure_host_bundle(
            swift_binary, helper_path
        )
        return ("/usr/bin/open", "-W", "-n", str(app), "--args", "request-permission")

    @staticmethod
    def _ensure_host_bundle(swift_binary: str, helper_path: Path) -> tuple[Path, Path]:
        """Build one stable native host used by permission and transcription.

        TCC grants belong to an application identity.  Reusing this exact
        bundle prevents permission from being granted to one helper while a
        differently identified temporary executable attempts capture.
        """

        compiler = shutil.which("swiftc") or str(Path(swift_binary).with_name("swiftc"))
        if not Path(compiler).is_file():
            raise RuntimeError("Swift compiler is unavailable for the native permission request.")
        root = Path(tempfile.gettempdir()) / "all-is-one-speech-input"
        app = root / "ALL-is-One Speech Input.app"
        bundle = app / "Contents"
        executable = bundle / "MacOS" / "ALL-is-One-Speech-Input"
        info_path = bundle / "Info.plist"
        executable.parent.mkdir(parents=True, exist_ok=True)
        with info_path.open("wb") as stream:
            plistlib.dump(
                {
                    "CFBundleDevelopmentRegion": "hu",
                    "CFBundleDisplayName": "ALL-is-One hangbevitel",
                    "CFBundleExecutable": executable.name,
                    # Preserve the already user-approved TCC identity from the
                    # original permission helper.  Transcription now uses this
                    # same host instead of a second application identity.
                    "CFBundleIdentifier": "local.all-is-one.speech-input-permission",
                    "CFBundleName": "ALL-is-One Speech Input",
                    "CFBundlePackageType": "APPL",
                    "CFBundleShortVersionString": "1.0",
                    "CFBundleVersion": "1",
                    "LSMinimumSystemVersion": "13.0",
                    "NSMicrophoneUsageDescription": "Az ALL-is-One csak jóváhagyott hangbevitelhez kér mikrofonengedélyt.",
                    "NSSpeechRecognitionUsageDescription": "Az ALL-is-One csak jóváhagyott beszédfelismeréshez kér engedélyt.",
                },
                stream,
            )
        subprocess.run(
            (compiler, str(helper_path), "-o", str(executable)),
            check=True,
            shell=False,
            timeout=60,
        )
        # Give the generated bundle a stable local code identity before Launch
        # Services starts it.  TCC can otherwise treat a temporary, unsigned
        # executable as a command-line tool and ignore the bundle Info.plist.
        subprocess.run(
            ("/usr/bin/codesign", "--force", "--sign", "-", str(bundle.parent)),
            check=True,
            shell=False,
            timeout=60,
        )
        # Launch Services establishes the app bundle as the process identity.
        # Executing the Mach-O file directly makes TCC treat it like a bare
        # command-line tool and it can then ignore the bundle's usage strings.
        return app, executable

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
