import ApplicationServices
import Foundation

func fail(_ reason: String) -> Never {
    FileHandle.standardError.write(Data(reason.utf8))
    exit(1)
}

guard CommandLine.arguments.count == 8,
      let pid = pid_t(CommandLine.arguments[2]),
      let expectedX = Double(CommandLine.arguments[4]),
      let expectedY = Double(CommandLine.arguments[5]),
      let expectedWidth = Double(CommandLine.arguments[6]),
      let expectedHeight = Double(CommandLine.arguments[7]) else {
    fail("The exact window operation arguments are invalid.")
}

let operation = CommandLine.arguments[1]
guard operation == "minimize" || operation == "restore" else {
    fail("The requested window operation is not supported.")
}

let application = AXUIElementCreateApplication(pid)
var windowsValue: CFTypeRef?
guard AXUIElementCopyAttributeValue(application, kAXWindowsAttribute as CFString, &windowsValue) == .success,
      let windows = windowsValue as? [AXUIElement] else {
    fail("The approved application windows are not accessible.")
}

func closeEnough(_ first: Double, _ second: Double) -> Bool {
    abs(first - second) <= 2.0
}

for window in windows {
    var positionValue: CFTypeRef?
    var sizeValue: CFTypeRef?
    guard AXUIElementCopyAttributeValue(window, kAXPositionAttribute as CFString, &positionValue) == .success,
          AXUIElementCopyAttributeValue(window, kAXSizeAttribute as CFString, &sizeValue) == .success,
          let positionValue, let sizeValue,
          CFGetTypeID(positionValue) == AXValueGetTypeID(),
          CFGetTypeID(sizeValue) == AXValueGetTypeID() else { continue }
    let positionAX = unsafeBitCast(positionValue, to: AXValue.self)
    let sizeAX = unsafeBitCast(sizeValue, to: AXValue.self)
    var position = CGPoint.zero
    var size = CGSize.zero
    guard AXValueGetValue(positionAX, .cgPoint, &position),
          AXValueGetValue(sizeAX, .cgSize, &size),
          closeEnough(position.x, expectedX), closeEnough(position.y, expectedY),
          closeEnough(size.width, expectedWidth), closeEnough(size.height, expectedHeight) else { continue }

    let minimized: CFBoolean = operation == "minimize" ? kCFBooleanTrue : kCFBooleanFalse
    guard AXUIElementSetAttributeValue(window, kAXMinimizedAttribute as CFString, minimized) == .success else {
        fail("The approved window state could not be changed.")
    }
    exit(0)
}

fail("The approved window snapshot is stale or no longer matches.")
