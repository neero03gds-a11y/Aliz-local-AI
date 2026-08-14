from pathlib import Path

from Development.Alpha.runtime_readiness import (
    AlphaReadinessStatus,
    AlphaRuntimeReadinessAuditor,
)


def _project(tmp_path: Path) -> Path:
    application = tmp_path / "ALL-is-One"
    (application / "Presentation" / "Dashboard" / "app").mkdir(parents=True)
    (tmp_path / "Docs" / "Constitution").mkdir(parents=True)
    (application / "main.py").write_text("", encoding="utf-8")
    (tmp_path / "Docs" / "Constitution" / "ALL_IS_ONE_ALKOTMANY.md").write_text(
        "# Constitution", encoding="utf-8"
    )
    (application / "Presentation" / "Dashboard" / "package.json").write_text(
        "{}", encoding="utf-8"
    )
    (application / "Presentation" / "Dashboard" / "app" / "page.tsx").write_text(
        "", encoding="utf-8"
    )
    return application


def test_audit_is_read_only_and_separates_runtime_from_install_readiness(tmp_path: Path) -> None:
    application = _project(tmp_path)
    report = AlphaRuntimeReadinessAuditor(
        application,
        system_name="Darwin",
        python_version=(3, 11, 0),
        module_available=lambda _: True,
        owner_status=lambda: "ready",
    ).inspect()

    assert report.runtime_ready is True
    assert report.install_ready is False
    indexed = {check.identifier: check for check in report.checks}
    assert indexed["runtime.owner"].status is AlphaReadinessStatus.READY
    assert indexed["installer.application_bundle"].status is AlphaReadinessStatus.WARNING
    assert indexed["runtime.supervisor"].status is AlphaReadinessStatus.WARNING
    assert not (tmp_path / "dist").exists()


def test_audit_blocks_unsupported_platform_and_missing_runtime(tmp_path: Path) -> None:
    application = tmp_path / "ALL-is-One"
    application.mkdir()
    report = AlphaRuntimeReadinessAuditor(
        application,
        system_name="FreeBSD",
        python_version=(3, 10, 9),
        module_available=lambda _: False,
    ).inspect()

    assert report.runtime_ready is False
    blocked = {
        check.identifier for check in report.checks
        if check.status is AlphaReadinessStatus.BLOCKED
    }
    assert "runtime.platform.desktop" in blocked
    assert "runtime.python" in blocked
    assert "runtime.entrypoint" in blocked
    assert "runtime.dependencies" in blocked


def test_audit_accepts_linux_as_a_supported_desktop_runtime(tmp_path: Path) -> None:
    application = _project(tmp_path)
    report = AlphaRuntimeReadinessAuditor(
        application,
        system_name="Linux",
        python_version=(3, 11, 0),
        module_available=lambda _: True,
        owner_status=lambda: "ready",
    ).inspect()

    indexed = {check.identifier: check for check in report.checks}
    assert indexed["runtime.platform.desktop"].status is AlphaReadinessStatus.READY
    assert indexed["installer.application_bundle"].summary == "Linux staging package not built"


def test_owner_invalidity_blocks_runtime_but_unconfigured_owner_is_onboarding_work(tmp_path: Path) -> None:
    application = _project(tmp_path)
    unconfigured = AlphaRuntimeReadinessAuditor(
        application,
        system_name="Darwin",
        python_version=(3, 11, 0),
        module_available=lambda _: True,
        owner_status=lambda: "unconfigured",
    ).inspect()
    invalid = AlphaRuntimeReadinessAuditor(
        application,
        system_name="Darwin",
        python_version=(3, 11, 0),
        module_available=lambda _: True,
        owner_status=lambda: "invalid",
    ).inspect()

    assert unconfigured.runtime_ready is True
    assert unconfigured.install_ready is False
    assert invalid.runtime_ready is False


def test_install_checks_use_canonical_distribution_and_dashboard_runtime_paths(tmp_path: Path) -> None:
    application = _project(tmp_path)
    dashboard = application / "Presentation" / "Dashboard"
    (dashboard / "dist" / "server").mkdir(parents=True)
    (dashboard / "dist" / "server" / "index.js").touch()
    (dashboard / "node_modules" / "vinext" / "dist" / "server").mkdir(parents=True)
    (dashboard / "node_modules" / "vinext" / "dist" / "server" / "prod-server.js").touch()
    bundle = tmp_path / "dist" / "Developer-Alpha" / "macOS" / "ALL-is-One.app"
    bundle.mkdir(parents=True)

    report = AlphaRuntimeReadinessAuditor(
        application,
        system_name="Darwin",
        python_version=(3, 11, 0),
        module_available=lambda _: True,
        owner_status=lambda: "ready",
    ).inspect()
    indexed = {check.identifier: check for check in report.checks}
    assert indexed["presentation.production_build"].status is AlphaReadinessStatus.READY
    assert indexed["installer.application_bundle"].status is AlphaReadinessStatus.READY
