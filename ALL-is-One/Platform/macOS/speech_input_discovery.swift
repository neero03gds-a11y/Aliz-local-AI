import AVFoundation
import Foundation
import Speech

func authorizationName(_ status: AVAuthorizationStatus) -> String {
    switch status {
    case .authorized: return "authorized"
    case .denied: return "denied"
    case .restricted: return "restricted"
    case .notDetermined: return "not_determined"
    @unknown default: return "unknown"
    }
}

func authorizationName(_ status: SFSpeechRecognizerAuthorizationStatus) -> String {
    switch status {
    case .authorized: return "authorized"
    case .denied: return "denied"
    case .restricted: return "restricted"
    case .notDetermined: return "not_determined"
    @unknown default: return "unknown"
    }
}

let locales = SFSpeechRecognizer.supportedLocales()
    .map { $0.identifier.replacingOccurrences(of: "-", with: "_") }
    .sorted()
let facts: [String: Any] = [
    "microphone_authorization": authorizationName(AVCaptureDevice.authorizationStatus(for: .audio)),
    "speech_recognition_authorization": authorizationName(SFSpeechRecognizer.authorizationStatus()),
    "supported_locales": locales,
]
let data = try JSONSerialization.data(withJSONObject: facts, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
