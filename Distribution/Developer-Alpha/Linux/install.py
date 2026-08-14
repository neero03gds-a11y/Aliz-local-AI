"""User-scope install/update/rollback/uninstall contract for Linux Alpha."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import runpy
import shutil
import stat
import tempfile
from dataclasses import dataclass
from pathlib import Path

_VERIFY = runpy.run_path(str(Path(__file__).resolve().with_name("verify.py")), run_name="linux_package_verifier")
sha256_file = _VERIFY["sha256_file"]
verify_distribution = _VERIFY["verify_distribution"]


RECEIPT_SCHEMA = "all_is_one_linux_install_receipt.v1"


@dataclass(frozen=True, slots=True)
class InstallLayout:
    prefix: Path
    product_root: Path
    releases: Path
    current: Path
    previous: Path
    receipt: Path
    launcher: Path
    desktop: Path
    icon: Path


def layout_for(prefix: Path, *, allow_temporary: bool = False) -> InstallLayout:
    root = _validated_prefix(prefix, allow_temporary=allow_temporary)
    product = root / "lib" / "all-is-one"
    return InstallLayout(
        root,
        product,
        product / "releases",
        product / "current",
        product / "previous",
        product / "install-receipt.json",
        root / "bin" / "all-is-one-alpha",
        root / "share" / "applications" / "org.allisone.DeveloperAlpha.desktop",
        root / "share" / "icons" / "hicolor" / "256x256" / "apps" / "org.allisone.DeveloperAlpha.png",
    )


def install_distribution(
    package: Path,
    *,
    prefix: Path,
    replace: bool = False,
    allow_temporary: bool = False,
) -> dict[str, object]:
    package = package.expanduser().resolve()
    errors = verify_distribution(package)
    if errors:
        raise ValueError("Linux package verification failed: " + "; ".join(errors[:5]))
    layout = layout_for(prefix, allow_temporary=allow_temporary)
    metadata = _metadata(package)
    build_identity = str(metadata["build_identity"])
    if not re.fullmatch(r"[A-Za-z0-9.+_-]{1,160}", build_identity):
        raise ValueError("Build identity cannot be used as a release leaf.")
    prior = _read_receipt(layout.receipt)
    if prior is None and (
        layout.product_root.exists()
        or any(path.exists() or path.is_symlink() for path in (layout.launcher, layout.desktop, layout.icon))
    ):
        raise FileExistsError("Unmanaged files occupy the Linux Alpha install paths.")
    if prior is not None:
        verification = verify_installation(prefix=layout.prefix, allow_temporary=allow_temporary)
        if verification["status"] != "verified":
            raise RuntimeError("Existing Linux Alpha installation is not verified.")
        if prior["current_build"] != build_identity and not replace:
            raise FileExistsError("A different build exists; use explicit --replace for update.")
        if prior["current_build"] == build_identity:
            return verification

    layout.releases.mkdir(mode=0o755, parents=True, exist_ok=True)
    release = layout.releases / build_identity
    if release.exists():
        release_errors = verify_distribution(release)
        if release_errors:
            raise RuntimeError("Existing release leaf is not a verified package.")
    else:
        temporary = Path(tempfile.mkdtemp(prefix=f".{build_identity}.install-", dir=layout.releases))
        try:
            shutil.copytree(package, temporary, dirs_exist_ok=True, symlinks=False)
            copied_errors = verify_distribution(temporary)
            if copied_errors:
                raise RuntimeError("Copied release did not pass verification.")
            os.replace(temporary, release)
        except Exception:
            if temporary.exists():
                shutil.rmtree(temporary)
            raise

    old_current = _link_build(layout.current, layout.releases)
    if old_current is not None and old_current != build_identity:
        _atomic_link(layout.previous, f"releases/{old_current}", layout.releases)
    _install_artifacts(package, layout)
    _atomic_link(layout.current, f"releases/{build_identity}", layout.releases)
    previous = _link_build(layout.previous, layout.releases)
    receipt = {
        "schema": RECEIPT_SCHEMA,
        "current_build": build_identity,
        "previous_build": previous,
        "product_root": str(layout.product_root),
        "user_data_root": str(_xdg_state_root()),
        "user_data_preserved_on_uninstall": True,
        "owned_files": {
            str(layout.launcher): sha256_file(layout.launcher),
            str(layout.desktop): sha256_file(layout.desktop),
            str(layout.icon): sha256_file(layout.icon),
        },
    }
    _atomic_json(layout.receipt, receipt)
    return verify_installation(prefix=layout.prefix, allow_temporary=allow_temporary)


def verify_installation(*, prefix: Path, allow_temporary: bool = False) -> dict[str, object]:
    layout = layout_for(prefix, allow_temporary=allow_temporary)
    receipt = _read_receipt(layout.receipt)
    errors: list[str] = []
    if receipt is None:
        return {"schema": "all_is_one_linux_install_verification.v1", "status": "not_installed", "errors": ()}
    current = _link_build(layout.current, layout.releases)
    if current != receipt.get("current_build"):
        errors.append("Current release does not match receipt.")
    if current is not None:
        errors.extend(verify_distribution(layout.releases / current))
    owned = receipt.get("owned_files")
    if not isinstance(owned, dict):
        errors.append("Receipt has no owned-file inventory.")
    else:
        expected_paths = {str(layout.launcher), str(layout.desktop), str(layout.icon)}
        if set(owned) != expected_paths:
            errors.append("Receipt owned-file inventory is incomplete.")
        for raw_path, digest in owned.items():
            candidate = Path(raw_path)
            if candidate not in {layout.launcher, layout.desktop, layout.icon}:
                errors.append("Receipt contains an out-of-scope path.")
            elif candidate.is_symlink() or not candidate.is_file():
                errors.append(f"Installed artifact is missing: {candidate.name}")
            elif not isinstance(digest, str) or sha256_file(candidate) != digest:
                errors.append(f"Installed artifact checksum mismatch: {candidate.name}")
    if layout.desktop.is_file():
        desktop = layout.desktop.read_text(encoding="utf-8")
        if f"Exec={layout.launcher} run" not in desktop or "Terminal=false" not in desktop:
            errors.append("Installed desktop launcher is not prefix-bound.")
    return {
        "schema": "all_is_one_linux_install_verification.v1",
        "status": "verified" if not errors else "failed",
        "runtime_ready": False,
        "runtime_reason": "external_runtime_prerequisites_required",
        "current_build": current,
        "previous_build": _link_build(layout.previous, layout.releases),
        "user_data_root": str(_xdg_state_root()),
        "errors": tuple(errors),
    }


def rollback_installation(*, prefix: Path, allow_temporary: bool = False) -> dict[str, object]:
    layout = layout_for(prefix, allow_temporary=allow_temporary)
    verified = verify_installation(prefix=layout.prefix, allow_temporary=allow_temporary)
    if verified["status"] != "verified":
        raise RuntimeError("Rollback requires a verified installation.")
    current = _link_build(layout.current, layout.releases)
    previous = _link_build(layout.previous, layout.releases)
    if current is None or previous is None:
        raise RuntimeError("No verified previous Linux Alpha release is available.")
    if verify_distribution(layout.releases / previous):
        raise RuntimeError("Previous Linux Alpha release is not verified.")
    _atomic_link(layout.current, f"releases/{previous}", layout.releases)
    _atomic_link(layout.previous, f"releases/{current}", layout.releases)
    receipt = _read_receipt(layout.receipt)
    assert receipt is not None
    receipt["current_build"] = previous
    receipt["previous_build"] = current
    _atomic_json(layout.receipt, receipt)
    return verify_installation(prefix=layout.prefix, allow_temporary=allow_temporary)


def uninstall_distribution(*, prefix: Path, allow_temporary: bool = False) -> dict[str, object]:
    layout = layout_for(prefix, allow_temporary=allow_temporary)
    verified = verify_installation(prefix=layout.prefix, allow_temporary=allow_temporary)
    if verified["status"] == "not_installed":
        return {"schema": "all_is_one_linux_uninstall.v1", "status": "not_installed", "user_data_preserved": True}
    if verified["status"] != "verified":
        raise RuntimeError("Uninstall refuses an unverified or modified installation.")
    receipt = _read_receipt(layout.receipt)
    assert receipt is not None
    for candidate in (layout.launcher, layout.desktop, layout.icon):
        expected = receipt["owned_files"][str(candidate)]
        if candidate.is_symlink() or sha256_file(candidate) != expected:
            raise RuntimeError("Installed artifact changed before uninstall; refusing deletion.")
    for candidate in (layout.launcher, layout.desktop, layout.icon):
        candidate.unlink()
    shutil.rmtree(layout.product_root)
    return {
        "schema": "all_is_one_linux_uninstall.v1",
        "status": "uninstalled",
        "user_data_root": str(_xdg_state_root()),
        "user_data_preserved": True,
    }


def _install_artifacts(package: Path, layout: InstallLayout) -> None:
    desktop = (package / "share/applications/org.allisone.DeveloperAlpha.desktop").read_text(encoding="utf-8")
    desktop = desktop.replace("Exec=all-is-one-alpha run", f"Exec={layout.launcher} run")
    _atomic_copy(package / "launcher.py", layout.launcher, 0o755)
    _atomic_text(layout.desktop, desktop, 0o644)
    _atomic_copy(
        package / "share/icons/hicolor/256x256/apps/org.allisone.DeveloperAlpha.png",
        layout.icon,
        0o644,
    )


def _validated_prefix(prefix: Path, *, allow_temporary: bool) -> Path:
    expanded = prefix.expanduser().absolute()
    if expanded.exists() and expanded.is_symlink():
        raise PermissionError("Install prefix cannot be a symlink.")
    root = expanded.resolve(strict=False)
    if not root.is_absolute() or root == Path.home() or root == Path("/"):
        raise ValueError("Install prefix must be a dedicated absolute user-scope path.")
    forbidden = tuple(Path(value) for value in ("/bin", "/sbin", "/usr", "/etc", "/opt", "/var", "/lib", "/lib64"))
    if any(root == path or root.is_relative_to(path) for path in forbidden):
        raise PermissionError("System installation prefixes are forbidden.")
    if root.is_relative_to(Path.home()):
        return root
    temporary_root = Path(tempfile.gettempdir()).resolve()
    if allow_temporary and root.is_relative_to(temporary_root):
        return root
    raise PermissionError("Linux Alpha installation is limited to the user home scope.")


def _link_build(link: Path, releases: Path) -> str | None:
    if not link.is_symlink():
        if link.exists():
            raise RuntimeError(f"Expected an install-owned symlink: {link.name}")
        return None
    target = Path(os.readlink(link))
    if target.is_absolute() or len(target.parts) != 2 or target.parts[0] != "releases":
        raise RuntimeError(f"Install link escapes release root: {link.name}")
    build = target.parts[1]
    candidate = (link.parent / target).resolve()
    if candidate.parent != releases.resolve() or not candidate.is_dir():
        raise RuntimeError(f"Install link target is unavailable: {link.name}")
    return build


def _atomic_link(link: Path, target: str, releases: Path) -> None:
    build = Path(target).name
    if (releases / build).resolve().parent != releases.resolve() or not (releases / build).is_dir():
        raise RuntimeError("Release link target is invalid.")
    link.parent.mkdir(parents=True, exist_ok=True)
    temporary = link.parent / f".{link.name}.new-{os.getpid()}"
    if temporary.exists() or temporary.is_symlink():
        raise RuntimeError("Temporary install link already exists.")
    os.symlink(target, temporary)
    os.replace(temporary, link)


def _atomic_copy(source: Path, target: Path, mode: int) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as stream:
        _atomic_bytes(target, stream.read(), mode)


def _atomic_text(target: Path, content: str, mode: int) -> None:
    _atomic_bytes(target, content.encode("utf-8"), mode)


def _atomic_bytes(target: Path, content: bytes, mode: int) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    descriptor, raw = tempfile.mkstemp(prefix=f".{target.name}.", dir=target.parent)
    temporary = Path(raw)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.chmod(mode)
        os.replace(temporary, target)
    finally:
        if temporary.exists():
            temporary.unlink()


def _atomic_json(target: Path, payload: dict[str, object]) -> None:
    _atomic_text(target, json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", 0o600)


def _metadata(package: Path) -> dict[str, object]:
    payload = json.loads((package / "build-metadata.json").read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Linux package metadata must be an object.")
    return payload


def _read_receipt(path: Path) -> dict[str, object] | None:
    if not path.is_file() or path.is_symlink():
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError("Linux Alpha install receipt is unreadable.") from error
    if not isinstance(payload, dict) or payload.get("schema") != RECEIPT_SCHEMA:
        raise RuntimeError("Linux Alpha install receipt schema is invalid.")
    return payload


def _xdg_state_root() -> Path:
    configured = os.environ.get("XDG_STATE_HOME")
    base = Path(configured).expanduser() if configured else Path.home() / ".local" / "state"
    return base / "all-is-one"


def require_linux(system_name: str | None = None) -> None:
    if (system_name or platform.system()) != "Linux":
        raise RuntimeError("Linux Developer Alpha installation can run only on Linux.")


def main() -> int:
    require_linux()
    parser = argparse.ArgumentParser(description="Manage the user-scope Linux Developer Alpha.")
    parser.add_argument("command", choices=("install", "verify", "rollback", "uninstall"))
    parser.add_argument("--package", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--prefix", type=Path, default=Path.home() / ".local")
    parser.add_argument("--replace", action="store_true")
    arguments = parser.parse_args()
    if arguments.command == "install":
        result = install_distribution(arguments.package, prefix=arguments.prefix, replace=arguments.replace)
    elif arguments.command == "verify":
        result = verify_installation(prefix=arguments.prefix)
    elif arguments.command == "rollback":
        result = rollback_installation(prefix=arguments.prefix)
    else:
        result = uninstall_distribution(prefix=arguments.prefix)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("status") in {"verified", "uninstalled", "not_installed"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
