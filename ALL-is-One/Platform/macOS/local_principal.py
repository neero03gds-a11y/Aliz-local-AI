"""Read the current macOS account's opaque directory identifier.

The adapter translates a native account fact into a platform-neutral principal.
It never returns an account name to the Core, stores no credentials and does
not perform a biometric or password challenge.
"""

from __future__ import annotations

import os
import platform
import pwd
import subprocess

from Core.Identity.local_platform_authentication import LocalPlatformPrincipal


class MacOSLocalPrincipalProvider:
    """Return the current process user's macOS GeneratedUID as an opaque principal."""

    PLATFORM_ID = "macos"
    SOURCE = "macos.opendirectory.generated_uid"

    def read(self) -> LocalPlatformPrincipal:
        if platform.system() != "Darwin":
            raise RuntimeError("The macOS local-principal adapter can run only on macOS.")
        try:
            account_name = pwd.getpwuid(os.getuid()).pw_name
        except KeyError as error:
            raise RuntimeError("The current macOS account could not be resolved.") from error
        try:
            result = subprocess.run(
                ["/usr/bin/dscl", ".", "-read", f"/Users/{account_name}", "GeneratedUID"],
                check=True,
                capture_output=True,
                text=True,
                timeout=5,
            )
        except (OSError, subprocess.SubprocessError) as error:
            raise RuntimeError("The macOS directory identifier could not be read.") from error
        return LocalPlatformPrincipal(self.PLATFORM_ID, self._generated_uid(result.stdout), self.SOURCE)

    @staticmethod
    def _generated_uid(output: str) -> str:
        for line in output.splitlines():
            label, separator, value = line.partition(":")
            if separator and label.strip() == "GeneratedUID" and value.strip():
                return value.strip()
        raise RuntimeError("The macOS account has no readable GeneratedUID.")
