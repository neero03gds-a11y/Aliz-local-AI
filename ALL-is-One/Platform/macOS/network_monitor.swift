import Foundation
import Network

func emit(_ message: [String: Any]) {
    guard JSONSerialization.isValidJSONObject(message),
          let data = try? JSONSerialization.data(withJSONObject: message),
          let line = String(data: data, encoding: .utf8) else {
        return
    }
    FileHandle.standardOutput.write(Data((line + "\n").utf8))
}

func statusName(_ status: NWPath.Status) -> String {
    switch status {
    case .satisfied:
        return "satisfied"
    case .unsatisfied:
        return "unsatisfied"
    case .requiresConnection:
        return "requires_connection"
    @unknown default:
        return "unknown"
    }
}

func activeInterfaceTypes(_ path: NWPath) -> [String] {
    let interfaceTypes: [(NWInterface.InterfaceType, String)] = [
        (.wiredEthernet, "wired_ethernet"),
        (.wifi, "wifi"),
        (.cellular, "cellular"),
        (.loopback, "loopback"),
        (.other, "other")
    ]
    return interfaceTypes.compactMap { type, name in
        path.usesInterfaceType(type) ? name : nil
    }
}

let monitor = NWPathMonitor()
monitor.pathUpdateHandler = { path in
    emit([
        "kind": "path_changed",
        "path": [
            "status": statusName(path.status),
            "interfaces": activeInterfaceTypes(path),
            "supports_ipv4": path.supportsIPv4,
            "supports_ipv6": path.supportsIPv6,
            "supports_dns": path.supportsDNS,
            "is_expensive": path.isExpensive,
            "is_constrained": path.isConstrained
        ]
    ])
}

monitor.start(queue: DispatchQueue(label: "all.is.one.network-monitor"))
emit(["kind": "ready"])
dispatchMain()
