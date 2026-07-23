import Foundation
import Security

func respond(_ response: [String: Any]) {
    let data = try! JSONSerialization.data(withJSONObject: response)
    FileHandle.standardOutput.write(data)
}

func fail(_ status: OSStatus) {
    let message = SecCopyErrorMessageString(status, nil) as String? ?? "Keychain error \(status)"
    respond(["ok": false, "error": message])
}

let input = FileHandle.standardInput.readDataToEndOfFile()
guard let request = try? JSONSerialization.jsonObject(with: input) as? [String: String],
      let operation = request["operation"],
      let service = request["service"],
      let account = request["account"] else {
    respond(["ok": false, "error": "Invalid Keychain request"])
    exit(2)
}

let query: [String: Any] = [
    kSecClass as String: kSecClassGenericPassword,
    kSecAttrService as String: service,
    kSecAttrAccount as String: account,
]

switch operation {
case "get":
    var lookup = query
    lookup[kSecReturnData as String] = true
    lookup[kSecMatchLimit as String] = kSecMatchLimitOne
    var result: CFTypeRef?
    let status = SecItemCopyMatching(lookup as CFDictionary, &result)
    if status == errSecItemNotFound {
        respond(["ok": true, "found": false])
    } else if status == errSecSuccess, let data = result as? Data {
        respond(["ok": true, "found": true, "value": data.base64EncodedString()])
    } else {
        fail(status)
    }
case "set":
    guard let encoded = request["value"], let data = Data(base64Encoded: encoded) else {
        respond(["ok": false, "error": "Invalid Keychain value"])
        exit(2)
    }
    let update = SecItemUpdate(query as CFDictionary, [kSecValueData as String: data] as CFDictionary)
    if update == errSecItemNotFound {
        var insert = query
        insert[kSecValueData as String] = data
        let add = SecItemAdd(insert as CFDictionary, nil)
        if add == errSecSuccess { respond(["ok": true]) } else { fail(add) }
    } else if update == errSecSuccess {
        respond(["ok": true])
    } else {
        fail(update)
    }
case "delete":
    let status = SecItemDelete(query as CFDictionary)
    if status == errSecSuccess || status == errSecItemNotFound {
        respond(["ok": true])
    } else {
        fail(status)
    }
default:
    respond(["ok": false, "error": "Unknown Keychain operation"])
    exit(2)
}
