import AppKit
import Foundation

func emit(_ message: [String: Any]) {
    guard JSONSerialization.isValidJSONObject(message),
          let data = try? JSONSerialization.data(withJSONObject: message),
          let line = String(data: data, encoding: .utf8) else {
        return
    }
    FileHandle.standardOutput.write(Data((line + "\n").utf8))
}

func applicationPayload(_ application: NSRunningApplication) -> [String: Any] {
    var payload: [String: Any] = ["pid": application.processIdentifier]
    if let name = application.localizedName {
        payload["name"] = name
    }
    if let bundleIdentifier = application.bundleIdentifier {
        payload["bundle_identifier"] = bundleIdentifier
    }
    if let bundleURL = application.bundleURL {
        payload["bundle_path"] = bundleURL.path
    }
    return payload
}

let workspace = NSWorkspace.shared
let notificationCenter = workspace.notificationCenter

notificationCenter.addObserver(
    forName: NSWorkspace.didLaunchApplicationNotification,
    object: workspace,
    queue: .main
) { notification in
    guard let application = notification.userInfo?[NSWorkspace.applicationUserInfoKey]
        as? NSRunningApplication else {
        return
    }
    emit(["kind": "application_launched", "application": applicationPayload(application)])
}

notificationCenter.addObserver(
    forName: NSWorkspace.didTerminateApplicationNotification,
    object: workspace,
    queue: .main
) { notification in
    guard let application = notification.userInfo?[NSWorkspace.applicationUserInfoKey]
        as? NSRunningApplication else {
        return
    }
    emit(["kind": "application_terminated", "application": applicationPayload(application)])
}

emit(["kind": "ready"])
RunLoop.main.run()
