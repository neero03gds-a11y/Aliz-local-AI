import AVFoundation
import AppKit
import Foundation
import Speech

let arguments = Array(CommandLine.arguments.dropFirst())
let mode = arguments.first ?? "request-permission"

func requestPermission() {
    let group = DispatchGroup()
    var requested = false
    if AVCaptureDevice.authorizationStatus(for: .audio) == .notDetermined {
        requested = true
        group.enter()
        AVCaptureDevice.requestAccess(for: .audio) { _ in group.leave() }
    }
    if SFSpeechRecognizer.authorizationStatus() == .notDetermined {
        requested = true
        group.enter()
        SFSpeechRecognizer.requestAuthorization { _ in group.leave() }
    }
    guard requested else { return }
    group.notify(queue: .main) {
        CFRunLoopStop(CFRunLoopGetMain())
    }
    RunLoop.main.run(until: Date().addingTimeInterval(60))
}

func writeAuthorizationStatus(outputPath: String) {
    let microphone: String
    switch AVAudioApplication.shared.recordPermission {
    case .granted: microphone = "authorized"
    case .denied: microphone = "denied"
    case .undetermined: microphone = "not_determined"
    @unknown default: microphone = "unknown"
    }
    let recognition: String
    switch SFSpeechRecognizer.authorizationStatus() {
    case .authorized: recognition = "authorized"
    case .denied: recognition = "denied"
    case .restricted: recognition = "restricted"
    case .notDetermined: recognition = "not_determined"
    @unknown default: recognition = "unknown"
    }
    let payload = ["microphone": microphone, "speech_recognition": recognition]
    if let data = try? JSONSerialization.data(withJSONObject: payload) {
        try? data.write(to: URL(fileURLWithPath: outputPath), options: .atomic)
    }
}

func transcribe(outputPath: String, localeIdentifier: String) {
    let outputURL = URL(fileURLWithPath: outputPath)
    var completed = false
    var engine: AVAudioEngine?
    var request: SFSpeechAudioBufferRecognitionRequest?

    func finish(_ transcript: String?, _ reason: String?) {
        guard !completed else { return }
        completed = true
        request?.endAudio()
        engine?.inputNode.removeTap(onBus: 0)
        engine?.stop()
        let payload: [String: String] = transcript.map { ["status": "success", "transcript": $0] }
            ?? ["status": "failed", "reason": reason ?? "no_transcript"]
        if let data = try? JSONSerialization.data(withJSONObject: payload) {
            try? data.write(to: outputURL, options: .atomic)
        }
        exit(0)
    }

    guard SFSpeechRecognizer.authorizationStatus() == .authorized,
          AVAudioApplication.shared.recordPermission == .granted,
          let recognizer = SFSpeechRecognizer(locale: Locale(identifier: localeIdentifier)),
          recognizer.isAvailable else {
        finish(nil, "speech_input_not_authorized_or_available")
        return
    }

    let audioEngine = AVAudioEngine()
    let recognitionRequest = SFSpeechAudioBufferRecognitionRequest()
    recognitionRequest.shouldReportPartialResults = false
    engine = audioEngine
    request = recognitionRequest

    let node = audioEngine.inputNode
    let format = node.outputFormat(forBus: 0)
    node.installTap(onBus: 0, bufferSize: 1024, format: format) { buffer, _ in
        recognitionRequest.append(buffer)
    }
    recognizer.recognitionTask(with: recognitionRequest) { result, error in
        if let result, result.isFinal {
            finish(result.bestTranscription.formattedString, nil)
        } else if let error {
            finish(nil, error.localizedDescription)
        }
    }

    do {
        audioEngine.prepare()
        try audioEngine.start()
        DispatchQueue.main.asyncAfter(deadline: .now() + 12) {
            finish(nil, "speech_timeout")
        }
        RunLoop.main.run()
    } catch {
        finish(nil, error.localizedDescription)
    }
}

switch mode {
case "request-permission":
    _ = NSApplication.shared
    NSApplication.shared.setActivationPolicy(.accessory)
    NSApplication.shared.activate(ignoringOtherApps: true)
    requestPermission()
case "transcribe":
    guard arguments.count >= 3 else { exit(2) }
    transcribe(outputPath: arguments[1], localeIdentifier: arguments[2])
case "status":
    guard arguments.count >= 2 else { exit(2) }
    writeAuthorizationStatus(outputPath: arguments[1])
default:
    exit(2)
}
