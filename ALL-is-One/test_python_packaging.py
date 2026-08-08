from pathlib import Path
import tomllib


def test_python_packaging_declares_runtime_and_development_boundaries() -> None:
    project_root = Path(__file__).resolve().parents[1]
    payload = tomllib.loads((project_root / "pyproject.toml").read_text(encoding="utf-8"))
    assert payload["build-system"]["build-backend"] == "setuptools.build_meta"
    assert payload["project"]["requires-python"] == ">=3.11"
    assert payload["project"]["scripts"]["all-is-one"] == "main:main"
    assert "pytest>=9,<10" in payload["project"]["optional-dependencies"]["dev"]
    assert payload["tool"]["setuptools"]["package-dir"] == {"": "ALL-is-One"}


def test_declared_package_roots_exist() -> None:
    project_root = Path(__file__).resolve().parents[1]
    payload = tomllib.loads((project_root / "pyproject.toml").read_text(encoding="utf-8"))
    source_root = project_root / payload["tool"]["setuptools"]["package-dir"][""]
    for pattern in payload["tool"]["setuptools"]["packages"]["find"]["include"]:
        assert (source_root / pattern.removesuffix("*")).is_dir()
