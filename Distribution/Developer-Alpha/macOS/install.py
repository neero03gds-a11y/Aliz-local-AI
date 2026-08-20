"""Verified, user-scope install/update/rollback/uninstall for macOS Alpha."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import shutil
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


RECEIPT_SCHEMA = "all_is_one_macos_install_receipt.v1"


def _load_verifier():
    path = Path(__file__).resolve().with_name("verify.py")
    spec = importlib.util.spec_from_file_location("all_is_one_macos_package_verifier", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("macOS Alpha package verifier is unavailable.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.verify_distribution


@dataclass(frozen=True, slots=True)
class InstallLayout:
    applications_root: Path
    state_root: Path
    releases: Path
    replaced: Path
    receipt: Path
    application: Path
    user_data_root: Path
    trash_root: Path


def layout_for(
    *,
    applications_root: Path | None = None,
    state_root: Path | None = None,
    user_data_root: Path | None = None,
    trash_root: Path | None = None,
    allow_temporary: bool = False,
) -> InstallLayout:
    home = Path.home().resolve()
    applications = _validated_user_path(applications_root or home / "Applications", home, allow_temporary)
    state = _validated_user_path(
        state_root or home / "Library" / "Application Support" / "ALL-is-One" / "DeveloperAlpha",
        home,
        allow_temporary,
    )
    product_root = state
    return InstallLayout(
        applications_root=applications,
        state_root=product_root,
        releases=product_root / "releases",
        replaced=product_root / "replaced",
        receipt=product_root / "install-receipt.json",
        application=applications / "ALL-is-One.app",
        user_data_root=_validated_user_path(
            user_data_root or home / "Library" / "Application Support" / "ALL-is-One" / "Data",
            home,
            allow_temporary,
        ),
        trash_root=_validated_user_path(trash_root or home / ".Trash", home, allow_temporary),
    )


def install_distribution(
    package: Path,
    *,
    replace: bool = False,
    applications_root: Path | None = None,
    state_root: Path | None = None,
    user_data_root: Path | None = None,
    trash_root: Path | None = None,
    allow_temporary: bool = False,
) -> dict[str, object]:
    require_macos()
    package = package.expanduser().resolve()
    errors = _load_verifier()(package)
    if errors:
        raise ValueError("macOS package verification failed: " + "; ".join(errors[:5]))
    layout = layout_for(
        applications_root=applications_root, state_root=state_root,
        user_data_root=user_data_root, trash_root=trash_root, allow_temporary=allow_temporary
    )
    metadata = _metadata(package)
    build = _build_leaf(metadata)
    prior = _read_receipt(layout.receipt)
    if prior is None and (layout.application.exists() or layout.state_root.exists()):
        raise FileExistsError("Unmanaged files occupy the macOS Alpha install paths.")
    if prior is not None:
        verified = verify_installation(
            applications_root=layout.applications_root, state_root=layout.state_root,
            user_data_root=layout.user_data_root, trash_root=layout.trash_root,
            allow_temporary=allow_temporary
        )
        if verified["status"] != "verified":
            raise RuntimeError("Existing macOS Alpha installation is not verified.")
        if prior["current_build"] == build:
            return verified
        if not replace:
            raise FileExistsError("A different build exists; use explicit --replace for update.")

    release = _store_verified_release(package, layout, build)
    previous = prior["current_build"] if prior is not None else None
    _replace_application(release / "ALL-is-One.app", layout.application, layout.replaced)
    receipt = {
        "schema": RECEIPT_SCHEMA,
        "current_build": build,
        "previous_build": previous,
        "application": str(layout.application),
        "state_root": str(layout.state_root),
        "user_data_root": str(layout.user_data_root),
        "user_data_preserved_on_uninstall": True,
        "application_sha256": sha256_tree(layout.application),
        "installed_at": datetime.now(timezone.utc).isoformat(),
    }
    _atomic_json(layout.receipt, receipt)
    return verify_installation(
        applications_root=layout.applications_root, state_root=layout.state_root,
        user_data_root=layout.user_data_root, trash_root=layout.trash_root,
        allow_temporary=allow_temporary
    )


def verify_installation(
    *,
    applications_root: Path | None = None,
    state_root: Path | None = None,
    user_data_root: Path | None = None,
    trash_root: Path | None = None,
    allow_temporary: bool = False,
) -> dict[str, object]:
    layout = layout_for(
        applications_root=applications_root, state_root=state_root,
        user_data_root=user_data_root, trash_root=trash_root, allow_temporary=allow_temporary
    )
    receipt = _read_receipt(layout.receipt)
    if receipt is None:
        return {"schema": "all_is_one_macos_install_verification.v1", "status": "not_installed", "errors": ()}
    errors: list[str] = []
    current = receipt.get("current_build")
    if not isinstance(current, str) or _release_path(layout, current) is None:
        errors.append("Current release receipt is invalid.")
    elif _load_verifier()(_release_path(layout, current)):
        errors.append("Current stored package is not verified.")
    if not layout.application.is_dir() or layout.application.is_symlink():
        errors.append("Installed application is missing or unsafe.")
    elif receipt.get("application_sha256") != sha256_tree(layout.application):
        errors.append("Installed application checksum mismatch.")
    return {
        "schema": "all_is_one_macos_install_verification.v1",
        "status": "verified" if not errors else "failed",
        "current_build": current,
        "previous_build": receipt.get("previous_build"),
        "user_data_root": str(layout.user_data_root),
        "errors": tuple(errors),
    }


def rollback_installation(**kwargs) -> dict[str, object]:
    layout = layout_for(**_layout_kwargs(kwargs))
    verified = verify_installation(**kwargs)
    if verified["status"] != "verified":
        raise RuntimeError("Rollback requires a verified macOS Alpha installation.")
    current, previous = verified["current_build"], verified["previous_build"]
    if not isinstance(current, str) or not isinstance(previous, str):
        raise RuntimeError("No verified previous macOS Alpha release is available.")
    release = _release_path(layout, previous)
    if release is None or _load_verifier()(release):
        raise RuntimeError("Previous macOS Alpha release is not verified.")
    _replace_application(release / "ALL-is-One.app", layout.application, layout.replaced)
    receipt = _read_receipt(layout.receipt)
    assert receipt is not None
    receipt["current_build"], receipt["previous_build"] = previous, current
    receipt["application_sha256"] = sha256_tree(layout.application)
    _atomic_json(layout.receipt, receipt)
    return verify_installation(**kwargs)


def uninstall_distribution(**kwargs) -> dict[str, object]:
    layout = layout_for(**_layout_kwargs(kwargs))
    verified = verify_installation(**kwargs)
    if verified["status"] == "not_installed":
        return {"schema": "all_is_one_macos_uninstall.v1", "status": "not_installed", "user_data_preserved": True}
    if verified["status"] != "verified":
        raise RuntimeError("Uninstall refuses an unverified or modified installation.")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    destination = _unique_path(layout.trash_root / f"ALL-is-One.{stamp}.app")
    layout.trash_root.mkdir(mode=0o700, parents=True, exist_ok=True)
    shutil.move(str(layout.application), str(destination))
    state_destination = _unique_path(layout.trash_root / f"ALL-is-One-DeveloperAlpha-state.{stamp}")
    shutil.move(str(layout.state_root), str(state_destination))
    return {
        "schema": "all_is_one_macos_uninstall.v1",
        "status": "uninstalled",
        "trashed_application": str(destination),
        "trashed_install_state": str(state_destination),
        "user_data_root": str(layout.user_data_root),
        "user_data_preserved": True,
    }


def sha256_tree(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            raise ValueError("Installed application must contain regular files only.")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError("Installed application must contain regular files only.")
        digest.update(relative.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def _store_verified_release(package: Path, layout: InstallLayout, build: str) -> Path:
    layout.releases.mkdir(mode=0o700, parents=True, exist_ok=True)
    release = layout.releases / build
    if release.exists():
        if _load_verifier()(release):
            raise RuntimeError("Existing stored release is not verified.")
        return release
    temporary = Path(tempfile.mkdtemp(prefix=f".{build}.install-", dir=layout.releases))
    try:
        shutil.copytree(package, temporary, dirs_exist_ok=True, symlinks=False)
        if _load_verifier()(temporary):
            raise RuntimeError("Copied macOS package did not pass verification.")
        os.replace(temporary, release)
        return release
    except Exception:
        if temporary.exists():
            shutil.rmtree(temporary)
        raise


def _replace_application(source: Path, target: Path, replaced_root: Path) -> None:
    if not source.is_dir() or source.is_symlink():
        raise RuntimeError("Release application is unavailable.")
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    staging_root = Path(tempfile.mkdtemp(prefix=".ALL-is-One.install-", dir=target.parent))
    temporary = staging_root / target.name
    archived: Path | None = None
    try:
        shutil.copytree(source, temporary, symlinks=False)
        if target.exists():
            replaced_root.mkdir(mode=0o700, parents=True, exist_ok=True)
            archived = _unique_path(replaced_root / "ALL-is-One.replaced.app")
            os.replace(target, archived)
        os.replace(temporary, target)
    except Exception:
        if archived is not None and archived.exists() and not target.exists():
            os.replace(archived, target)
        raise
    finally:
        # Only the empty private staging directory is removed; installed and
        # replaced applications remain recoverable under user-controlled paths.
        if staging_root.exists() and not any(staging_root.iterdir()):
            staging_root.rmdir()


def _validated_user_path(value: Path, home: Path, allow_temporary: bool) -> Path:
    candidate = value.expanduser().absolute()
    if candidate.exists() and candidate.is_symlink():
        raise PermissionError("Install paths cannot be symlinks.")
    resolved = candidate.resolve(strict=False)
    if resolved == home or resolved == Path("/"):
        raise ValueError("A dedicated user-scope install path is required.")
    if resolved.is_relative_to(home):
        return resolved
    temporary_roots = (Path(tempfile.gettempdir()).resolve(), Path("/private/tmp"))
    if allow_temporary and any(resolved.is_relative_to(root) for root in temporary_roots):
        return resolved
    raise PermissionError("macOS Alpha installation is limited to the user home scope.")


def _build_leaf(metadata: dict[str, object]) -> str:
    value = metadata.get("build_identity")
    if not isinstance(value, str) or not value or any(char not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._+:-" for char in value):
        raise ValueError("Build identity cannot be used as a release leaf.")
    return value


def _metadata(package: Path) -> dict[str, object]:
    payload = json.loads((package / "build-metadata.json").read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("macOS package metadata must be an object.")
    return payload


def _read_receipt(path: Path) -> dict[str, object] | None:
    if not path.is_file() or path.is_symlink():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError("macOS Alpha install receipt is unreadable.") from error
    if not isinstance(value, dict) or value.get("schema") != RECEIPT_SCHEMA:
        raise RuntimeError("macOS Alpha install receipt schema is invalid.")
    return value


def _release_path(layout: InstallLayout, build: str) -> Path | None:
    candidate = layout.releases / build
    return candidate if candidate.parent == layout.releases and candidate.is_dir() and not candidate.is_symlink() else None


def _atomic_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    descriptor, temporary_raw = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_raw)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        temporary.chmod(0o600)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def _unique_path(candidate: Path) -> Path:
    value = candidate
    suffix = 1
    while value.exists() or value.is_symlink():
        value = candidate.with_name(f"{candidate.name}.{suffix}")
        suffix += 1
    return value


def _layout_kwargs(kwargs: dict[str, object]) -> dict[str, object]:
    return {key: kwargs[key] for key in ("applications_root", "state_root", "user_data_root", "trash_root", "allow_temporary") if key in kwargs}


def require_macos(system_name: str | None = None) -> None:
    if (system_name or platform.system()) != "Darwin":
        raise RuntimeError("macOS Developer Alpha installation can run only on macOS.")


def main() -> int:
    require_macos()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("install", "verify", "rollback", "uninstall"))
    parser.add_argument("--package", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--replace", action="store_true")
    arguments = parser.parse_args()
    if arguments.command == "install":
        result = install_distribution(arguments.package, replace=arguments.replace)
    elif arguments.command == "verify":
        result = verify_installation()
    elif arguments.command == "rollback":
        result = rollback_installation()
    else:
        result = uninstall_distribution()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("status") in {"verified", "uninstalled", "not_installed"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
