import AppKit
import Contacts
import EventKit
import Foundation

func eventAuthorization(_ entityType: EKEntityType) -> String {
    let status = EKEventStore.authorizationStatus(for: entityType)
    if #available(macOS 14.0, *) {
        switch status {
        case .notDetermined: return "not_determined"
        case .restricted: return "restricted"
        case .denied: return "denied"
        case .fullAccess: return "full_access"
        case .writeOnly: return "write_only"
        case .authorized: return "authorized"
        @unknown default: return "unknown"
        }
    }
    switch status {
    case .notDetermined: return "not_determined"
    case .restricted: return "restricted"
    case .denied: return "denied"
    case .authorized: return "authorized"
    default: return "unknown"
    }
}

func contactsAuthorization() -> String {
    switch CNContactStore.authorizationStatus(for: .contacts) {
    case .notDetermined: return "not_determined"
    case .restricted: return "restricted"
    case .denied: return "denied"
    case .authorized: return "authorized"
    case .limited: return "restricted"
    @unknown default: return "unknown"
    }
}

func applicationAvailable(_ bundleIdentifier: String, _ systemPath: String) -> Bool {
    NSWorkspace.shared.urlForApplication(withBundleIdentifier: bundleIdentifier) != nil
        || FileManager.default.fileExists(atPath: systemPath)
}

let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
let services: [[String: Any]] = [
    ["service_id": "calendar", "framework_available": true,
     "application_available": applicationAvailable("com.apple.iCal", "/System/Applications/Calendar.app"),
     "authorization_status": eventAuthorization(.event)],
    ["service_id": "reminders", "framework_available": true,
     "application_available": applicationAvailable("com.apple.reminders", "/System/Applications/Reminders.app"),
     "authorization_status": eventAuthorization(.reminder)],
    ["service_id": "contacts", "framework_available": true,
     "application_available": applicationAvailable("com.apple.AddressBook", "/System/Applications/Contacts.app"),
     "authorization_status": contactsAuthorization()],
    ["service_id": "mail", "framework_available": false,
     "application_available": applicationAvailable("com.apple.mail", "/System/Applications/Mail.app"),
     "authorization_status": "not_applicable"],
]
let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "services": services,
    "reads_content": false,
    "prompt_started": false,
    "source": "macOS.EventKit.Contacts.NSWorkspace.authorizationStatus",
]
let output = try! JSONSerialization.data(withJSONObject: result)
FileHandle.standardOutput.write(output)
