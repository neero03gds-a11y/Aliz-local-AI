import EventKit
import Foundation

func write(_ value: [String: Any]) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: value)
    FileHandle.standardOutput.write(data)
    exit(0)
}

guard CommandLine.arguments.count == 2 else {
    write(["status": "failed", "reason": "invalid_arguments", "prompt_started": false])
}
let expected = CommandLine.arguments[1]
let authorization = EKEventStore.authorizationStatus(for: .event)
let current: String
if #available(macOS 14.0, *) {
    switch authorization {
    case .fullAccess: current = "full_access"
    case .authorized: current = "authorized"
    case .writeOnly: current = "write_only"
    case .notDetermined: current = "not_determined"
    case .restricted: current = "restricted"
    case .denied: current = "denied"
    @unknown default: current = "unknown"
    }
} else {
    switch authorization {
    case .authorized: current = "authorized"
    case .notDetermined: current = "not_determined"
    case .restricted: current = "restricted"
    case .denied: current = "denied"
    default: current = "unknown"
    }
}
guard current == expected, current == "authorized" || current == "full_access" || current == "write_only" else {
    write(["status": "failed", "reason": "calendar_authorization_changed", "prompt_started": false])
}
guard let object = try? JSONSerialization.jsonObject(with: FileHandle.standardInput.readDataToEndOfFile()),
      let eventData = object as? [String: Any],
      let title = eventData["title"] as? String,
      let startText = eventData["start_at"] as? String,
      let endText = eventData["end_at"] as? String,
      let start = ISO8601DateFormatter().date(from: startText),
      let end = ISO8601DateFormatter().date(from: endText) else {
    write(["status": "failed", "reason": "invalid_event_payload", "prompt_started": false])
}

let store = EKEventStore()
let event = EKEvent(eventStore: store)
event.title = title
event.startDate = start
event.endDate = end
event.isAllDay = eventData["all_day"] as? Bool ?? false
event.notes = eventData["notes"] as? String
event.location = eventData["location"] as? String
if let calendarID = eventData["calendar_id"] as? String, !calendarID.isEmpty {
    event.calendar = store.calendar(withIdentifier: calendarID)
} else {
    event.calendar = store.defaultCalendarForNewEvents
}
guard event.calendar != nil else {
    write(["status": "failed", "reason": "calendar_target_unavailable", "prompt_started": false])
}
do {
    try store.save(event, span: .thisEvent, commit: true)
    write(["status": "success", "event_id": event.eventIdentifier ?? "", "prompt_started": false])
} catch {
    write(["status": "failed", "reason": "calendar_save_failed", "prompt_started": false])
}
