import ApplicationServices
import Foundation

let options = [kAXTrustedCheckOptionPrompt.takeUnretainedValue() as String: false] as CFDictionary
let trusted = AXIsProcessTrustedWithOptions(options)
let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]

let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "framework_available": true,
    "process_trusted": trusted,
    "prompt_started": false,
    "source": "macOS.ApplicationServices.AXIsProcessTrustedWithOptions",
]

guard JSONSerialization.isValidJSONObject(result),
      let output = try? JSONSerialization.data(withJSONObject: result) else {
    exit(1)
}
FileHandle.standardOutput.write(output)
