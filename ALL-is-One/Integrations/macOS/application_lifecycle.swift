import AppKit
import Foundation

func fail(_ reason: String) -> Never {
    FileHandle.standardError.write(Data(reason.utf8))
    exit(1)
}

guard CommandLine.arguments.count == 3,
      let expectedPID = pid_t(CommandLine.arguments[1]) else {
    fail("The exact application quit arguments are invalid.")
}
let bundleIdentifier = CommandLine.arguments[2]
guard !bundleIdentifier.isEmpty else {
    fail("Application quit requires a bundle identifier.")
}

let matches = NSRunningApplication.runningApplications(withBundleIdentifier: bundleIdentifier)
guard let application = matches.first(where: { $0.processIdentifier == expectedPID }) else {
    fail("The approved application identity is stale or no longer running.")
}
guard application.terminate() else {
    fail("The application rejected the normal termination request.")
}
