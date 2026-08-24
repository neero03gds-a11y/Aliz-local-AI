"""Read-only readiness audit for the supported desktop Developer Alpha."""

from __future__ import annotations

import importlib.util
import json
import platform
import sys
from collections.abc import Callable
from dataclasses import asdict, dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

from Engine.config import ConfigLoader, ConfigurationError
from Core.release_integrity import compare_release_manifest


class AlphaReadinessStatus(StrEnum):
    READY = "ready"
    WARNING = "warning"
    BLOCKED = "blocked"


@dataclass(frozen=True, slots=True)
class AlphaReadinessCheck:
    identifier: str
    status: AlphaReadinessStatus
    summary: str
    required_for_runtime: bool
    required_for_install: bool


@dataclass(frozen=True, slots=True)
class AlphaReadinessReport:
    schema: str
    checks: tuple[AlphaReadinessCheck, ...]

    @property
    def runtime_ready(self) -> bool:
        return not any(
            check.required_for_runtime and check.status is AlphaReadinessStatus.BLOCKED
            for check in self.checks
        )

    @property
    def install_ready(self) -> bool:
        return not any(
            check.required_for_install and check.status is not AlphaReadinessStatus.READY
            for check in self.checks
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": self.schema,
            "runtime_ready": self.runtime_ready,
            "install_ready": self.install_ready,
            "checks": [asdict(check) for check in self.checks],
        }


class AlphaRuntimeReadinessAuditor:
    """Inspect prerequisites without starting Core, Engine, providers or monitors."""

    REQUIRED_MODULES = ("cryptography", "psutil")

    def __init__(
        self,
        application_root: str | Path,
        *,
        system_name: str | None = None,
        python_version: tuple[int, int, int] | None = None,
        module_available: Callable[[str], bool] | None = None,
        owner_status: Callable[[], str] | None = None,
    ) -> None:
        self._application_root = Path(application_root).expanduser().resolve()
        self._project_root = self._application_root.parent
        self._system_name = system_name or platform.system()
        self._python_version = python_version or tuple(sys.version_info[:3])
        self._module_available = module_available or (
            lambda name: importlib.util.find_spec(name) is not None
        )
        self._owner_status = owner_status

    def inspect(self) -> AlphaReadinessReport:
        checks = (
            self._platform_check(),
            self._python_check(),
            self._entrypoint_check(),
            self._constitution_check(),
            self._dependencies_check(),
            self._configuration_check(),
            self._owner_check(),
            self._presentation_check(),
            self._dashboard_build_check(),
            self._release_integrity_check(),
            self._application_bundle_check(),
            self._supervisor_check(),
        )
        return AlphaReadinessReport("developer_alpha_readiness.v1", checks)

    def _platform_check(self) -> AlphaReadinessCheck:
        ready = self._system_name in {"Darwin", "Windows", "Linux"}
        return self._check(
            "runtime.platform.desktop",
            ready,
            f"{self._system_name} runtime available" if ready else f"unsupported host: {self._system_name}",
            runtime=True,
            install=True,
        )

    def _python_check(self) -> AlphaReadinessCheck:
        ready = self._python_version >= (3, 11, 0)
        version = ".".join(str(item) for item in self._python_version)
        return self._check(
            "runtime.python",
            ready,
            f"Python {version}" if ready else f"Python {version} is below 3.11",
            runtime=True,
            install=True,
        )

    def _entrypoint_check(self) -> AlphaReadinessCheck:
        ready = (self._application_root / "main.py").is_file()
        return self._check(
            "runtime.entrypoint",
            ready,
            "main.py available" if ready else "main.py missing",
            runtime=True,
            install=True,
        )

    def _constitution_check(self) -> AlphaReadinessCheck:
        path = self._project_root / "Docs" / "Constitution" / "ALL_IS_ONE_ALKOTMANY.md"
        ready = path.is_file()
        return self._check(
            "runtime.constitution",
            ready,
            "Constitution available" if ready else "Constitution missing",
            runtime=True,
            install=True,
        )

    def _dependencies_check(self) -> AlphaReadinessCheck:
        missing = tuple(name for name in self.REQUIRED_MODULES if not self._module_available(name))
        ready = not missing
        summary = "runtime dependencies available" if ready else f"missing: {', '.join(missing)}"
        return self._check(
            "runtime.dependencies", ready, summary, runtime=True, install=True
        )

    def _configuration_check(self) -> AlphaReadinessCheck:
        try:
            ConfigLoader(self._application_root).load()
        except ConfigurationError as error:
            return AlphaReadinessCheck(
                "runtime.configuration",
                AlphaReadinessStatus.BLOCKED,
                str(error),
                True,
                True,
            )
        return self._check(
            "runtime.configuration",
            True,
            "Engine configuration valid",
            runtime=True,
            install=True,
        )

    def _owner_check(self) -> AlphaReadinessCheck:
        if self._owner_status is None:
            return AlphaReadinessCheck(
                "runtime.owner",
                AlphaReadinessStatus.WARNING,
                "owner status not inspected in read-only portable audit",
                False,
                True,
            )
        try:
            status = self._owner_status()
        except RuntimeError as error:
            return AlphaReadinessCheck(
                "runtime.owner",
                AlphaReadinessStatus.BLOCKED,
                f"owner status unavailable: {error}",
                True,
                True,
            )
        if status == "ready":
            return self._check(
                "runtime.owner", True, "local owner configured", runtime=False, install=True
            )
        return AlphaReadinessCheck(
            "runtime.owner",
            AlphaReadinessStatus.WARNING if status == "unconfigured" else AlphaReadinessStatus.BLOCKED,
            f"local owner: {status}",
            status != "unconfigured",
            True,
        )

    def _presentation_check(self) -> AlphaReadinessCheck:
        root = self._application_root / "Presentation" / "Dashboard"
        ready = all((root / item).is_file() for item in ("package.json", "app/page.tsx"))
        return AlphaReadinessCheck(
            "presentation.snapshot",
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.WARNING,
            "Presentation Dashboard snapshot available" if ready else "approved Presentation snapshot pending",
            False,
            True,
        )

    def _application_bundle_check(self) -> AlphaReadinessCheck:
        if self._system_name == "Linux":
            package = self._project_root / "dist" / "Developer-Alpha" / "Linux"
            ready = (package / "build-metadata.json").is_file() and (
                package / "CHECKSUMS.sha256"
            ).is_file()
            available = "Linux Developer Alpha staging package built"
            missing = "Linux staging package not built"
        else:
            ready = (
                self._project_root
                / "dist"
                / "Developer-Alpha"
                / "macOS"
                / "ALL-is-One.app"
            ).is_dir()
            available = "Developer Alpha application bundle built"
            missing = "application bundle not built"
        return AlphaReadinessCheck(
            "installer.application_bundle",
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.WARNING,
            available if ready else missing,
            False,
            True,
        )

    def _dashboard_build_check(self) -> AlphaReadinessCheck:
        root = self._application_root / "Presentation" / "Dashboard"
        ready = (root / "dist" / "server" / "index.js").is_file() and (
            root / "node_modules" / "vinext" / "dist" / "server" / "prod-server.js"
        ).is_file()
        return AlphaReadinessCheck(
            "presentation.production_build",
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.WARNING,
            "Dashboard production runtime available" if ready else "Dashboard production runtime not built",
            False,
            True,
        )

    def _release_integrity_check(self) -> AlphaReadinessCheck:
        differences = compare_release_manifest(self._project_root)
        ready = not differences
        return AlphaReadinessCheck(
            "release.integrity_manifest",
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.BLOCKED,
            "release integrity manifest is current"
            if ready
            else f"release integrity manifest has {len(differences)} difference(s)",
            False,
            True,
        )

    def _supervisor_check(self) -> AlphaReadinessCheck:
        ready = (self._application_root / "Engine" / "alpha_supervisor.py").is_file()
        return AlphaReadinessCheck(
            "runtime.supervisor",
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.WARNING,
            "Alpha process supervisor available" if ready else "process supervisor pending",
            False,
            True,
        )

    @staticmethod
    def _check(
        identifier: str,
        ready: bool,
        summary: str,
        *,
        runtime: bool,
        install: bool,
    ) -> AlphaReadinessCheck:
        return AlphaReadinessCheck(
            identifier,
            AlphaReadinessStatus.READY if ready else AlphaReadinessStatus.BLOCKED,
            summary,
            runtime,
            install,
        )


def main() -> int:
    application_root = Path(__file__).resolve().parents[2]
    report = AlphaRuntimeReadinessAuditor(application_root).inspect()
    print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    return 0 if report.runtime_ready else 1


if __name__ == "__main__":
    raise SystemExit(main())
