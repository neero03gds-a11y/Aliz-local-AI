from Core.operation_contract import OperationContractCatalog


def test_macos_windows_and_linux_have_equivalent_open_reveal_contract_families() -> None:
    actions = {contract.action for contract in OperationContractCatalog().all()}
    assert {"macos.finder.reveal", "macos.application.open", "macos.document.open"} <= actions
    assert {"windows.explorer.reveal", "windows.application.open", "windows.document.open"} <= actions
    assert {"linux.file_manager.reveal", "linux.application.open", "linux.document.open"} <= actions
    assert {"linux.window.minimize", "linux.clipboard.write_text", "linux.notification.deliver"} <= actions
