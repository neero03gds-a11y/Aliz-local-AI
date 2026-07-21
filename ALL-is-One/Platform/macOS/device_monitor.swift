import AVFoundation
import Foundation

func emit(_ message: [String: Any]) {
    guard JSONSerialization.isValidJSONObject(message),
          let data = try? JSONSerialization.data(withJSONObject: message),
          let line = String(data: data, encoding: .utf8) else {
        return
    }
    FileHandle.standardOutput.write(Data((line + "\n").utf8))
}

func devicePayload(_ device: AVCaptureDevice) -> [String: Any] {
    var payload: [String: Any] = [
        "id": device.uniqueID,
        "name": device.localizedName,
        "media_type": mediaTypeName(device),
        "device_type": device.deviceType.rawValue,
        "is_connected": device.isConnected
    ]
    switch device.position {
    case .front:
        payload["position"] = "front"
    case .back:
        payload["position"] = "back"
    case .unspecified:
        payload["position"] = "unspecified"
    @unknown default:
        payload["position"] = "unknown"
    }
    return payload
}

func mediaTypeName(_ device: AVCaptureDevice) -> String {
    if device.hasMediaType(.video) {
        return "video"
    }
    if device.hasMediaType(.audio) {
        return "audio"
    }
    return "unknown"
}

func authorizationName(_ status: AVAuthorizationStatus) -> String {
    switch status {
    case .authorized:
        return "authorized"
    case .denied:
        return "denied"
    case .restricted:
        return "restricted"
    case .notDetermined:
        return "not_determined"
    @unknown default:
        return "unknown"
    }
}

let notificationCenter = NotificationCenter.default
notificationCenter.addObserver(
    forName: AVCaptureDevice.wasConnectedNotification,
    object: nil,
    queue: .main
) { notification in
    guard let device = notification.object as? AVCaptureDevice else {
        return
    }
    emit(["kind": "device_connected", "device": devicePayload(device)])
}

notificationCenter.addObserver(
    forName: AVCaptureDevice.wasDisconnectedNotification,
    object: nil,
    queue: .main
) { notification in
    guard let device = notification.object as? AVCaptureDevice else {
        return
    }
    emit(["kind": "device_disconnected", "device": devicePayload(device)])
}

let devices = [
    AVCaptureDevice.default(for: .video),
    AVCaptureDevice.default(for: .audio)
].compactMap { $0 }

func emitInitialState() {
    emit(["kind": "ready"])
    emit([
        "kind": "device_access_status",
        "access": [
            "camera": authorizationName(AVCaptureDevice.authorizationStatus(for: .video)),
            "microphone": authorizationName(AVCaptureDevice.authorizationStatus(for: .audio))
        ]
    ])
    for device in devices {
        emit(["kind": "device_available", "device": devicePayload(device)])
    }
}

if ProcessInfo.processInfo.environment["ALL_IS_ONE_REQUEST_DEVICE_ACCESS"] == "1" {
    let group = DispatchGroup()
    for mediaType in [AVMediaType.video, AVMediaType.audio] {
        if AVCaptureDevice.authorizationStatus(for: mediaType) == .notDetermined {
            group.enter()
            AVCaptureDevice.requestAccess(for: mediaType) { _ in
                group.leave()
            }
        }
    }
    group.notify(queue: .main) {
        emitInitialState()
    }
} else {
    emitInitialState()
}
RunLoop.main.run()
