import EventKit
import Foundation

func write(_ value: [String: Any]) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: value)
    FileHandle.standardOutput.write(data)
    exit(0)
}

guard CommandLine.arguments.count == 5,
      let start = ISO8601DateFormatter().date(from: CommandLine.arguments[1]),
      let end = ISO8601DateFormatter().date(from: CommandLine.arguments[2]),
      let maximum = Int(CommandLine.arguments[3]), maximum > 0, maximum <= 100 else {
    write(["status": "failed", "reason": "invalid_arguments", "prompt_started": false])
}

let expected = CommandLine.arguments[4]
let current: String
let authorization = EKEventStore.authorizationStatus(for: .event)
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
guard current == expected, current == "authorized" || current == "full_access" else {
    write(["status": "failed", "reason": "calendar_authorization_changed", "prompt_started": false])
}

let store = EKEventStore()
let predicate = store.predicateForEvents(withStart: start, end: end, calendars: nil)
let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
let events = store.events(matching: predicate).prefix(maximum).map { event -> [String: Any] in
    [
        "event_id": event.eventIdentifier ?? "",
        "title": event.title ?? "",
        "start_at": formatter.string(from: event.startDate),
        "end_at": formatter.string(from: event.endDate),
        "all_day": event.isAllDay,
        "calendar_title": event.calendar.title,
        "last_modified": event.lastModifiedDate.map { formatter.string(from: $0) } ?? "",
    ]
}
write(["status": "success", "events": Array(events), "prompt_started": false])
