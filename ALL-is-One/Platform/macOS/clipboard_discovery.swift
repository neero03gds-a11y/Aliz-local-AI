import AppKit
import Foundation

let pasteboard = NSPasteboard.general
let types = Set(pasteboard.types ?? [])
var categories = Set<String>()

if types.contains(.string) { categories.insert("text") }
if types.contains(.URL) { categories.insert("url") }
if types.contains(.fileURL) { categories.insert("file_url") }
if types.contains(.tiff) || types.contains(.png) { categories.insert("image") }
if types.contains(.rtf) || types.contains(.rtfd) || types.contains(.html) { categories.insert("rich_text") }

let recognized: Set<NSPasteboard.PasteboardType> = [.string, .URL, .fileURL, .tiff, .png, .rtf, .rtfd, .html]
if !types.subtracting(recognized).isEmpty { categories.insert("other") }

let formatter = ISO8601DateFormatter()
formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
let result: [String: Any] = [
    "status": "success",
    "observed_at": formatter.string(from: Date()),
    "change_count": pasteboard.changeCount,
    "categories": categories.sorted(),
    "has_content": !types.isEmpty,
    "reads_content": false,
    "source": "macOS.NSPasteboard.general.metadata",
]
let output = try! JSONSerialization.data(withJSONObject: result)
FileHandle.standardOutput.write(output)
