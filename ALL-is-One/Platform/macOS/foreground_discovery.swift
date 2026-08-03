import AppKit
import CoreGraphics
import Foundation

func fail(_ reason: String) -> Never {
    let payload = ["status": "failed", "reason": reason]
    let data = try! JSONSerialization.data(withJSONObject: payload)
    FileHandle.standardOutput.write(data)
    exit(1)
}

guard let application = NSWorkspace.shared.frontmostApplication else {
    fail("No frontmost macOS application is available.")
}

var applicationPayload: [String: Any] = [
    "pid": application.processIdentifier,
    "name": application.localizedName ?? "Unknown application",
    "activation_policy": String(application.activationPolicy.rawValue),
]
if let bundleIdentifier = application.bundleIdentifier {
    applicationPayload["bundle_identifier"] = bundleIdentifier
}

var frontmostWindow: [String: Any]? = nil
let options: CGWindowListOption = [.optionOnScreenOnly, .excludeDesktopElements]
if let windows = CGWindowListCopyWindowInfo(options, kCGNullWindowID) as? [[String: Any]] {
    for window in windows {
        guard let ownerPID = window[kCGWindowOwnerPID as String] as? Int,
              ownerPID == Int(application.processIdentifier),
              let layer = window[kCGWindowLayer as String] as? Int,
              layer == 0,
              let windowID = window[kCGWindowNumber as String] as? Int,
              let boundsDictionary = window[kCGWindowBounds as String] as? [String: Any],
              let bounds = CGRect(dictionaryRepresentation: boundsDictionary as CFDictionary)
        else { continue }

        frontmostWindow = [
            "window_id": windowID,
            "owner_pid": ownerPID,
            "x": bounds.origin.x,
            "y": bounds.origin.y,
            "width": bounds.size.width,
            "height": bounds.size.height,
            "onscreen": (window[kCGWindowIsOnscreen as String] as? Bool) ?? true,
        ]
        break
    }
}

let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "application": applicationPayload,
    "frontmost_window": frontmostWindow as Any,
    "source": "macOS.NSWorkspace+CoreGraphics",
    "reads_window_content": false,
]

guard JSONSerialization.isValidJSONObject(result),
      let output = try? JSONSerialization.data(withJSONObject: result) else {
    fail("The foreground application fact could not be serialized.")
}
FileHandle.standardOutput.write(output)
