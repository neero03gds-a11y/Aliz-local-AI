"""Build a thin, source-linked macOS Developer Alpha application bundle."""

from __future__ import annotations

import argparse
import os
import plistlib
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory


BUNDLE_IDENTIFIER = "local.all-is-one.developer-alpha"
BUNDLE_VERSION = "0.1.0"


def build_bundle(project_root: Path, output_root: Path, *, replace: bool = False) -> Path:
    project_root = project_root.expanduser().resolve()
    application_root = project_root / "ALL-is-One"
    python = application_root / ".venv" / "bin" / "python"
    resident = application_root / "Development" / "Alpha" / "resident.py"
    if not python.is_file() or not resident.is_file():
        raise ValueError("The Developer Alpha source runtime is incomplete.")
    output_root = output_root.expanduser().resolve()
    destination = output_root / "ALL-is-One.app"
    if destination.exists() and not replace:
        raise FileExistsError("The Developer Alpha bundle already exists; use explicit replace.")
    output_root.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(dir=output_root) as temporary_directory:
        bundle = Path(temporary_directory) / "ALL-is-One.app"
        macos = bundle / "Contents" / "MacOS"
        resources = bundle / "Contents" / "Resources"
        macos.mkdir(parents=True)
        resources.mkdir(parents=True)
        launcher = macos / "ALL-is-One"
        launcher.write_text(_launcher(project_root), encoding="utf-8")
        os.chmod(launcher, 0o755)
        with (bundle / "Contents" / "Info.plist").open("wb") as stream:
            plistlib.dump(_info_plist(), stream, sort_keys=True)
        (resources / "developer-source-root.txt").write_text(
            f"{application_root}\n", encoding="utf-8"
        )
        icon = project_root / "Visual" / "Dashboard-Shell" / "Prototype" / "public" / "all-is-one-icon.png"
        if icon.is_file():
            shutil.copy2(icon, resources / "all-is-one-icon.png")
        if destination.exists():
            shutil.rmtree(destination)
        os.replace(bundle, destination)
    return destination


def _launcher(project_root: Path) -> str:
    application_root = project_root / "ALL-is-One"
    python = application_root / ".venv" / "bin" / "python"
    return (
        "#!/bin/zsh\n"
        "set -eu\n"
        f'exec "{python}" -m Development.Alpha.resident run '
        f'--source-root "{application_root}"\n'
    )


def _info_plist() -> dict[str, object]:
    return {
        "CFBundleDevelopmentRegion": "hu",
        "CFBundleDisplayName": "ALL-is-One",
        "CFBundleExecutable": "ALL-is-One",
        "CFBundleIdentifier": BUNDLE_IDENTIFIER,
        "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleName": "ALL-is-One",
        "CFBundlePackageType": "APPL",
        "CFBundleShortVersionString": BUNDLE_VERSION,
        "CFBundleVersion": "1",
        "LSMinimumSystemVersion": "13.0",
        "NSHighResolutionCapable": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build ALL-is-One Developer Alpha.app")
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--replace", action="store_true")
    arguments = parser.parse_args()
    destination = build_bundle(
        arguments.project_root, arguments.output_root, replace=arguments.replace
    )
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
