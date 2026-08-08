import Foundation
import ApplicationServices

func emit(_ kind: String) {
    let value: [String: String] = ["kind": kind]
    if let data = try? JSONSerialization.data(withJSONObject: value), let text = String(data: data, encoding: .utf8) {
        print(text); fflush(stdout)
    }
}

let center = DistributedNotificationCenter.default()
center.addObserver(forName: Notification.Name("com.apple.screenIsLocked"), object: nil, queue: .main) { _ in emit("locked") }
center.addObserver(forName: Notification.Name("com.apple.screenIsUnlocked"), object: nil, queue: .main) { _ in emit("unlocked") }
emit("ready")

// Notifications only describe changes that happen after this helper starts.
// Read the current console-session dictionary once so an already unlocked Mac
// does not remain in an indeterminate state until its next lock cycle.  No
// credential, biometric or user-content data is requested or emitted.
if let rawSession = CGSessionCopyCurrentDictionary() {
    let session = rawSession as NSDictionary
    let screenLocked = (session["CGSSessionScreenIsLocked"] as? NSNumber)?.boolValue ?? false
    let onConsole = (session["kCGSSessionOnConsoleKey"] as? NSNumber)?.boolValue ?? false
    let loginComplete = (session["kCGSessionLoginDoneKey"] as? NSNumber)?.boolValue ?? false

    if screenLocked {
        emit("locked")
    } else if onConsole && loginComplete {
        emit("unlocked")
    }
}
RunLoop.main.run()
