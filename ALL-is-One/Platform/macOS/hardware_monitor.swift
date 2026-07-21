import AppKit
import Foundation
import IOKit.ps

func emit(_ message: [String: Any]) {
    guard JSONSerialization.isValidJSONObject(message),
          let data = try? JSONSerialization.data(withJSONObject: message),
          let line = String(data: data, encoding: .utf8) else {
        return
    }
    FileHandle.standardOutput.write(Data((line + "\n").utf8))
}

func thermalStateName(_ state: ProcessInfo.ThermalState) -> String {
    switch state {
    case .nominal:
        return "nominal"
    case .fair:
        return "fair"
    case .serious:
        return "serious"
    case .critical:
        return "critical"
    @unknown default:
        return "unknown"
    }
}

func powerSnapshot() -> [String: Any] {
    guard let info = IOPSCopyPowerSourcesInfo()?.takeRetainedValue(),
          let powerSources = IOPSCopyPowerSourcesList(info)?.takeRetainedValue() as? [CFTypeRef] else {
        return ["sources": [], "low_power_mode": ProcessInfo.processInfo.isLowPowerModeEnabled]
    }

    let sources: [[String: Any]] = powerSources.compactMap { source in
        guard let description = IOPSGetPowerSourceDescription(info, source)?
            .takeUnretainedValue() as? [String: Any] else {
            return nil
        }
        var payload: [String: Any] = [:]
        for (key, outputKey) in [
            kIOPSNameKey: "name",
            kIOPSPowerSourceStateKey: "state",
            kIOPSCurrentCapacityKey: "current_capacity",
            kIOPSMaxCapacityKey: "maximum_capacity",
            kIOPSIsChargingKey: "is_charging",
            kIOPSTimeToEmptyKey: "minutes_to_empty",
            kIOPSTimeToFullChargeKey: "minutes_to_full_charge"
        ] {
            if let value = description[key] {
                payload[outputKey] = value
            }
        }
        return payload
    }

    let providingSource = IOPSGetProvidingPowerSourceType(info)?.takeUnretainedValue() as String?
    return [
        "providing_power_source": providingSource as Any,
        "low_power_mode": ProcessInfo.processInfo.isLowPowerModeEnabled,
        "sources": sources
    ]
}

func emitPowerState() {
    emit(["kind": "power_state_changed", "power": powerSnapshot()])
}

func powerSourceChanged(_ context: UnsafeMutableRawPointer?) {
    emitPowerState()
}

let processInfo = ProcessInfo.processInfo
_ = processInfo.thermalState

NotificationCenter.default.addObserver(
    forName: ProcessInfo.thermalStateDidChangeNotification,
    object: processInfo,
    queue: .main
) { _ in
    emit([
        "kind": "thermal_state_changed",
        "thermal": ["state": thermalStateName(processInfo.thermalState)]
    ])
}

let workspace = NSWorkspace.shared
let workspaceNotifications = workspace.notificationCenter
workspaceNotifications.addObserver(
    forName: NSWorkspace.willSleepNotification,
    object: workspace,
    queue: .main
) { _ in
    emit(["kind": "system_will_sleep"])
}
workspaceNotifications.addObserver(
    forName: NSWorkspace.didWakeNotification,
    object: workspace,
    queue: .main
) { _ in
    emit(["kind": "system_did_wake"])
}

if let powerSource = IOPSNotificationCreateRunLoopSource(powerSourceChanged, nil)?.takeRetainedValue() {
    CFRunLoopAddSource(CFRunLoopGetMain(), powerSource, .defaultMode)
}

emit(["kind": "ready"])
emitPowerState()
emit([
    "kind": "thermal_state_changed",
    "thermal": ["state": thermalStateName(processInfo.thermalState)]
])
RunLoop.main.run()
