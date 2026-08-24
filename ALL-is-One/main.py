"""Command-line entry point for ALL-is-One."""

from __future__ import annotations

import argparse
import os
import platform
import signal
import sys
from pathlib import Path
from typing import Sequence

from Engine.config import ConfigLoader, ConfigurationError
from Engine.engine import Engine
from Engine.alpha_supervisor import read_alpha_supervisor_state
from Core.core import Core
from Core.Identity.local_owner import LocalOwnerIdentityService, LocalOwnerStatus
from Core.Identity.local_platform_authentication import (
    LocalPlatformAuthenticationService,
    LocalPlatformOwnerBindingService,
)
from Core.storage import StorageService
from Core.session_safety import SessionSafetyService
from Core.ai_provider import AIProviderService
from Core.capability_maturity import CapabilityMaturityRegistry
from Core.development_self_knowledge import DevelopmentSelfKnowledgeService
from Core.developer_alpha_evidence_composer import DeveloperAlphaEvidenceComposer
from Core.remote_provider_security import RemoteProviderProfile, RemoteProviderSecurityService
from Platform.ollama_provider import LocalOllamaProvider
from Platform.openai_provider import OpenAIProvider
from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore
from Platform.macOS.remote_provider_setup import (
    RemoteProviderCredentialSetupError,
    configure_openai_credential,
    has_openai_credential,
)
from Platform.macOS.storage import MacOSEncryptedStoreBackend, default_store_path
from Platform.macOS.local_principal import MacOSLocalPrincipalProvider
from Core.skill_runtime import SkillRuntime
from Skills.system_orientation import SystemOrientationSkill
from Skills.workspace_project_orientation import WorkspaceProjectOrientationSkill
from Skills.platform_environment_orientation import PlatformEnvironmentOrientationSkill
from Interaction.local_cli import LocalCLIAdapter
from Interaction.local_web import LocalWebUIAdapter
from Interaction.action_review import MacOSActionReviewService, WindowsActionReviewService
from Interaction.speech_review import MacOSSpeechReviewService
from Interaction.speech_input_review import MacOSSpeechInputReviewService
from Interaction.dictation_review import MacOSDictationReviewService
from Interaction.voice_session_gateway import VoiceSessionGateway
from Interaction.shortcuts_review import MacOSShortcutsReviewService
from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec
from Development.Alpha.distribution_evidence import AlphaDistributionEvidenceCodec


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Start ALL-is-One.")
    parser.add_argument("--config", type=Path, help="Path to an Engine JSON configuration file.")
    arguments, interaction_argv = parser.parse_known_args(argv)

    # Credential setup is intentionally outside Engine/Core startup.  It uses
    # the platform secret store directly and never puts the secret in config,
    # process arguments, logs or Core state.
    if interaction_argv == ["configure-openai"]:
        try:
            configure_openai_credential()
        except (RemoteProviderCredentialSetupError, RuntimeError) as error:
            print(f"OpenAI credential setup failed: {error}", file=sys.stderr)
            return 1
        print("OpenAI credential saved to the local macOS Keychain.")
        return 0
    if interaction_argv == ["openai-credential-status"]:
        try:
            available = has_openai_credential()
        except RuntimeError as error:
            print(f"OpenAI credential status failed: {error}", file=sys.stderr)
            return 1
        print("OpenAI credential: available" if available else "OpenAI credential: not configured")
        return 0

    if interaction_argv == ["configure-local-owner"]:
        return _configure_local_owner()
    if interaction_argv == ["local-owner-status"]:
        return _report_local_owner_status()
    if interaction_argv == ["configure-macos-owner-binding"]:
        return _configure_macos_owner_binding()
    if interaction_argv == ["macos-owner-session-status"]:
        return _report_macos_owner_session_status()

    application_root = Path(__file__).resolve().parent
    web_adapter: LocalWebUIAdapter | None = None
    try:
        config = ConfigLoader(application_root).load(arguments.config)
    except ConfigurationError as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2

    engine = Engine(config=config, application_root=application_root)
    storage = StorageService(MacOSEncryptedStoreBackend(default_store_path()))
    owner_runtime = LocalOwnerIdentityService(storage).load()
    if owner_runtime.status is LocalOwnerStatus.INVALID:
        print(
            f"Local owner identity is invalid: {owner_runtime.reason}",
            file=sys.stderr,
        )
        return 1
    if owner_runtime.status is LocalOwnerStatus.PROTECTED:
        print(
            f"Local owner identity is protected: {owner_runtime.reason}",
            file=sys.stderr,
        )
        return 1
    credential_store = MacOSRemoteProviderCredentialStore()
    session_safety = SessionSafetyService()
    local_platform_authentication = LocalPlatformAuthenticationService(
        owner_runtime.identities,
        LocalPlatformOwnerBindingService(storage),
        MacOSLocalPrincipalProvider(),
        session_safety,
    )
    # Advertise only models that have passed the account-scoped live API
    # capability check.  Codex product model names are not automatically
    # OpenAI API model entitlements, even when they appear in the desktop app.
    openai_models = ("gpt-5.6-luna",)
    providers_list = [OpenAIProvider(openai_models, credential_store=credential_store)]
    if config.local_ollama_enabled:
        providers_list.insert(0, LocalOllamaProvider(
            config.local_ollama_base_url, timeout=config.local_ollama_timeout_seconds
        ))
    providers = AIProviderService(tuple(providers_list))
    development_knowledge_root = application_root / "Knowledge" / "SystemDevelopment"
    maturity_registry = CapabilityMaturityRegistry.load(
        development_knowledge_root / "capability_maturity.json"
    )
    development_self_knowledge = DevelopmentSelfKnowledgeService(
        application_root.parent, development_knowledge_root
    )
    action_review = MacOSActionReviewService()
    dictation_review = (
        MacOSDictationReviewService() if platform.system() == "Darwin" else None
    )
    voice_sessions = VoiceSessionGateway()
    core_ref: dict[str, Core] = {}
    alpha_evidence = DeveloperAlphaEvidenceComposer(
        runtime_report=_alpha_runtime_status,
        core_state=lambda: core_ref["core"].state.value,
        dashboard_started=lambda: (
            web_adapter is not None and web_adapter.server_info is not None
        ),
        dictation_catalog=lambda: (
            dictation_review.catalog(core_ref["core"])
            if dictation_review is not None
            else None
        ),
        voice_status=voice_sessions.status,
        write_route_available=lambda: (
            web_adapter is not None and web_adapter.server_info is not None
        ),
        # The shared-context route has no runtime readiness report yet. Keep it
        # blocked instead of inferring availability from implementation files.
        shared_context_available=lambda: False,
        action_review_available=lambda: True,
        # These must later come from verified release artifacts. Automated test
        # existence is not runtime evidence and must not create false readiness.
        lifecycle_verification=_alpha_lifecycle_verification,
        distribution_verification=_alpha_distribution_verification,
    )
    core = Core(
        identity_registry=owner_runtime.identities,
        security_foundation=owner_runtime.security,
        storage_service=storage,
        ai_provider_service=providers,
        remote_provider_security_service=RemoteProviderSecurityService(
            (
                RemoteProviderProfile(
                    "openai",
                    "https://api.openai.com/v1",
                    permitted_models=openai_models,
                ),
            ),
            credential_presence=credential_store,
        ),
        skill_runtime=SkillRuntime(
            (
                SystemOrientationSkill(maturity_registry, development_self_knowledge),
                WorkspaceProjectOrientationSkill(),
                PlatformEnvironmentOrientationSkill(),
            )
        ),
        session_safety_service=session_safety,
        local_platform_authentication_service=local_platform_authentication,
        capability_maturity_registry=maturity_registry,
        developer_alpha_journey_evidence_provider=alpha_evidence,
    )
    core_ref["core"] = core
    previous_handlers = {
        signal.SIGINT: signal.getsignal(signal.SIGINT),
        signal.SIGTERM: signal.getsignal(signal.SIGTERM),
    }

    def request_shutdown(_signal_number: int, _frame: object) -> None:
        engine.request_shutdown()

    try:
        signal.signal(signal.SIGINT, request_shutdown)
        signal.signal(signal.SIGTERM, request_shutdown)
        runtime = engine.start()
        core.start(runtime)
        if interaction_argv:
            if interaction_argv[0] == "web":
                try:
                    web_adapter = LocalWebUIAdapter(
                        port=_parse_web_port(interaction_argv[1:]),
                        dashboard_token=os.environ.get("ALL_IS_ONE_DASHBOARD_TOKEN"),
                        dashboard_origin=os.environ.get("ALL_IS_ONE_DASHBOARD_ORIGIN"),
                        runtime_shutdown=(
                            lambda: os.kill(os.getppid(), signal.SIGTERM)
                            if os.environ.get("ALL_IS_ONE_ALPHA_RUNTIME") == "1"
                            else engine.request_shutdown()
                        ),
                        runtime_status=_alpha_runtime_status,
                    )
                except ValueError as error:
                    print(f"Command error: {error}", file=sys.stderr)
                    core.stop()
                    engine.stop()
                    return 2
                # The Dashboard owns the browser microphone stream.  Core owns
                # only its bounded lifecycle and never captures or stores audio.
                info = web_adapter.start(
                    core,
                    action_review=action_review,
                    windows_action_review=(
                        WindowsActionReviewService() if platform.system() == "Windows" else None
                    ),
                    speech_review=MacOSSpeechReviewService(),
                    speech_input_review=MacOSSpeechInputReviewService(),
                    dictation_review=dictation_review,
                    voice_sessions=voice_sessions,
                    shortcuts_review=MacOSShortcutsReviewService(),
                )
                print(f"ALL-is-One Local Web UI: {info.url}")
                print("Loopback-only developer preview. Press Ctrl-C to stop.")
                engine.wait_for_shutdown()
                voice_sessions.close()
                core.stop()
                engine.stop()
                return 0
            adapter = LocalCLIAdapter()
            result = (
                adapter.run_session(core, interaction_argv[1:])
                if interaction_argv[0] == "session"
                else adapter.execute(core, interaction_argv)
            )
            if result.output:
                print(result.output)
            core.stop()
            engine.stop()
            return result.exit_code
        engine.wait_for_shutdown()
        core.stop()
        engine.stop()
        return 0
    except KeyboardInterrupt:
        engine.request_shutdown()
        core.stop()
        engine.stop()
        return 0
    except Exception as error:
        print(f"Engine error: {error}", file=sys.stderr)
        core.stop()
        engine.stop()
        return 1
    finally:
        if web_adapter is not None:
            web_adapter.stop()
        for signal_number, previous_handler in previous_handlers.items():
            signal.signal(signal_number, previous_handler)


def _parse_web_port(argv: Sequence[str]) -> int:
    """Parse the only local-Web setting without offering a network bind option."""
    parser = argparse.ArgumentParser(prog="all-is-one web", add_help=False, exit_on_error=False)
    parser.add_argument("--port", type=int, default=8765)
    try:
        arguments = parser.parse_args(tuple(argv))
    except (argparse.ArgumentError, SystemExit) as error:
        raise ValueError("Use: web [--port <0-65535>].") from error
    return arguments.port


def _alpha_runtime_status() -> dict[str, object]:
    """Return bounded, non-secret lifecycle identity for the local Dashboard."""
    if os.environ.get("ALL_IS_ONE_ALPHA_RUNTIME") != "1":
        return {
            "schema": "developer_alpha_runtime_status.v1",
            "lifecycle": "development",
            "build_identity": os.environ.get("ALL_IS_ONE_BUILD_IDENTITY"),
            "started_at": None,
            "updated_at": None,
        }
    state_path = (
        Path.home()
        / "Library"
        / "Application Support"
        / "ALL-is-One"
        / "runtime-state.json"
    )
    snapshot = read_alpha_supervisor_state(state_path)
    if snapshot is None:
        return {
            "schema": "developer_alpha_runtime_status.v1",
            "lifecycle": "unknown",
            "build_identity": os.environ.get("ALL_IS_ONE_BUILD_IDENTITY"),
            "started_at": None,
            "updated_at": None,
        }
    return {
        "schema": "developer_alpha_runtime_status.v1",
        "lifecycle": snapshot.state.value,
        "build_identity": snapshot.build_identity
        or os.environ.get("ALL_IS_ONE_BUILD_IDENTITY"),
        "started_at": snapshot.started_at,
        "updated_at": snapshot.updated_at,
    }


def _alpha_lifecycle_verification() -> dict[str, object]:
    """Load exact release evidence without running or repairing lifecycle checks."""
    path = os.environ.get("ALL_IS_ONE_LIFECYCLE_EVIDENCE")
    build_identity = os.environ.get("ALL_IS_ONE_BUILD_IDENTITY")
    source_revision = os.environ.get("ALL_IS_ONE_SOURCE_REVISION")
    if not path or not build_identity or not source_revision:
        return {}
    try:
        artifact = AlphaLifecycleEvidenceCodec.load(
            path,
            expected_build_identity=build_identity,
            expected_source_revision=source_revision,
        )
    except ValueError:
        return {}
    return dict(artifact.verified_snapshot())


def _alpha_distribution_verification() -> dict[str, object]:
    """Load exact platform release evidence without installing or updating."""
    path = os.environ.get("ALL_IS_ONE_DISTRIBUTION_EVIDENCE")
    build_identity = os.environ.get("ALL_IS_ONE_BUILD_IDENTITY")
    source_revision = os.environ.get("ALL_IS_ONE_SOURCE_REVISION")
    if not path or not build_identity or not source_revision:
        return {}
    try:
        artifact = AlphaDistributionEvidenceCodec.load(
            path,
            expected_platform=platform.system(),
            expected_build_identity=build_identity,
            expected_source_revision=source_revision,
        )
    except ValueError:
        return {}
    return dict(artifact.verified_snapshot())


def _configure_local_owner() -> int:
    """Explicit, local-only owner setup with no password or biometric collection."""
    try:
        display_name = input("Local owner name (stored only in the encrypted local store): ").strip()
        runtime = LocalOwnerIdentityService(
            StorageService(MacOSEncryptedStoreBackend(default_store_path()))
        ).initialize(display_name)
    except (RuntimeError, ValueError) as error:
        print(f"Local owner setup failed: {error}", file=sys.stderr)
        return 1
    print(f"Local owner identity configured: {runtime.identities.owner.display_name}.")
    print("No password, biometric data or macOS account name was stored by ALL-is-One.")
    return 0


def _report_local_owner_status() -> int:
    """Report non-secret local-owner readiness without exposing an owner label."""
    try:
        runtime = LocalOwnerIdentityService(
            StorageService(MacOSEncryptedStoreBackend(default_store_path()))
        ).load()
    except RuntimeError as error:
        print(f"Local owner status failed: {error}", file=sys.stderr)
        return 1
    if runtime.status is LocalOwnerStatus.READY:
        print("Local owner identity: configured")
        return 0
    suffix = f" ({runtime.reason})" if runtime.reason else ""
    print(f"Local owner identity: {runtime.status.value}{suffix}")
    return 1 if runtime.status in {LocalOwnerStatus.PROTECTED, LocalOwnerStatus.INVALID} else 0


def _configure_macos_owner_binding() -> int:
    """Explicitly bind the configured owner to this Mac's opaque directory principal."""
    storage = StorageService(MacOSEncryptedStoreBackend(default_store_path()))
    try:
        runtime = LocalOwnerIdentityService(storage).load()
        if runtime.status is not LocalOwnerStatus.READY:
            print(f"macOS owner binding failed: local owner is {runtime.status.value}.", file=sys.stderr)
            return 1
        principal = MacOSLocalPrincipalProvider().read()
        LocalPlatformOwnerBindingService(storage).bind(runtime.identities.owner, principal)
    except (RuntimeError, ValueError) as error:
        print(f"macOS owner binding failed: {error}", file=sys.stderr)
        return 1
    print("macOS local owner binding configured.")
    print("ALL-is-One stored only an opaque macOS directory identifier in its encrypted local store.")
    return 0


def _report_macos_owner_session_status() -> int:
    """Report whether the current signed-in macOS principal matches the local owner binding."""
    storage = StorageService(MacOSEncryptedStoreBackend(default_store_path()))
    try:
        runtime = LocalOwnerIdentityService(storage).load()
        service = LocalPlatformAuthenticationService(
            runtime.identities,
            LocalPlatformOwnerBindingService(storage),
            MacOSLocalPrincipalProvider(),
            SessionSafetyService(),
        )
        snapshot = service.inspect()
    except RuntimeError as error:
        print(f"macOS owner session status failed: {error}", file=sys.stderr)
        return 1
    print(f"macOS owner session: {snapshot.status.value}")
    print(snapshot.reason)
    return 0 if snapshot.is_available else 1


if __name__ == "__main__":
    raise SystemExit(main())
