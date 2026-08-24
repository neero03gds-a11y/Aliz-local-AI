"""Build a thin, source-linked macOS Developer Alpha application bundle."""

from __future__ import annotations

import argparse
import os
import plistlib
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


BUNDLE_IDENTIFIER = "local.all-is-one.developer-alpha"
BUNDLE_VERSION = "0.1.0"
_SAFE_IDENTITY = re.compile(r"[A-Za-z0-9._+:-]{1,256}\Z")


def build_bundle(
    project_root: Path,
    output_root: Path,
    *,
    replace: bool = False,
    version: str = BUNDLE_VERSION,
    build_identity: str | None = None,
    source_revision: str | None = None,
    lifecycle_evidence: Path | None = None,
) -> Path:
    if build_identity is not None and _SAFE_IDENTITY.fullmatch(build_identity) is None:
        raise ValueError("The build identity contains unsafe characters.")
    if source_revision is not None and _SAFE_IDENTITY.fullmatch(source_revision) is None:
        raise ValueError("The source revision contains unsafe characters.")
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
        launcher.write_text(
            _launcher(
                project_root,
                build_identity=build_identity,
                source_revision=source_revision,
                has_lifecycle_evidence=lifecycle_evidence is not None,
            ),
            encoding="utf-8",
        )
        os.chmod(launcher, 0o755)
        (resources / "developer-source-root.txt").write_text(
            f"{application_root}\n", encoding="utf-8"
        )
        if lifecycle_evidence is not None:
            source = lifecycle_evidence.expanduser().resolve()
            if not source.is_file():
                raise ValueError("Lifecycle evidence artifact is missing.")
            shutil.copy2(source, resources / "lifecycle-evidence.json")
        icon = project_root / "Visual" / "Dashboard-Shell" / "Prototype" / "public" / "all-is-one-icon.png"
        icon_file: str | None = None
        if icon.is_file():
            shutil.copy2(icon, resources / "all-is-one-icon.png")
            icon_file = _build_icns(icon, resources)
        with (bundle / "Contents" / "Info.plist").open("wb") as stream:
            plistlib.dump(
                _info_plist(
                    icon_file,
                    version=version,
                    build_identity=build_identity,
                    source_revision=source_revision,
                ),
                stream,
                sort_keys=True,
            )
        if destination.exists():
            shutil.rmtree(destination)
        os.replace(bundle, destination)
    return destination


def _launcher(
    project_root: Path,
    *,
    build_identity: str | None = None,
    source_revision: str | None = None,
    has_lifecycle_evidence: bool = False,
) -> str:
    application_root = project_root / "ALL-is-One"
    python = application_root / ".venv" / "bin" / "python"
    identity_export = (
        f'export ALL_IS_ONE_BUILD_IDENTITY="{build_identity}"\n'
        if build_identity is not None
        else ""
    )
    revision_export = (
        f'export ALL_IS_ONE_SOURCE_REVISION="{source_revision}"\n'
        if source_revision is not None
        else ""
    )
    evidence_export = (
        'APP_RESOURCES="$(cd "$(dirname "$0")/../Resources" && pwd)"\n'
        'export ALL_IS_ONE_LIFECYCLE_EVIDENCE="$APP_RESOURCES/lifecycle-evidence.json"\n'
        if has_lifecycle_evidence
        else ""
    )
    return (
        "#!/bin/zsh\n"
        "set -eu\n"
        f"{identity_export}"
        f"{revision_export}"
        f"{evidence_export}"
        f'cd "{application_root}"\n'
        f'exec "{python}" -m Development.Alpha.resident run '
        f'--source-root "{application_root}"\n'
    )


def _build_icns(source: Path, resources: Path) -> str | None:
    """Create the native Finder/Dock icon without changing the source asset."""
    iconset = resources / "all-is-one.iconset"
    iconset.mkdir()
    variants = ((16, "icon_16x16.png"), (32, "icon_16x16@2x.png"),
                (32, "icon_32x32.png"), (64, "icon_32x32@2x.png"),
                (128, "icon_128x128.png"), (256, "icon_128x128@2x.png"),
                (256, "icon_256x256.png"), (512, "icon_256x256@2x.png"),
                (512, "icon_512x512.png"), (1024, "icon_512x512@2x.png"))
    try:
        for size, name in variants:
            subprocess.run(
                ("/usr/bin/sips", "-z", str(size), str(size), str(source), "--out", str(iconset / name)),
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        destination = resources / "all-is-one.icns"
        subprocess.run(
            ("/usr/bin/iconutil", "-c", "icns", str(iconset), "-o", str(destination)),
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return destination.name
    except (OSError, subprocess.SubprocessError):
        # Modern Launch Services can still use the bundled PNG during the
        # unsigned Developer Alpha phase.  A signed release should ship ICNS.
        return "all-is-one-icon.png"
    finally:
        shutil.rmtree(iconset, ignore_errors=True)


def _info_plist(
    icon_file: str | None = None,
    *,
    version: str = BUNDLE_VERSION,
    build_identity: str | None = None,
    source_revision: str | None = None,
) -> dict[str, object]:
    values: dict[str, object] = {
        "CFBundleDevelopmentRegion": "hu",
        "CFBundleDisplayName": "ALL-is-One",
        "CFBundleExecutable": "ALL-is-One",
        "CFBundleIdentifier": BUNDLE_IDENTIFIER,
        "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleName": "ALL-is-One",
        "CFBundlePackageType": "APPL",
        "CFBundleShortVersionString": version,
        "CFBundleVersion": "1",
        "LSMinimumSystemVersion": "13.0",
        "NSHighResolutionCapable": True,
    }
    if icon_file is not None:
        values["CFBundleIconFile"] = icon_file
    if build_identity is not None:
        values["ALLIsOneBuildIdentity"] = build_identity
    if source_revision is not None:
        values["ALLIsOneSourceRevision"] = source_revision
    return values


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
