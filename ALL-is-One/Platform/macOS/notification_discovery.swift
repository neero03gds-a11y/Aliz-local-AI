import Foundation
import UserNotifications

func write(_ result: [String: Any]) -> Never {
    let output = try! JSONSerialization.data(withJSONObject: result)
    FileHandle.standardOutput.write(output)
    exit(0)
}

let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]

guard let bundleIdentifier = Bundle.main.bundleIdentifier, !bundleIdentifier.isEmpty else {
    write([
        "status": "success",
        "observed_at": formatter.string(from: Date()),
        "framework_available": true,
        "host_app_bundle_available": false,
        "authorization_status": "unknown",
        "prompt_started": false,
        "source": "macOS.UserNotifications.host_bundle_required",
    ])
}

final class SettingsBox: @unchecked Sendable {
    private let lock = NSLock()
    private var value: UNNotificationSettings?

    func store(_ settings: UNNotificationSettings) {
        lock.lock()
        value = settings
        lock.unlock()
    }

    func load() -> UNNotificationSettings? {
        lock.lock()
        defer { lock.unlock() }
        return value
    }
}

let box = SettingsBox()
UNUserNotificationCenter.current().getNotificationSettings { settings in
    box.store(settings)
}
let deadline = Date().addingTimeInterval(5)
while box.load() == nil && Date() < deadline {
    RunLoop.current.run(until: Date().addingTimeInterval(0.05))
}

guard let settings = box.load() else {
    FileHandle.standardError.write(Data("Notification settings query timed out.".utf8))
    exit(1)
}

let status: String
switch settings.authorizationStatus {
case .notDetermined: status = "not_determined"
case .denied: status = "denied"
case .authorized: status = "authorized"
case .provisional: status = "provisional"
case .ephemeral: status = "ephemeral"
@unknown default: status = "unknown"
}

let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "framework_available": true,
    "host_app_bundle_available": true,
    "authorization_status": status,
    "prompt_started": false,
    "source": "macOS.UserNotifications.getNotificationSettings",
]
write(result)
