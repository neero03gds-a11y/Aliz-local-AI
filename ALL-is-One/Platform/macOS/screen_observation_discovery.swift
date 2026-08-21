import CoreGraphics
import Foundation

// CGPreflightScreenCaptureAccess only reads the current TCC decision.  The
// prompting CGRequestScreenCaptureAccess API is deliberately not called.
let authorized = CGPreflightScreenCaptureAccess()
let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]

let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "framework_available": true,
    "screen_recording_authorized": authorized,
    "reads_content": false,
    "prompt_started": false,
    "source": "macOS.CoreGraphics.CGPreflightScreenCaptureAccess",
]

guard JSONSerialization.isValidJSONObject(result),
      let output = try? JSONSerialization.data(withJSONObject: result) else {
    exit(1)
}
FileHandle.standardOutput.write(output)
