import AppKit
import Foundation

func finish(_ result: [String: Any], code: Int32 = 0) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: result)
    FileHandle.standardOutput.write(data)
    exit(code)
}

guard CommandLine.arguments.count == 3,
      let expectedChangeCount = Int(CommandLine.arguments[1]), expectedChangeCount >= 0,
      let maximumBytes = Int(CommandLine.arguments[2]), maximumBytes > 0, maximumBytes <= 65_536 else {
    finish(["status": "failed", "reason": "invalid_read_contract"], code: 1)
}

let pasteboard = NSPasteboard.general
guard pasteboard.changeCount == expectedChangeCount else {
    finish(["status": "failed", "reason": "clipboard_changed"])
}
guard let text = pasteboard.string(forType: .string) else {
    finish(["status": "failed", "reason": "text_unavailable"])
}
guard pasteboard.changeCount == expectedChangeCount else {
    finish(["status": "failed", "reason": "clipboard_changed"])
}
let bytes = text.lengthOfBytes(using: .utf8)
guard bytes <= maximumBytes else {
    finish(["status": "failed", "reason": "payload_too_large"])
}
finish([
    "status": "success",
    "text": text,
    "bytes": bytes,
    "change_count": expectedChangeCount,
])
