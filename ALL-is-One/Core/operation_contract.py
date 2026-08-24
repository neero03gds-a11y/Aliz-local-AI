"""Core-owned contracts for bounded, user-visible operations.

An Operation Contract describes what an already supported action means. It is
not an executable command, an Integration, an approval or a policy decision.
It prevents a Skill from freely choosing an action's capability, impact or
parameter shape when asking the Core for a decision.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping

from Core.Identity.identity import AuthenticationContext
from Core.decision import ActionImpact


class OperationKind(StrEnum):
    """User-visible operation categories; no category carries execution rights."""

    REVEAL = "reveal"
    OPEN = "open"
    READ = "read"
    CREATE = "create"
    MODIFY = "modify"
    TRASH = "trash"
    RESTORE = "restore"
    DELETE = "delete"
    AUTOMATE = "automate"
    SPEAK = "speak"
    WINDOW = "window"


@dataclass(frozen=True, slots=True)
class OperationRequest:
    """One user-originated request with an exact, immutable target shape."""

    action: str
    source: str
    parameters: Mapping[str, str]
    authentication: AuthenticationContext | None = None

    def __post_init__(self) -> None:
        if not self.action.strip() or not self.source.strip():
            raise ValueError("An operation request requires an action and source.")
        if any(not key.strip() or not value.strip() for key, value in self.parameters.items()):
            raise ValueError("Operation parameters require non-empty string keys and values.")
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))


@dataclass(frozen=True, slots=True)
class OperationContract:
    """Core-approved semantics for one named action family."""

    action: str
    kind: OperationKind
    impact: ActionImpact
    capability: str
    required_parameters: frozenset[str]
    optional_parameters: frozenset[str] = frozenset()
    capability_when_parameter_present: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.action.strip() or not self.capability.strip():
            raise ValueError("An operation contract requires an action and capability.")
        if not self.required_parameters.isdisjoint(self.optional_parameters):
            raise ValueError("Required and optional operation parameters must not overlap.")
        mapping = dict(self.capability_when_parameter_present)
        if any(
            not key.strip() or not value.strip() or key not in self.optional_parameters
            for key, value in mapping.items()
        ):
            raise ValueError("Conditional operation capabilities require declared optional parameters.")
        object.__setattr__(self, "capability_when_parameter_present", MappingProxyType(mapping))

    def validate(self, parameters: Mapping[str, str]) -> str:
        """Validate the operation shape and return its Core-owned capability."""
        supplied = frozenset(parameters)
        allowed = self.required_parameters | self.optional_parameters
        missing = self.required_parameters - supplied
        unexpected = supplied - allowed
        if missing:
            raise ValueError(f"The operation is missing required parameters: {', '.join(sorted(missing))}.")
        if unexpected:
            raise ValueError(f"The operation has unsupported parameters: {', '.join(sorted(unexpected))}.")
        if any(not parameters[key].strip() for key in supplied):
            raise ValueError("Operation parameters cannot be blank.")
        for parameter, capability in self.capability_when_parameter_present.items():
            if parameter in supplied:
                return capability
        return self.capability


class OperationContractCatalog:
    """Resolve only registered operation semantics; no dynamic action loading."""

    def __init__(self, contracts: tuple[OperationContract, ...] | None = None) -> None:
        registered = contracts or self.default_contracts()
        self._by_action = {contract.action: contract for contract in registered}
        if len(self._by_action) != len(registered):
            raise ValueError("Operation contracts must use unique action identifiers.")

    def resolve(self, request: OperationRequest) -> tuple[OperationContract, str]:
        contract = self._by_action.get(request.action)
        if contract is None:
            raise ValueError(f"The operation '{request.action}' is not registered in the Core contract catalog.")
        return contract, contract.validate(request.parameters)

    def all(self) -> tuple[OperationContract, ...]:
        return tuple(self._by_action.values())

    @staticmethod
    def default_contracts() -> tuple[OperationContract, ...]:
        """Return the current visual-use operations shared by macOS and Windows."""
        return (
            OperationContract("macos.finder.reveal", OperationKind.REVEAL, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("macos.application.open", OperationKind.OPEN, ActionImpact.LOCAL, "applications", frozenset({"application_path"})),
            OperationContract(
                "macos.application.quit", OperationKind.MODIFY, ActionImpact.LOCAL, "applications",
                frozenset({"owner_pid", "bundle_identifier"}),
            ),
            OperationContract(
                "macos.window.minimize", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({"owner_pid", "window_id", "x", "y", "width", "height"}),
            ),
            OperationContract(
                "macos.window.restore", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({"owner_pid", "window_id", "x", "y", "width", "height"}),
            ),
            OperationContract(
                "macos.window.set_bounds", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({
                    "owner_pid", "window_id", "x", "y", "width", "height",
                    "target_x", "target_y", "target_width", "target_height",
                }),
            ),
            OperationContract(
                "macos.window.enter_fullscreen", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({"owner_pid", "window_id", "x", "y", "width", "height"}),
            ),
            OperationContract(
                "macos.window.exit_fullscreen", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({"owner_pid", "window_id", "x", "y", "width", "height"}),
            ),
            OperationContract(
                "macos.document.open", OperationKind.OPEN, ActionImpact.LOCAL, "filesystem",
                frozenset({"target_path"}), frozenset({"application_path"}), {"application_path": "applications"},
            ),
            OperationContract(
                "macos.files.trash", OperationKind.TRASH, ActionImpact.LOCAL, "filesystem",
                frozenset({"target_path"}),
            ),
            OperationContract(
                "macos.files.restore_from_trash", OperationKind.RESTORE, ActionImpact.LOCAL, "filesystem",
                frozenset({"trash_path", "restore_path"}),
            ),
            OperationContract(
                "macos.files.create_file", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem",
                frozenset({"target_path"}),
            ),
            OperationContract(
                "macos.files.create_text_file", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem",
                frozenset({"target_path", "payload_id", "payload_sha256", "payload_bytes"}),
            ),
            OperationContract(
                "macos.files.create_folder", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem",
                frozenset({"target_path"}),
            ),
            OperationContract(
                "macos.files.move", OperationKind.MODIFY, ActionImpact.LOCAL, "filesystem",
                frozenset({"source_path", "target_path"}),
            ),
            OperationContract(
                "macos.files.copy_file", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem",
                frozenset({"source_path", "target_path", "source_sha256", "source_bytes"}),
            ),
            OperationContract(
                "macos.files.copy_folder", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem",
                frozenset({
                    "source_path", "target_path", "source_manifest_sha256",
                    "source_item_count", "source_bytes",
                }),
            ),
            OperationContract(
                "macos.files.present_picker", OperationKind.OPEN, ActionImpact.PERSONAL_DATA,
                "filesystem", frozenset({"selection_kind", "allows_multiple", "maximum_results"}),
            ),
            OperationContract(
                "macos.files.replace_text", OperationKind.MODIFY, ActionImpact.LOCAL, "filesystem",
                frozenset({
                    "target_path", "recovery_path", "original_sha256", "original_bytes",
                    "payload_id", "payload_sha256", "payload_bytes",
                }),
            ),
            OperationContract(
                "macos.clipboard.read_text", OperationKind.MODIFY, ActionImpact.LOCAL, "clipboard",
                frozenset({"expected_change_count", "maximum_bytes"}),
            ),
            OperationContract(
                "macos.clipboard.write_text", OperationKind.MODIFY, ActionImpact.LOCAL, "clipboard",
                frozenset({
                    "expected_change_count", "payload_id", "payload_sha256", "payload_bytes",
                }),
            ),
            OperationContract(
                "macos.calendar.read_events", OperationKind.READ, ActionImpact.LOCAL,
                "calendar", frozenset({
                    "start_at", "end_at", "maximum_results", "expected_authorization_status",
                }),
            ),
            OperationContract(
                "macos.calendar.create_event", OperationKind.CREATE, ActionImpact.LOCAL,
                "calendar", frozenset({
                    "payload_id", "payload_sha256", "payload_bytes", "expected_authorization_status",
                }),
            ),
            OperationContract(
                "macos.calendar.update_event", OperationKind.MODIFY, ActionImpact.PERSONAL_DATA,
                "calendar", frozenset({
                    "event_id", "expected_last_modified", "payload_id", "payload_sha256",
                    "payload_bytes", "expected_authorization_status",
                }),
            ),
            OperationContract(
                "macos.calendar.delete_event", OperationKind.DELETE, ActionImpact.IRREVERSIBLE,
                "calendar", frozenset({
                    "event_id", "expected_last_modified", "expected_authorization_status",
                }),
            ),
            OperationContract(
                "macos.shortcuts.run", OperationKind.AUTOMATE, ActionImpact.EXTERNAL_SYSTEM,
                "developer_tools", frozenset({"shortcut_name"}),
            ),
            OperationContract(
                "macos.speech.preview_voice", OperationKind.SPEAK, ActionImpact.LOCAL,
                "speech_output", frozenset({"voice_name"}), frozenset({"engine_id", "model_id"}),
            ),
            OperationContract(
                "macos.speech.read_text", OperationKind.SPEAK, ActionImpact.LOCAL,
                "speech_output", frozenset({"voice_name", "text", "rate", "pitch", "volume"}),
                frozenset({"engine_id", "model_id"}),
            ),
            OperationContract(
                # This action opens macOS's own consent prompts only. It does not
                # start capture, receive audio or access a transcription, so it
                # must not claim personal-data handling before that capability
                # exists as a separate, stricter operation.
                "macos.speech.request_input_access", OperationKind.MODIFY, ActionImpact.LOCAL,
                "speech_input_permission", frozenset({"locale"}),
            ),
            OperationContract(
                # A short, explicit transcription attempt is separate from the
                # permission prompt.  Its transcript is returned only to the
                # caller and is deliberately excluded from the execution audit.
                "macos.speech.transcribe_once", OperationKind.MODIFY, ActionImpact.LOCAL,
                "speech_input", frozenset({"locale"}),
            ),
            OperationContract("windows.explorer.reveal", OperationKind.REVEAL, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("windows.application.open", OperationKind.OPEN, ActionImpact.LOCAL, "applications", frozenset({"application_path"})),
            OperationContract("windows.document.open", OperationKind.OPEN, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("linux.file_manager.reveal", OperationKind.REVEAL, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("linux.application.open", OperationKind.OPEN, ActionImpact.LOCAL, "applications", frozenset({"application_path"})),
            OperationContract("linux.document.open", OperationKind.OPEN, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract(
                "linux.window.minimize", OperationKind.WINDOW, ActionImpact.LOCAL, "window_management",
                frozenset({"owner_pid", "window_id", "x", "y", "width", "height", "observed_at"}),
            ),
            OperationContract(
                "linux.clipboard.write_text", OperationKind.MODIFY, ActionImpact.LOCAL, "clipboard",
                frozenset({"expected_change_count", "payload_id", "payload_sha256", "payload_bytes"}),
            ),
            OperationContract(
                "linux.notification.deliver", OperationKind.MODIFY, ActionImpact.LOCAL, "notifications",
                frozenset({"payload_id", "payload_sha256", "payload_bytes"}),
            ),
            OperationContract("linux.files.create_file", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("linux.files.create_text_file", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem", frozenset({"target_path", "payload_id", "payload_sha256", "payload_bytes"})),
            OperationContract("linux.files.create_folder", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem", frozenset({"target_path"})),
            OperationContract("linux.files.copy", OperationKind.CREATE, ActionImpact.LOCAL, "filesystem", frozenset({"source_path", "target_path", "source_manifest_sha256", "source_item_count", "source_bytes"})),
            OperationContract("linux.files.move", OperationKind.MODIFY, ActionImpact.LOCAL, "filesystem", frozenset({"source_path", "target_path", "source_manifest_sha256", "source_item_count", "source_bytes"})),
            OperationContract("linux.files.replace_text", OperationKind.MODIFY, ActionImpact.LOCAL, "filesystem", frozenset({"target_path", "recovery_path", "original_sha256", "original_bytes", "payload_id", "payload_sha256", "payload_bytes"})),
            OperationContract("linux.files.trash", OperationKind.TRASH, ActionImpact.LOCAL, "filesystem", frozenset({"target_path", "trash_path", "evidence_id", "source_manifest_sha256", "source_item_count", "source_bytes"})),
            OperationContract("linux.files.restore_from_trash", OperationKind.RESTORE, ActionImpact.LOCAL, "filesystem", frozenset({"trash_path", "restore_path", "evidence_id", "disposal_action_id", "source_manifest_sha256", "source_item_count", "source_bytes", "trashinfo_sha256"})),
            OperationContract(
                "windows.files.create_file", OperationKind.CREATE, ActionImpact.LOCAL,
                "filesystem", frozenset({"target_path"}),
            ),
            OperationContract(
                "windows.files.create_text_file", OperationKind.CREATE, ActionImpact.LOCAL,
                "filesystem", frozenset({
                    "target_path", "payload_id", "payload_sha256", "payload_bytes",
                }),
            ),
            OperationContract(
                "windows.files.create_folder", OperationKind.CREATE, ActionImpact.LOCAL,
                "filesystem", frozenset({"target_path"}),
            ),
            OperationContract(
                "windows.files.copy_file", OperationKind.CREATE, ActionImpact.LOCAL,
                "filesystem", frozenset({
                    "source_path", "target_path", "source_sha256", "source_bytes",
                }),
            ),
            OperationContract(
                "windows.files.move", OperationKind.MODIFY, ActionImpact.LOCAL,
                "filesystem", frozenset({"source_path", "target_path"}),
                frozenset({"source_sha256", "source_bytes"}),
            ),
            OperationContract(
                "windows.files.replace_text", OperationKind.MODIFY, ActionImpact.LOCAL,
                "filesystem", frozenset({
                    "target_path", "recovery_path", "original_sha256", "original_bytes",
                    "payload_id", "payload_sha256", "payload_bytes",
                }),
            ),
            OperationContract(
                "windows.files.recycle", OperationKind.TRASH, ActionImpact.LOCAL,
                "filesystem", frozenset({"target_path"}),
                frozenset({"target_sha256", "target_bytes"}),
            ),
            OperationContract(
                "windows.files.restore_from_recycle_bin", OperationKind.RESTORE,
                ActionImpact.LOCAL, "filesystem", frozenset({
                    "evidence_id", "original_path", "recycled_content_path",
                    "recycled_metadata_path",
                }),
            ),
            OperationContract(
                "windows.speech.read_text", OperationKind.SPEAK, ActionImpact.LOCAL,
                "speech_output", frozenset({"voice_name", "text", "rate", "pitch", "volume"}),
                frozenset({"engine_id", "model_id"}),
            ),
            OperationContract(
                "windows.speech.transcribe_once", OperationKind.MODIFY, ActionImpact.LOCAL,
                "speech_input", frozenset({"locale"}),
            ),
        )
