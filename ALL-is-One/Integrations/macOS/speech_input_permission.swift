import AVFoundation
import Foundation
import Speech

let group = DispatchGroup()
if AVCaptureDevice.authorizationStatus(for: .audio) == .notDetermined {
    group.enter()
    AVCaptureDevice.requestAccess(for: .audio) { _ in group.leave() }
}
if SFSpeechRecognizer.authorizationStatus() == .notDetermined {
    group.enter()
    SFSpeechRecognizer.requestAuthorization { _ in group.leave() }
}
group.wait()
