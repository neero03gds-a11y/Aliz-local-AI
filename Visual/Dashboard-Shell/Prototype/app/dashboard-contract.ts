export type DashboardOrigin = "LIVE" | "PREVIEW" | "VISION" | "UNKNOWN" | "RESTRICTED" | "ERROR";

export type DashboardIntentName =
  | "navigation.surface.open"
  | "window.open"
  | "window.close"
  | "window.move"
  | "window.resize"
  | "window.dock"
  | "window.minimize"
  | "window.restore"
  | "layout.save"
  | "layout.restore"
  | "layout.reset"
  | "orbital.component.open"
  | "orbital.component.close"
  | "orbital.window.move"
  | "orbital.window.resize"
  | "communication.mode.write"
  | "communication.mode.dictate"
  | "communication.mode.conversation"
  | "communication.voice.pause"
  | "communication.voice.resume"
  | "communication.voice.stop"
  | "communication.message.submit"
  | "security.lock.toggle";

export type DashboardIntent = {
  id: string;
  name: DashboardIntentName;
  origin: DashboardOrigin;
  timestamp: string;
  target?: string;
  payload?: Record<string, unknown>;
};

export type DashboardGateway = {
  sendIntent(intent: DashboardIntent): Promise<{ accepted: boolean; preview: boolean }>;
};

export function createDashboardIntent(
  name: DashboardIntentName,
  target?: string,
  payload?: Record<string, unknown>,
): DashboardIntent {
  return {
    id: globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(16).slice(2)}`,
    name,
    origin: "PREVIEW",
    timestamp: new Date().toISOString(),
    target,
    payload,
  };
}

// The UI only knows this contract. D.11 can replace this adapter with a Core
// Gateway implementation without changing the visual components.
export const previewDashboardGateway: DashboardGateway = {
  async sendIntent(intent) {
    if (typeof window !== "undefined") {
      window.dispatchEvent(new CustomEvent("all-is-one:dashboard-intent", { detail: intent }));
    }
    return { accepted: true, preview: true };
  },
};
