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
  reportControlOutcome(outcome: DashboardControlOutcomeReport): Promise<DashboardControlOutcome>;
  confirmControlInstruction(instructionId: string): Promise<DashboardGatewayResult>;
  getControlInstructionStatus(instructionId: string): Promise<DashboardControlStatus>;
  listProviders(): Promise<DashboardProviderOption[]>;
  getSnapshot(): Promise<DashboardSnapshot>;
  getCapabilityGraph(): Promise<DashboardCapabilityGraph>;
  getCapabilityReadiness(): Promise<DashboardCapabilityReadiness>;
  setSession(restricted: boolean): Promise<DashboardGatewayResult>;
  listMacOSActions(): Promise<DashboardMacOSActionCatalog>;
  proposeMacOSAction(request: DashboardMacOSActionRequest): Promise<DashboardActionReviewResult>;
  approveMacOSAction(decisionId: string): Promise<DashboardActionReviewResult>;
  getDictationStatus(): Promise<DashboardDictationCatalog>;
  proposeDictation(locale: string): Promise<DashboardDictationResult>;
  approveDictation(decisionId: string): Promise<DashboardDictationResult>;
  getVoiceSession(): Promise<DashboardVoiceSessionResult>;
  prepareVoiceSession(durationSeconds: number): Promise<DashboardVoiceSessionResult>;
  transitionVoiceSession(sessionId: string, target: "active" | "paused" | "stopped"): Promise<DashboardVoiceSessionResult>;
  drainVoiceSegments(sessionId: string): Promise<DashboardVoiceSegmentsResult>;
  getSpeechCatalog(): Promise<DashboardSpeechCatalog>;
  readResponse(text: string, profile?: DashboardSpeechProfile): Promise<DashboardActionReviewResult>;
  stopResponse(): Promise<DashboardActionReviewResult>;
  listTasks(): Promise<DashboardTask[]>;
  createTask(title: string, steps?: string[]): Promise<DashboardTask>;
  transitionTask(taskId: string, status: DashboardTaskStatus): Promise<DashboardTask>;
  shutdownRuntime(): Promise<DashboardGatewayResult>;
};

export type DashboardControlInstruction = {
  schema: "self_interface_control.v1";
  instruction_id: string;
  intent_name: DashboardIntentName;
  target: string;
  source_channel: "write" | "dictate" | "conversation" | "widget" | "dashboard";
  status: "ready" | "confirmation_required";
  human_message: string;
  presentation_only: true;
  grants_authority: false;
};
export type DashboardControlOutcomeState = "applied" | "rejected" | "failed" | "confirmation_required";
export type DashboardControlOutcomeReport = { instruction_id: string; intent_name: DashboardIntentName; target: string; state: DashboardControlOutcomeState; observed_at: string; reason?: string };
export type DashboardControlOutcome = DashboardControlOutcomeReport & { schema: "self_interface_control_outcome.v1"; source: "dashboard_presentation"; system_operation: false };
export type DashboardControlStatus = { schema: "dashboard_control_status.v1"; instruction_id: string; status: "pending" | "unavailable"; remaining_seconds: number; control?: DashboardControlInstruction };

export type DashboardTaskStatus = "planned" | "active" | "paused" | "completed" | "cancelled";
export type DashboardTask = { task_id: string; title: string; source: string; status: DashboardTaskStatus; status_label?: string; steps: string[]; updated_at: string };
export type DashboardMacOSActionCatalog = { actions: { id: string; label: string }[]; applications: { name: string; path: string }[]; owner_context: { status: string; human_message: string; reason?: string | null; assurance?: string | null } };
export type DashboardMacOSActionRequest = { action: string; target_path?: string; application_path?: string };
export type DashboardActionReviewResult = { status: string; human_message: string; decision_id?: string | null; action?: string | null; capability?: string | null; parameters?: Record<string, unknown>; reason?: string | null };
export type DashboardDictationCatalog = { status: string; preferred_locale: string; supported_locales: string[]; automatic_send: false; persistent_transcript: false; reason?: string | null };
export type DashboardDictationDraft = { schema: "dictation_draft.v1"; draft_id: string; text: string; created_at: string; source: string; sent: false };
export type DashboardDictationResult = { status: string; human_message: string; decision_id?: string | null; draft?: DashboardDictationDraft | null; reason?: string | null };
export type DashboardVoiceSession = { session_id: string; state: string; created_at: string; expires_at: string; updated_at: string };
export type DashboardVoiceSessionResult = { status: string; human_message: string; session?: DashboardVoiceSession | null; captures_audio: boolean; capture_available?: boolean; stores_transcript: false; reason?: string | null };
export type DashboardVoiceSegment = { sequence: number; text: string; created_at: string; final: boolean };
export type DashboardVoiceSegmentsResult = { status: string; segments: DashboardVoiceSegment[]; persistent_transcript: false; stores_transcript: false; reason?: string | null };
export type DashboardSpeechVoice = { name: string; locale: string; engine_id: "macos_say" | "sherpa_onnx" | string; model_id?: string | null; data_route: "local" | string; supports_pitch: boolean };
export type DashboardSpeechCatalog = { status?: string; voices: DashboardSpeechVoice[]; default_voice?: { name: string } | null; policy_level: string; reason?: string | null };
export type DashboardSpeechProfile = { voiceName?: string; rate?: number; pitch?: number; volume?: number };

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

export type DashboardCapabilityGraphNode = {
  node_id: string;
  label: string;
  node_type: "system" | "capability" | "skill" | "agent" | "integration" | "provider" | "platform" | "policy" | "evidence" | "knowledge" | "memory" | "missing";
  status: "discovered" | "installed" | "verified" | "available" | "active" | "degraded" | "blocked" | "revoked" | "missing" | "planned";
  source: string;
  confidence: number;
  platform?: string | null;
  capability_level?: number | null;
  risk?: string | null;
  version?: string | null;
  reversible?: boolean | null;
};
export type DashboardCapabilityGraphEdge = { source_id: string; target_id: string; edge_type: string; source: string; verified: boolean };
export type DashboardCapabilityGraph = {
  schema_version: "capability_knowledge_graph_snapshot.v1";
  snapshot_id: string;
  generated_at: string;
  owner_scope: string;
  source_revision: string;
  integrity_state: string;
  origin: "live" | "preview" | "planned";
  nodes: DashboardCapabilityGraphNode[];
  edges: DashboardCapabilityGraphEdge[];
};
export type DashboardCapabilityReadinessItem = {
  capability_id: string;
  label: string;
  category: "runtime_capability" | "skill" | "integration" | "product_capability" | string;
  availability: "available" | "approval_required" | "os_permission_required" | "configuration_required" | "blocked" | "planned" | "unsupported_on_platform";
  current_platform: string;
  target_platform?: string | null;
  requestable_now: boolean;
  execution_requires_approval: boolean;
  os_permission_required: boolean;
  readiness?: string | null;
  evidence_status?: string | null;
  source: string;
  reason_code: string;
  dependencies: string[];
  operation_ids: string[];
};
export type DashboardCapabilityReadiness = {
  schema: "operational_capability_readiness.v1";
  snapshot_id: string;
  generated_at: string;
  current_platform: string;
  source: string;
  authority: "read_only_no_execution_authority";
  counts: Record<string, number>;
  items: DashboardCapabilityReadinessItem[];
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
  control?: DashboardControlInstruction;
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
  async reportControlOutcome(outcome) {
    return { ...outcome, schema: "self_interface_control_outcome.v1", source: "dashboard_presentation", system_operation: false };
  },
  async confirmControlInstruction() {
    return { accepted: true, preview: true, status: "ready", human_message: "PREVIEW: a felületi megerősítés nem indított valós változtatást." };
  },
  async getControlInstructionStatus(instructionId) {
    return { schema: "dashboard_control_status.v1", instruction_id: instructionId, status: "unavailable", remaining_seconds: 0 };
  },
  async listProviders() {
    return [{ provider_id: "preview-local", status: "available", models: ["preview"], data_route: "local" }];
  },
  async getSnapshot() {
    const now = new Date().toISOString();
    return { schema: "dashboard_snapshot.v1", locale: "hu-HU", generated_at: now, overview: { origin: "preview" }, domains: [] };
  },
  async getCapabilityGraph() {
    return { schema_version: "capability_knowledge_graph_snapshot.v1", snapshot_id: "preview", generated_at: new Date().toISOString(), owner_scope: "preview", source_revision: "preview", integrity_state: "preview", origin: "preview", nodes: [], edges: [] };
  },
  async getCapabilityReadiness() {
    return { schema: "operational_capability_readiness.v1", snapshot_id: "preview", generated_at: new Date().toISOString(), current_platform: "preview", source: "preview", authority: "read_only_no_execution_authority", counts: {}, items: [] };
  },
  async setSession(restricted) {
    return { accepted: true, preview: true, status: restricted ? "restricted" : "active", human_message: restricted ? "PREVIEW: a munkamenet szünetel." : "PREVIEW: a munkamenet aktív." };
  },
  async listMacOSActions() { return { actions: [], applications: [], owner_context: { status: "preview", human_message: "PREVIEW műveleti katalógus." } }; },
  async proposeMacOSAction(request) { return { status: "proposed", human_message: `PREVIEW javaslat: ${request.action}`, decision_id: "preview-decision" }; },
  async approveMacOSAction() { return { status: "executed", human_message: "PREVIEW: valós művelet nem indult." }; },
  async getDictationStatus() { return { status: "preview", preferred_locale: "hu_HU", supported_locales: ["hu_HU"], automatic_send: false, persistent_transcript: false }; },
  async proposeDictation() { return { status: "proposed", human_message: "PREVIEW: a diktálás külön indítható.", decision_id: "preview-dictation" }; },
  async approveDictation() { return { status: "executed", human_message: "PREVIEW diktálási piszkozat.", draft: { schema: "dictation_draft.v1", draft_id: "preview-draft", text: "", created_at: new Date().toISOString(), source: "preview", sent: false } }; },
  async getVoiceSession() { return { status: "idle", human_message: "PREVIEW: nincs aktív hangmunkamenet.", session: null, captures_audio: false, stores_transcript: false }; },
  async prepareVoiceSession() { return { status: "prepared", human_message: "PREVIEW hangmunkamenet előkészítve.", session: { session_id: "preview-voice", state: "prepared", created_at: new Date().toISOString(), expires_at: new Date(Date.now() + 1_800_000).toISOString(), updated_at: new Date().toISOString() }, captures_audio: false, stores_transcript: false }; },
  async transitionVoiceSession(sessionId, target) { return { status: target, human_message: `PREVIEW hangmunkamenet: ${target}.`, session: { session_id: sessionId, state: target, created_at: new Date().toISOString(), expires_at: new Date(Date.now() + 1_800_000).toISOString(), updated_at: new Date().toISOString() }, captures_audio: false, stores_transcript: false }; },
  async drainVoiceSegments() { return { status: "success", segments: [], persistent_transcript: false, stores_transcript: false }; },
  async getSpeechCatalog() { return { status: "preview", voices: [{ name: "Tünde (Premium)", locale: "hu_HU", engine_id: "macos_say", data_route: "local", supports_pitch: true }], default_voice: { name: "Tünde (Premium)" }, policy_level: "low" }; },
  async readResponse() { return { status: "executed", human_message: "PREVIEW: a válasz felolvasása szimulált." }; },
  async stopResponse() { return { status: "executed", human_message: "PREVIEW: nincs aktív felolvasás." }; },
  async listTasks() { return []; },
  async createTask(title, steps = []) { return { task_id: `preview-${Date.now()}`, title, source: "preview", status: "planned", steps, updated_at: new Date().toISOString() }; },
  async transitionTask(taskId, status) { return { task_id: taskId, title: "PREVIEW feladat", source: "preview", status, steps: [], updated_at: new Date().toISOString() }; },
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
  async reportControlOutcome(outcome) {
    return dashboardPost<DashboardControlOutcome>("/api/core/api/dashboard/control/outcome", outcome);
  },
  async confirmControlInstruction(instructionId) {
    const result = await dashboardPost<DashboardGatewayResult>("/api/core/api/dashboard/control/confirm", { instruction_id: instructionId });
    return { ...result, accepted: result.status === "ready", preview: false };
  },
  async getControlInstructionStatus(instructionId) {
    return dashboardPost<DashboardControlStatus>("/api/core/api/dashboard/control/status", { instruction_id: instructionId });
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
  async getCapabilityGraph() {
    const response = await fetch("/api/core/api/dashboard/capability-graph", { cache: "no-store" });
    const body = (await response.json()) as { graph?: DashboardCapabilityGraph; reason?: string };
    if (!response.ok || !body.graph) throw new Error(body.reason || "A képességháló nem érhető el.");
    return body.graph;
  },
  async getCapabilityReadiness() {
    const response = await fetch("/api/core/api/dashboard/capability-readiness", { cache: "no-store" });
    const body = (await response.json()) as { readiness?: DashboardCapabilityReadiness; reason?: string };
    if (!response.ok || !body.readiness) throw new Error(body.reason || "A működési képességállapot nem érhető el.");
    return body.readiness;
  },
  async setSession(restricted) {
    const response = await fetch(`/api/core/api/dashboard/session/${restricted ? "restrict" : "resume"}`, { method: "POST" });
    const result = (await response.json()) as DashboardGatewayResult;
    return { ...result, accepted: response.ok, preview: false };
  },
  async listMacOSActions() {
    const response = await fetch("/api/core/api/dashboard/actions/macos", { cache: "no-store" });
    const body = (await response.json()) as DashboardMacOSActionCatalog & { reason?: string };
    if (!response.ok) throw new Error(body.reason || "A macOS műveleti katalógus nem érhető el.");
    return body;
  },
  async proposeMacOSAction(request) {
    return dashboardPost<DashboardActionReviewResult>("/api/core/api/dashboard/actions/macos/propose", request);
  },
  async approveMacOSAction(decisionId) {
    return dashboardPost<DashboardActionReviewResult>("/api/core/api/dashboard/actions/macos/approve", { decision_id: decisionId });
  },
  async getDictationStatus() {
    const response = await fetch("/api/core/api/dashboard/dictation", { cache: "no-store" });
    const body = (await response.json()) as DashboardDictationCatalog;
    if (!response.ok) throw new Error(body.reason || "A diktálás állapota nem érhető el.");
    return body;
  },
  async proposeDictation(locale) {
    return dashboardPost<DashboardDictationResult>("/api/core/api/dashboard/dictation/propose", { locale });
  },
  async approveDictation(decisionId) {
    return dashboardPost<DashboardDictationResult>("/api/core/api/dashboard/dictation/approve", { decision_id: decisionId });
  },
  async getVoiceSession() {
    const response = await fetch("/api/core/api/dashboard/voice-session", { cache: "no-store" });
    const body = (await response.json()) as DashboardVoiceSessionResult;
    if (!response.ok) throw new Error(body.reason || "A hangmunkamenet állapota nem érhető el.");
    return body;
  },
  async prepareVoiceSession(durationSeconds) {
    return dashboardPost<DashboardVoiceSessionResult>("/api/core/api/dashboard/voice-session/prepare", { duration_seconds: durationSeconds });
  },
  async transitionVoiceSession(sessionId, target) {
    return dashboardPost<DashboardVoiceSessionResult>("/api/core/api/dashboard/voice-session/transition", { session_id: sessionId, target });
  },
  async drainVoiceSegments(sessionId) {
    return dashboardPost<DashboardVoiceSegmentsResult>("/api/core/api/dashboard/voice-session/segments/drain", { session_id: sessionId });
  },
  async getSpeechCatalog() {
    const response = await fetch("/api/core/api/dashboard/speech", { cache: "no-store" });
    const body = (await response.json()) as DashboardSpeechCatalog;
    if (!response.ok) throw new Error(body.reason || "A macOS hanglista nem érhető el.");
    return body;
  },
  async readResponse(text, profile = {}) {
    const result = await dashboardPost<DashboardActionReviewResult>("/api/core/api/dashboard/speech/readback", { text, ...(profile.voiceName ? { voice_name: profile.voiceName } : {}), ...(profile.rate !== undefined ? { rate: profile.rate } : {}), ...(profile.pitch !== undefined ? { pitch: profile.pitch } : {}), ...(profile.volume !== undefined ? { volume: profile.volume } : {}) });
    if (result.status !== "executed") {
      throw new Error(result.human_message || result.reason || "A válasz felolvasása nem indult el.");
    }
    return result;
  },
  async stopResponse() {
    return dashboardPost<DashboardActionReviewResult>("/api/core/api/dashboard/speech/readback/stop", {});
  },
  async listTasks() {
    const response = await fetch("/api/core/api/dashboard/tasks", { cache: "no-store" });
    const body = (await response.json()) as { tasks?: DashboardTask[]; reason?: string };
    if (!response.ok) throw new Error(body.reason || "A helyi feladatok nem érhetők el.");
    return body.tasks || [];
  },
  async createTask(title, steps = []) {
    const body = await dashboardPost<{ task: DashboardTask }>("/api/core/api/dashboard/tasks/create", { title, steps });
    return body.task;
  },
  async transitionTask(taskId, status) {
    const body = await dashboardPost<{ task: DashboardTask }>("/api/core/api/dashboard/tasks/transition", { task_id: taskId, status });
    return body.task;
  },
  async shutdownRuntime() {
    const response = await fetch("/api/core/api/dashboard/runtime/shutdown", { method: "POST" });
    const result = (await response.json()) as DashboardGatewayResult;
    return { ...result, accepted: response.ok, preview: false };
  },
};

async function dashboardPost<T>(path: string, payload: Record<string, unknown>): Promise<T> {
  const response = await fetch(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  const body = (await response.json()) as T & { reason?: string };
  if (!response.ok) throw new Error(body.reason || "A Dashboard Core-kérés sikertelen.");
  return body;
}

export function activeDashboardGateway(): DashboardGateway {
  if (typeof window === "undefined") return previewDashboardGateway;
  return new URLSearchParams(window.location.search).get("mode") === "alpha"
    ? alphaDashboardGateway
    : previewDashboardGateway;
}
