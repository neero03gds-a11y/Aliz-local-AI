import EventKit
import Foundation

func write(_ value: [String: Any]) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: value)
    FileHandle.standardOutput.write(data)
    exit(0)
}

func authorizationName(_ status: EKAuthorizationStatus) -> String {
    if #available(macOS 14.0, *) {
        switch status {
        case .fullAccess: return "full_access"
        case .authorized: return "authorized"
        case .writeOnly: return "write_only"
        case .notDetermined: return "not_determined"
        case .restricted: return "restricted"
        case .denied: return "denied"
        @unknown default: return "unknown"
        }
    }
    switch status {
    case .authorized: return "authorized"
    case .notDetermined: return "not_determined"
    case .restricted: return "restricted"
    case .denied: return "denied"
    default: return "unknown"
    }
}

guard CommandLine.arguments.count == 5 else {
    write(["status": "failed", "reason": "invalid_arguments", "prompt_started": false])
}
let operation = CommandLine.arguments[1]
let expectedAuthorization = CommandLine.arguments[2]
let eventID = CommandLine.arguments[3]
let expectedLastModified = CommandLine.arguments[4]
guard operation == "update" || operation == "delete",
      !eventID.isEmpty, !expectedLastModified.isEmpty else {
    write(["status": "failed", "reason": "invalid_arguments", "prompt_started": false])
}

let currentAuthorization = authorizationName(EKEventStore.authorizationStatus(for: .event))
guard currentAuthorization == expectedAuthorization,
      currentAuthorization == "authorized" || currentAuthorization == "full_access" else {
    write(["status": "failed", "reason": "calendar_authorization_changed", "prompt_started": false])
}

let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
let store = EKEventStore()
guard let event = store.event(withIdentifier: eventID),
      let currentLastModified = event.lastModifiedDate else {
    write(["status": "failed", "reason": "calendar_event_unavailable", "prompt_started": false])
}
guard formatter.string(from: currentLastModified) == expectedLastModified else {
    write(["status": "failed", "reason": "calendar_event_changed", "prompt_started": false])
}

if operation == "delete" {
    do {
        try store.remove(event, span: .thisEvent, commit: true)
        write(["status": "success", "event_id": eventID, "prompt_started": false])
    } catch {
        write(["status": "failed", "reason": "calendar_delete_failed", "prompt_started": false])
    }
}

guard let object = try? JSONSerialization.jsonObject(
          with: FileHandle.standardInput.readDataToEndOfFile()
      ),
      let eventData = object as? [String: Any],
      let title = eventData["title"] as? String,
      let startText = eventData["start_at"] as? String,
      let endText = eventData["end_at"] as? String,
      let start = ISO8601DateFormatter().date(from: startText),
      let end = ISO8601DateFormatter().date(from: endText) else {
    write(["status": "failed", "reason": "invalid_event_payload", "prompt_started": false])
}

event.title = title
event.startDate = start
event.endDate = end
event.isAllDay = eventData["all_day"] as? Bool ?? false
event.notes = eventData["notes"] as? String
event.location = eventData["location"] as? String
if let calendarID = eventData["calendar_id"] as? String, !calendarID.isEmpty {
    guard let calendar = store.calendar(withIdentifier: calendarID) else {
        write(["status": "failed", "reason": "calendar_target_unavailable", "prompt_started": false])
    }
    event.calendar = calendar
}

do {
    try store.save(event, span: .thisEvent, commit: true)
    guard let updatedLastModified = event.lastModifiedDate else {
        write(["status": "failed", "reason": "calendar_update_result_mismatch", "prompt_started": false])
    }
    write([
        "status": "success",
        "event_id": event.eventIdentifier ?? eventID,
        "last_modified": formatter.string(from: updatedLastModified),
        "prompt_started": false,
    ])
} catch {
    write(["status": "failed", "reason": "calendar_update_failed", "prompt_started": false])
}
