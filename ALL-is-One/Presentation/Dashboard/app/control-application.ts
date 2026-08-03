import type { DashboardControlInstruction } from "./dashboard-contract";

export type DashboardControlEffect =
  | { kind: "surface"; target: "dashboard" | "widget" | "static" | "orbital" }
  | { kind: "window"; operation: "open" | "close" | "minimize" | "restore"; target: string }
  | { kind: "layout"; operation: "restore" | "reset" }
  | { kind: "communication"; mode: "write" | "dictate" | "conversation" };

type DashboardSurface = Extract<DashboardControlEffect, { kind: "surface" }>["target"];

const windows = new Set([
  "overview", "conversation", "tasks", "approvals", "system", "security",
  "knowledge", "providers", "capabilities", "integrations", "platform",
  "monitors", "activity", "owner", "settings",
]);

/** Convert only a Core-validated, presentation-only instruction into a UI effect. */
export function planDashboardControl(instruction: DashboardControlInstruction): DashboardControlEffect {
  if (instruction.schema !== "self_interface_control.v1" || instruction.presentation_only !== true || instruction.grants_authority !== false) {
    throw new Error("A felületi utasítás nem hiteles Presentation-szerződés.");
  }
  if (instruction.status === "confirmation_required") {
    if (instruction.intent_name !== "layout.reset" || instruction.target !== "workspace") {
      throw new Error("Ismeretlen megerősítést igénylő felületi utasítás.");
    }
    return { kind: "layout", operation: "reset" };
  }
  if (instruction.status !== "ready") throw new Error("A felületi utasítás nem alkalmazható.");
  if (instruction.intent_name === "navigation.surface.open" && ["dashboard", "widget", "static", "orbital"].includes(instruction.target)) {
    return { kind: "surface", target: instruction.target as DashboardSurface };
  }
  if (instruction.intent_name.startsWith("window.")) {
    const operation = instruction.intent_name.slice("window.".length);
    if (!["open", "close", "minimize", "restore"].includes(operation) || !windows.has(instruction.target)) {
      throw new Error("A Dashboard nem támogatja ezt az ablakutasítást.");
    }
    return { kind: "window", operation: operation as "open" | "close" | "minimize" | "restore", target: instruction.target };
  }
  if (instruction.target === "workspace" && ["layout.restore", "layout.reset"].includes(instruction.intent_name)) {
    return { kind: "layout", operation: instruction.intent_name === "layout.reset" ? "reset" : "restore" };
  }
  if (instruction.intent_name.startsWith("communication.mode.") && instruction.target === "communication") {
    const mode = instruction.intent_name.slice("communication.mode.".length);
    if (["write", "dictate", "conversation"].includes(mode)) return { kind: "communication", mode: mode as "write" | "dictate" | "conversation" };
  }
  throw new Error("A Dashboard nem támogatja ezt a felületi utasítást.");
}
