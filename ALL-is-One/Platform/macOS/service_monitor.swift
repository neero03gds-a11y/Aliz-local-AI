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

func isSupportedService(_ application: NSRunningApplication) -> Bool {
    application.bundleIdentifier == "com.ollama.Ollama"
}

func servicePayload(_ application: NSRunningApplication) -> [String: Any] {
    var payload: [String: Any] = ["name": "Ollama", "pid": application.processIdentifier]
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
        as? NSRunningApplication,
        isSupportedService(application) else {
        return
    }
    emit(["kind": "service_application_launched", "service": servicePayload(application)])
}

notificationCenter.addObserver(
    forName: NSWorkspace.didTerminateApplicationNotification,
    object: workspace,
    queue: .main
) { notification in
    guard let application = notification.userInfo?[NSWorkspace.applicationUserInfoKey]
        as? NSRunningApplication,
        isSupportedService(application) else {
        return
    }
    emit(["kind": "service_application_terminated", "service": servicePayload(application)])
}

emit(["kind": "ready"])
RunLoop.main.run()
