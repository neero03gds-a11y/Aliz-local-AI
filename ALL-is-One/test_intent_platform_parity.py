from Core.operation_contract import OperationContractCatalog


def test_macos_and_windows_have_equivalent_open_reveal_contract_families() -> None:
    actions = {contract.action for contract in OperationContractCatalog().all()}
    assert {"macos.finder.reveal", "macos.application.open", "macos.document.open"} <= actions
    assert {"windows.explorer.reveal", "windows.application.open", "windows.document.open"} <= actions
