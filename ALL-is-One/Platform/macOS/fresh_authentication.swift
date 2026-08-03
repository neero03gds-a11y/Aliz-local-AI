import Foundation
import LocalAuthentication

func emit(_ value: [String: Any]) {
    let data = try! JSONSerialization.data(withJSONObject: value)
    print(String(data: data, encoding: .utf8)!)
}

guard CommandLine.arguments.count == 2 else {
    emit(["authenticated": false, "code": "invalid_request"])
    exit(2)
}

let context = LAContext()
context.localizedCancelTitle = "Mégse"
var availabilityError: NSError?
guard context.canEvaluatePolicy(.deviceOwnerAuthentication, error: &availabilityError) else {
    emit([
        "authenticated": false,
        "code": "policy_unavailable",
        "native_code": availabilityError?.code ?? 0,
    ])
    exit(3)
}

let semaphore = DispatchSemaphore(value: 0)
var response: [String: Any] = ["authenticated": false, "code": "authentication_failed"]
context.evaluatePolicy(.deviceOwnerAuthentication, localizedReason: CommandLine.arguments[1]) { success, error in
    if success {
        response = ["authenticated": true, "code": "success"]
    } else {
        let nativeError = error as NSError?
        response = [
            "authenticated": false,
            "code": "authentication_failed",
            "native_code": nativeError?.code ?? 0,
        ]
    }
    semaphore.signal()
}
_ = semaphore.wait(timeout: .now() + 120)
emit(response)
