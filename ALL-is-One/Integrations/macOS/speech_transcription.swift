import AVFoundation
import Foundation
import Speech

let outputPath = CommandLine.arguments.dropFirst().first ?? ""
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

guard !outputPath.isEmpty,
      SFSpeechRecognizer.authorizationStatus() == .authorized,
      AVAudioApplication.shared.recordPermission == .granted,
      let recognizer = SFSpeechRecognizer(locale: Locale(identifier: "hu_HU")),
      recognizer.isAvailable else {
    finish(nil, "speech_input_not_authorized_or_available")
    fatalError("unreachable")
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
