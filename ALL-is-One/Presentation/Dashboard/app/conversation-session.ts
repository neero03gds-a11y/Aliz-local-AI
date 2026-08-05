export type ConversationSessionMessage = {
  id: string;
  origin: "human" | "ai" | "system";
  text: string;
  attribution?: string;
};

const conversationIdKey = "all-is-one-conversation-id-v1";
const conversationHistoryKey = "all-is-one-conversation-history-v1";
export const conversationHistoryEvent = "all-is-one:conversation-history";
const maximumVisibleMessages = 200;

export function readConversationId(): string {
  if (typeof window === "undefined") return "dashboard-session-preview";
  const stored = window.sessionStorage.getItem(conversationIdKey);
  if (stored && /^[A-Za-z0-9_-]{8,80}$/.test(stored)) return stored;
  const created = `dashboard-${globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(16).slice(2)}`}`;
  window.sessionStorage.setItem(conversationIdKey, created);
  return created;
}

export function readConversationHistory(): ConversationSessionMessage[] {
  if (typeof window === "undefined") return [];
  try {
    const parsed = JSON.parse(window.sessionStorage.getItem(conversationHistoryKey) || "[]") as unknown;
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(isConversationMessage).slice(-maximumVisibleMessages);
  } catch {
    window.sessionStorage.removeItem(conversationHistoryKey);
    return [];
  }
}

export function appendConversationMessages(...messages: ConversationSessionMessage[]): void {
  if (typeof window === "undefined" || !messages.length) return;
  const history = [...readConversationHistory(), ...messages].slice(-maximumVisibleMessages);
  window.sessionStorage.setItem(conversationHistoryKey, JSON.stringify(history));
  window.dispatchEvent(new CustomEvent(conversationHistoryEvent, { detail: history }));
}

function isConversationMessage(value: unknown): value is ConversationSessionMessage {
  if (!value || typeof value !== "object") return false;
  const item = value as Partial<ConversationSessionMessage>;
  return (
    typeof item.id === "string"
    && ["human", "ai", "system"].includes(item.origin || "")
    && typeof item.text === "string"
    && (item.attribution === undefined || typeof item.attribution === "string")
  );
}
