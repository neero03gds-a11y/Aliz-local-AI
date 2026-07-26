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
