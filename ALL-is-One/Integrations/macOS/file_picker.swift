import AppKit
import Foundation

func finish(_ result: [String: Any], code: Int32 = 0) -> Never {
    let data = try! JSONSerialization.data(withJSONObject: result)
    FileHandle.standardOutput.write(data)
    exit(code)
}

guard CommandLine.arguments.count == 4,
      ["file", "folder", "either"].contains(CommandLine.arguments[1]),
      ["true", "false"].contains(CommandLine.arguments[2]),
      let maximum = Int(CommandLine.arguments[3]), maximum > 0, maximum <= 20 else {
    finish(["status": "failed", "reason": "invalid_picker_contract"], code: 1)
}

let kind = CommandLine.arguments[1]
let allowsMultiple = CommandLine.arguments[2] == "true"
guard allowsMultiple || maximum == 1 else {
    finish(["status": "failed", "reason": "invalid_picker_contract"], code: 1)
}

let application = NSApplication.shared
application.setActivationPolicy(.accessory)
application.activate(ignoringOtherApps: true)

let panel = NSOpenPanel()
panel.canChooseFiles = kind == "file" || kind == "either"
panel.canChooseDirectories = kind == "folder" || kind == "either"
panel.allowsMultipleSelection = allowsMultiple
panel.resolvesAliases = false
panel.prompt = "Kiválasztás"

guard panel.runModal() == .OK else {
    finish(["status": "cancelled"])
}
let paths = Array(panel.urls.prefix(maximum)).map(\.path)
guard !paths.isEmpty else {
    finish(["status": "failed", "reason": "empty_selection"], code: 1)
}
finish(["status": "success", "paths": paths])
