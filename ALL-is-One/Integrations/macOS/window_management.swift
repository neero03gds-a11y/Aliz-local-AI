import ApplicationServices
import Foundation

func fail(_ reason: String) -> Never {
    FileHandle.standardError.write(Data(reason.utf8))
    exit(1)
}

guard CommandLine.arguments.count == 8 || CommandLine.arguments.count == 12,
      let pid = pid_t(CommandLine.arguments[2]),
      let expectedX = Double(CommandLine.arguments[4]),
      let expectedY = Double(CommandLine.arguments[5]),
      let expectedWidth = Double(CommandLine.arguments[6]),
      let expectedHeight = Double(CommandLine.arguments[7]) else {
    fail("The exact window operation arguments are invalid.")
}

let operation = CommandLine.arguments[1]
let supportedOperations = ["minimize", "restore", "set_bounds", "enter_fullscreen", "exit_fullscreen"]
guard supportedOperations.contains(operation) else {
    fail("The requested window operation is not supported.")
}
if operation == "set_bounds" && CommandLine.arguments.count != 12 {
    fail("Window bounds require one exact target rectangle.")
}
if operation != "set_bounds" && CommandLine.arguments.count != 8 {
    fail("This window operation does not accept target bounds.")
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

    if operation == "minimize" || operation == "restore" {
        let minimized: CFBoolean = operation == "minimize" ? kCFBooleanTrue : kCFBooleanFalse
        guard AXUIElementSetAttributeValue(window, kAXMinimizedAttribute as CFString, minimized) == .success else {
            fail("The approved window minimized state could not be changed.")
        }
    } else if operation == "enter_fullscreen" || operation == "exit_fullscreen" {
        let fullscreen: CFBoolean = operation == "enter_fullscreen" ? kCFBooleanTrue : kCFBooleanFalse
        guard AXUIElementSetAttributeValue(window, "AXFullScreen" as CFString, fullscreen) == .success else {
            fail("The approved window fullscreen state could not be changed.")
        }
    } else {
        guard let targetX = Double(CommandLine.arguments[8]),
              let targetY = Double(CommandLine.arguments[9]),
              let targetWidth = Double(CommandLine.arguments[10]),
              let targetHeight = Double(CommandLine.arguments[11]),
              targetWidth > 0, targetHeight > 0 else {
            fail("The approved target window bounds are invalid.")
        }
        var targetPosition = CGPoint(x: targetX, y: targetY)
        var targetSize = CGSize(width: targetWidth, height: targetHeight)
        guard let targetPositionValue = AXValueCreate(.cgPoint, &targetPosition),
              let targetSizeValue = AXValueCreate(.cgSize, &targetSize),
              AXUIElementSetAttributeValue(window, kAXPositionAttribute as CFString, targetPositionValue) == .success,
              AXUIElementSetAttributeValue(window, kAXSizeAttribute as CFString, targetSizeValue) == .success else {
            fail("The approved window bounds could not be changed.")
        }
    }
    exit(0)
}

fail("The approved window snapshot is stale or no longer matches.")
