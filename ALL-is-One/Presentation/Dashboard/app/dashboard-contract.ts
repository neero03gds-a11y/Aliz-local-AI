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
  sendIntent(intent: DashboardIntent): Promise<DashboardGatewayResult>;
  listProviders(): Promise<DashboardProviderOption[]>;
  getSnapshot(): Promise<DashboardSnapshot>;
  setSession(restricted: boolean): Promise<DashboardGatewayResult>;
  shutdownRuntime(): Promise<DashboardGatewayResult>;
};

export type DashboardDomain = {
  id: string;
  label: string;
  origin: "live" | "preview" | "vision" | "restricted" | "unknown" | "planned" | "error";
  origin_label?: string;
  status: string;
  status_label?: string;
  source: string;
  observed_at: string;
  details: Record<string, unknown>;
};

export type DashboardSnapshot = {
  schema: "dashboard_snapshot.v1";
  locale?: string;
  generated_at: string;
  overview: Record<string, unknown>;
  domains: DashboardDomain[];
};

export type DashboardProviderOption = {
  provider_id: string;
  status: string;
  reason?: string | null;
  models: string[];
  data_route: "local" | "remote" | "unknown";
};

export type DashboardGatewayResult = {
  accepted: boolean;
  preview: boolean;
  status?: string;
  human_message?: string;
  reason?: string | null;
  response_origin?: "all_is_one_local" | "provider_assisted";
  provider_id?: string | null;
  model?: string | null;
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
    return {
      accepted: true,
      preview: true,
      status: "success",
      human_message: "PREVIEW válasz: az üzenetet rögzítettem a helyi felületi állapotban. Valós művelet nem indult.",
    };
  },
  async listProviders() {
    return [{ provider_id: "preview-local", status: "available", models: ["preview"], data_route: "local" }];
  },
  async getSnapshot() {
    const now = new Date().toISOString();
    return { schema: "dashboard_snapshot.v1", locale: "hu-HU", generated_at: now, overview: { origin: "preview" }, domains: [] };
  },
  async setSession(restricted) {
    return { accepted: true, preview: true, status: restricted ? "restricted" : "active", human_message: restricted ? "PREVIEW: a munkamenet szünetel." : "PREVIEW: a munkamenet aktív." };
  },
  async shutdownRuntime() {
    return { accepted: true, preview: true, status: "success", human_message: "PREVIEW: a futtatási rendszer nem állt le." };
  },
};

export const alphaDashboardGateway: DashboardGateway = {
  async sendIntent(intent) {
    const response = await fetch("/api/core/api/dashboard/intent", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...intent, origin: "LIVE" }),
    });
    const result = (await response.json()) as DashboardGatewayResult;
    return {
      ...result,
      accepted: response.ok && result.status !== "failed",
      preview: false,
    };
  },
  async listProviders() {
    const response = await fetch("/api/core/api/dashboard/providers", { cache: "no-store" });
    const body = (await response.json()) as { providers?: DashboardProviderOption[]; reason?: string };
    if (!response.ok) throw new Error(body.reason || "A providerlista nem érhető el.");
    return body.providers || [];
  },
  async getSnapshot() {
    const response = await fetch("/api/core/api/dashboard/snapshot", { cache: "no-store" });
    const body = (await response.json()) as { dashboard?: DashboardSnapshot; reason?: string };
    if (!response.ok || !body.dashboard) throw new Error(body.reason || "A Dashboard állapota nem érhető el.");
    return body.dashboard;
  },
  async setSession(restricted) {
    const response = await fetch(`/api/core/api/dashboard/session/${restricted ? "restrict" : "resume"}`, { method: "POST" });
    const result = (await response.json()) as DashboardGatewayResult;
    return { ...result, accepted: response.ok, preview: false };
  },
  async shutdownRuntime() {
    const response = await fetch("/api/core/api/dashboard/runtime/shutdown", { method: "POST" });
    const result = (await response.json()) as DashboardGatewayResult;
    return { ...result, accepted: response.ok, preview: false };
  },
};

export function activeDashboardGateway(): DashboardGateway {
  if (typeof window === "undefined") return previewDashboardGateway;
  return new URLSearchParams(window.location.search).get("mode") === "alpha"
    ? alphaDashboardGateway
    : previewDashboardGateway;
}
