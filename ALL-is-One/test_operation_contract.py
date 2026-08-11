from Core.operation_contract import OperationContractCatalog, OperationRequest


def test_operation_contract_selects_capability_from_declared_parameter_shape() -> None:
    catalog = OperationContractCatalog()

    default_contract, default_capability = catalog.resolve(
        OperationRequest("macos.document.open", "test", {"target_path": "/tmp/document.txt"})
    )
    app_contract, app_capability = catalog.resolve(
        OperationRequest(
            "macos.document.open", "test",
            {"target_path": "/tmp/document.txt", "application_path": "/Applications/Code.app"},
        )
    )

    assert default_contract is app_contract
    assert default_capability == "filesystem"
    assert app_capability == "applications"


def test_operation_contract_rejects_unregistered_actions_and_parameter_drift() -> None:
    catalog = OperationContractCatalog()

    try:
        catalog.resolve(OperationRequest("macos.shell.run", "test", {"command": "whoami"}))
    except ValueError as error:
        assert "not registered" in str(error)
    else:
        raise AssertionError("Expected an unregistered operation to be rejected.")

    try:
        catalog.resolve(OperationRequest("macos.finder.reveal", "test", {"target_path": "/tmp/x", "flags": "-R"}))
    except ValueError as error:
        assert "unsupported parameters" in str(error)
    else:
        raise AssertionError("Expected undeclared operation parameters to be rejected.")


def test_file_disposition_contracts_do_not_include_permanent_deletion() -> None:
    actions = {contract.action for contract in OperationContractCatalog().all()}

    assert "macos.files.trash" in actions
    assert "macos.files.restore_from_trash" in actions
    assert "macos.files.delete_permanently" not in actions


def test_empty_file_and_folder_creation_have_separate_bounded_contracts() -> None:
    catalog = OperationContractCatalog()

    for action in ("macos.files.create_file", "macos.files.create_folder"):
        contract, capability = catalog.resolve(
            OperationRequest(action, "test", {"target_path": "/Users/test/new-item"})
        )
        assert contract.kind.value == "create"
        assert capability == "filesystem"


def test_file_move_requires_exact_source_and_target_without_options() -> None:
    catalog = OperationContractCatalog()
    contract, capability = catalog.resolve(
        OperationRequest(
            "macos.files.move",
            "test",
            {"source_path": "/Users/test/a", "target_path": "/Users/test/b"},
        )
    )

    assert contract.kind.value == "modify"
    assert capability == "filesystem"


def test_file_copy_requires_exact_paths_and_reviewed_source_evidence() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.files.copy_file",
            "test",
            {
                "source_path": "/Users/test/a.bin",
                "target_path": "/Users/test/b.bin",
                "source_sha256": "0" * 64,
                "source_bytes": "12",
            },
        )
    )

    assert contract.kind.value == "create"
    assert capability == "filesystem"


def test_text_file_contract_carries_only_opaque_payload_evidence() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.files.create_text_file",
            "test",
            {
                "target_path": "/Users/test/note.txt",
                "payload_id": "payload-1",
                "payload_sha256": "0" * 64,
                "payload_bytes": "12",
            },
        )
    )

    assert contract.kind.value == "create"
    assert capability == "filesystem"
    assert "text" not in contract.required_parameters


def test_windows_creation_and_copy_contracts_match_the_shared_safety_shape() -> None:
    catalog = OperationContractCatalog()
    create, create_capability = catalog.resolve(
        OperationRequest(
            "windows.files.create_text_file",
            "test",
            {
                "target_path": "C:\\Users\\test\\note.txt",
                "payload_id": "payload-1",
                "payload_sha256": "0" * 64,
                "payload_bytes": "12",
            },
        )
    )
    copy, copy_capability = catalog.resolve(
        OperationRequest(
            "windows.files.copy_file",
            "test",
            {
                "source_path": "C:\\Users\\test\\a.bin",
                "target_path": "C:\\Users\\test\\b.bin",
                "source_sha256": "1" * 64,
                "source_bytes": "7",
            },
        )
    )

    assert create.kind.value == "create" and create_capability == "filesystem"
    assert copy.kind.value == "create" and copy_capability == "filesystem"
    assert "text" not in create.required_parameters


def test_windows_move_and_recoverable_edit_contracts_match_shared_shapes() -> None:
    catalog = OperationContractCatalog()
    move, move_capability = catalog.resolve(OperationRequest("windows.files.move", "test", {
        "source_path": "C:\\Users\\test\\a.txt", "target_path": "C:\\Users\\test\\b.txt",
        "source_sha256": "1" * 64, "source_bytes": "7",
    }))
    edit, edit_capability = catalog.resolve(OperationRequest("windows.files.replace_text", "test", {
        "target_path": "C:\\Users\\test\\note.txt",
        "recovery_path": "C:\\Users\\test\\recovery\\note.txt",
        "original_sha256": "1" * 64, "original_bytes": "3", "payload_id": "payload-1",
        "payload_sha256": "2" * 64, "payload_bytes": "4",
    }))
    assert move.kind.value == "modify" and move_capability == "filesystem"
    assert edit.kind.value == "modify" and edit_capability == "filesystem"
    assert "text" not in edit.required_parameters


def test_text_replacement_contract_requires_recovery_and_version_evidence() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.files.replace_text",
            "test",
            {
                "target_path": "/Users/test/note.txt",
                "recovery_path": "/Users/test/.all-is-one/recovery/file-edits/1-note.txt",
                "original_sha256": "1" * 64,
                "original_bytes": "3",
                "payload_id": "payload-1",
                "payload_sha256": "2" * 64,
                "payload_bytes": "4",
            },
        )
    )

    assert contract.kind.value == "modify"
    assert capability == "filesystem"
    assert "text" not in contract.required_parameters


def test_clipboard_write_contract_carries_only_opaque_payload_evidence() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.clipboard.write_text",
            "test",
            {
                "expected_change_count": "7",
                "payload_id": "payload-1",
                "payload_sha256": "3" * 64,
                "payload_bytes": "5",
            },
        )
    )

    assert contract.kind.value == "modify"
    assert capability == "clipboard"
    assert "text" not in contract.required_parameters


def test_folder_copy_contract_uses_summary_evidence_not_tree_paths() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.files.copy_folder",
            "test",
            {
                "source_path": "/Users/test/source",
                "target_path": "/Users/test/target",
                "source_manifest_sha256": "4" * 64,
                "source_item_count": "3",
                "source_bytes": "12",
            },
        )
    )

    assert contract.kind.value == "create"
    assert capability == "filesystem"
    assert "manifest_entries" not in contract.required_parameters


def test_native_picker_contract_declares_personal_data_without_a_selected_path() -> None:
    contract, capability = OperationContractCatalog().resolve(
        OperationRequest(
            "macos.files.present_picker",
            "test",
            {
                "selection_kind": "file",
                "allows_multiple": "false",
                "maximum_results": "1",
            },
        )
    )

    assert contract.kind.value == "open"
    assert contract.impact.value == "personal_data"
    assert capability == "filesystem"
    assert "selected_path" not in contract.required_parameters
