import AppKit
import Foundation

func finish(_ result: [String: Any], code: Int32 = 0) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: result)
    FileHandle.standardOutput.write(data)
    exit(code)
}

guard CommandLine.arguments.count == 3,
      let expectedChangeCount = Int(CommandLine.arguments[1]), expectedChangeCount >= 0,
      let expectedBytes = Int(CommandLine.arguments[2]), expectedBytes >= 0, expectedBytes <= 65_536 else {
    finish(["status": "failed", "reason": "invalid_write_contract"], code: 1)
}

let payload = FileHandle.standardInput.readDataToEndOfFile()
guard payload.count == expectedBytes, payload.count <= 65_536,
      let text = String(data: payload, encoding: .utf8) else {
    finish(["status": "failed", "reason": "invalid_text_payload"], code: 1)
}

let pasteboard = NSPasteboard.general
guard pasteboard.changeCount == expectedChangeCount else {
    finish(["status": "failed", "reason": "clipboard_changed"])
}
pasteboard.clearContents()
guard pasteboard.setString(text, forType: .string) else {
    finish(["status": "failed", "reason": "clipboard_write_failed"], code: 1)
}
finish([
    "status": "success",
    "bytes": payload.count,
    "change_count": pasteboard.changeCount,
])
