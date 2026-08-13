"use client";

import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent as ReactPointerEvent } from "react";
import Image from "next/image";
import { CinematicEarthVisual } from "../../components/orbital/CinematicEarthVisual";
import { activeDashboardGateway, createDashboardIntent, type DashboardControlInstruction, type DashboardProviderOption, type DashboardSnapshot } from "../dashboard-contract";
import { startBrowserConversation, transcribeBrowserSpeechOnce, type BrowserConversationController } from "../browser-speech";
import { appendConversationMessages, conversationHistoryEvent, readConversationHistory, readConversationId, type ConversationSessionMessage } from "../conversation-session";
import { planDashboardControl } from "../control-application";
import { messages, type Locale, type MessageKey } from "../localization";
import { PersonalizationProvider, personalizationPresentation, usePersonalization } from "../personalization";
import { providerPreferenceEvent, providerRoute, resolveProviderPreference, type ProviderPreference } from "../provider-preference";
import { ensureRemoteConsentSession, readRemoteConsentSession, remoteConsentSessionEvent, writeRemoteConsentSession } from "../remote-consent-session";
import { navigationKeys } from "../state/preview-data";
import { DashboardWidget } from "../widget/DashboardWidget";
import { TimelineContextUtilities } from "../themes/TimelineUniverse";
import { PreviewWindowContent } from "../windows/PreviewWindowContent";
import "./shell.css";

type ViewMode = "static" | "orbital";
type ChatMode = "write" | "dictate" | "talk";
type PreviewMessage = ConversationSessionMessage;
type ResizeMode = "move" | "n" | "e" | "s" | "w" | "ne" | "se" | "sw" | "nw";
type DockMode = "none" | "left" | "right" | "top-left" | "top-right" | "bottom-left" | "bottom-right";
type ShellWindow = {
  id: string; title: string; x: number; y: number; width: number; height: number; minimized: boolean; maximized: boolean;
  dock: DockMode; z: number; previousGeometry?: { x: number; y: number; width: number; height: number };
};
const pendingControlStorageKey = "all-is-one-pending-control-v1";

const navIcons: Record<(typeof navigationKeys)[number], string> = {
  overview: "⌂", conversation: "◌", tasks: "✓", approvals: "◇", system: "◎", knowledge: "◫", providers: "✦",
  capabilities: "✧", integrations: "⌘", platform: "▱", monitors: "▥", activity: "⌁", owner: "●", settings: "⚙",
};

function useFocusBoundary(active: boolean, selector: string) {
  const returnFocusRef = useRef<HTMLElement | null>(null);
  useEffect(() => {
    if (!active) return;
    returnFocusRef.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    const container = document.querySelector<HTMLElement>(selector);
    if (!container) return;
    const focusableSelector = 'button:not([disabled]), input:not([disabled]), textarea:not([disabled]), select:not([disabled]), [href], [tabindex]:not([tabindex="-1"])';
    const focusables = Array.from(container.querySelectorAll<HTMLElement>(focusableSelector));
    window.setTimeout(() => focusables[0]?.focus(), 0);
    const containFocus = (event: KeyboardEvent) => {
      if (event.key !== "Tab") return;
      const current = Array.from(container.querySelectorAll<HTMLElement>(focusableSelector)).filter((item) => !item.hidden);
      if (!current.length) { event.preventDefault(); container.focus(); return; }
      const first = current[0]; const last = current[current.length - 1];
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
    };
    container.addEventListener("keydown", containFocus);
    return () => { container.removeEventListener("keydown", containFocus); window.setTimeout(() => returnFocusRef.current?.focus(), 0); };
  }, [active, selector]);
}

export function DashboardShell() {
  return <PersonalizationProvider><PersonalizedDashboardShell /></PersonalizationProvider>;
}

function PersonalizedDashboardShell() {
  const { settings } = usePersonalization();
  const presentation = personalizationPresentation(settings);
  const initialWidgetOnly = typeof window !== "undefined" && new URLSearchParams(window.location.search).get("surface") === "widget";
  const [locale, setLocale] = useState<Locale>("hu-HU");
  const [view, setView] = useState<ViewMode>("static");
  const [sidebarMode, setSidebarMode] = useState<"open" | "compact">("open");
  const [activeNav, setActiveNav] = useState<(typeof navigationKeys)[number]>("overview");
  const [chatMode, setChatMode] = useState<ChatMode>("write");
  const [chatOpen, setChatOpen] = useState(true);
  const [message, setMessage] = useState("");
  const [providerOptions, setProviderOptions] = useState<DashboardProviderOption[]>([]);
  const [dashboardSnapshot, setDashboardSnapshot] = useState<DashboardSnapshot | null>(null);
  const [providerId, setProviderId] = useState("");
  const [model, setModel] = useState("");
  const [remoteApproved, setRemoteApproved] = useState(readRemoteConsentSession);
  const [dictationDecisionId, setDictationDecisionId] = useState<string | null>(null);
  const [dictationBusy, setDictationBusy] = useState(false);
  const [dictationStatus, setDictationStatus] = useState("");
  const [voiceSessionId, setVoiceSessionId] = useState<string | null>(null);
  const [voiceSessionState, setVoiceSessionState] = useState("idle");
  const [voiceSessionStatus, setVoiceSessionStatus] = useState("");
  const [voicePhase, setVoicePhase] = useState<"idle" | "listening" | "recognizing" | "processing" | "speaking" | "paused" | "error">("idle");
  const voicePollBusy = useRef(false);
  const browserConversation = useRef<BrowserConversationController | null>(null);
  const announceSystemAction = async (hu: string, en: string) => {
    if (!settings.announceSystemActions) return;
    await activeDashboardGateway().readResponse(locale === "hu-HU" ? hu : en, { voiceName: locale === "hu-HU" ? settings.voiceHungarian : settings.voiceEnglish, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
  };
  const [conversationId] = useState(readConversationId);
  const [chatHistory, setChatHistory] = useState<PreviewMessage[]>(() => {
    const stored = readConversationHistory();
    return stored.length ? stored : [{ id: "welcome", origin: "ai", text: "Jó napot, Gábor! A Dashboard előnézeti munkamenete készen áll." }];
  });
  const chatHistoryRef = useRef<HTMLDivElement | null>(null);
  const [commandPaletteOpen, setCommandPaletteOpen] = useState(false);
  const [commandQuery, setCommandQuery] = useState("");
  const [notificationCenterOpen, setNotificationCenterOpen] = useState(false);
  const [approvalReviewOpen, setApprovalReviewOpen] = useState(false);
  const [announcement, setAnnouncement] = useState("");
  const [windows, setWindows] = useState<ShellWindow[]>([]);
  const [windowSequence, setWindowSequence] = useState(10);
  const [snapTarget, setSnapTarget] = useState<Exclude<DockMode, "none"> | "maximize" | null>(null);
  const [shelfMenu, setShelfMenu] = useState<string | null>(null);
  const [userMenuOpen, setUserMenuOpen] = useState(false);
  const [windowMenuOpen, setWindowMenuOpen] = useState(false);
  const [widgetVisible, setWidgetVisible] = useState(initialWidgetOnly);
  const [dashboardCollapsed, setDashboardCollapsed] = useState(initialWidgetOnly);
  const [resetConfirm, setResetConfirm] = useState(false);
  const [pendingControlConfirmation, setPendingControlConfirmation] = useState<DashboardControlInstruction | null>(null);
  const [controlConfirmationBusy, setControlConfirmationBusy] = useState(false);
  useFocusBoundary(commandPaletteOpen, ".command-palette");
  useFocusBoundary(resetConfirm, ".reset-modal");
  useFocusBoundary(approvalReviewOpen, ".approval-review-modal");
  useFocusBoundary(userMenuOpen, ".user-hub-menu");
  useFocusBoundary(windowMenuOpen, ".window-global-menu");
  useFocusBoundary(notificationCenterOpen, ".notification-center");
  const windowAction = useRef<{ id: string; mode: ResizeMode; startX: number; startY: number; x: number; y: number; width: number; height: number } | null>(null);
  const layoutHydrated = useRef(false);
  const copy = useMemo(() => messages(locale), [locale]);
  const chatLineCount = Math.min(10, Math.max(1, message.split("\n").reduce((total, line) => total + Math.max(1, Math.ceil(line.length / 68)), 0)));
  const chatStyle = { "--orbital-chat-height": `${112 + (chatLineCount - 1) * 22}px` } as CSSProperties;

  useEffect(() => {
    const onHistory = (event: Event) => setChatHistory((event as CustomEvent<PreviewMessage[]>).detail);
    window.addEventListener(conversationHistoryEvent, onHistory);
    return () => window.removeEventListener(conversationHistoryEvent, onHistory);
  }, []);

  useEffect(() => {
    const history = chatHistoryRef.current;
    if (history) history.scrollTop = history.scrollHeight;
  }, [chatHistory]);

  useEffect(() => {
    const timer = window.setTimeout(() => { if (window.matchMedia("(max-width: 860px)").matches) setSidebarMode("compact"); }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  useEffect(() => {
    const stored = window.sessionStorage.getItem(pendingControlStorageKey);
    if (!stored) return;
    let instruction: DashboardControlInstruction;
    try {
      instruction = JSON.parse(stored) as DashboardControlInstruction;
      if (instruction.schema !== "self_interface_control.v1" || instruction.status !== "confirmation_required") throw new Error("invalid");
    } catch {
      window.sessionStorage.removeItem(pendingControlStorageKey);
      return;
    }
    void activeDashboardGateway().getControlInstructionStatus(instruction.instruction_id).then((status) => {
      if (status.status !== "pending" || !status.control) {
        window.sessionStorage.removeItem(pendingControlStorageKey);
        setAnnouncement("A korábbi felületi megerősítés lejárt vagy már lezárult.");
        return;
      }
      if (status.control.status === "ready") {
        window.sessionStorage.removeItem(pendingControlStorageKey);
        window.localStorage.removeItem("all-is-one-shell-layout-v1");
        setWindows([]);
        void activeDashboardGateway().reportControlOutcome({
          instruction_id: status.control.instruction_id,
          intent_name: status.control.intent_name,
          target: status.control.target,
          state: "applied",
          observed_at: new Date().toISOString(),
        }).then(() => setAnnouncement("A korábban megerősített felületi utasítás helyreállt és befejeződött."))
          .catch(() => setAnnouncement("A helyreállított felületi utasítás eredménye nem szinkronizálható."));
        return;
      }
      setPendingControlConfirmation(status.control);
      setResetConfirm(true);
      setAnnouncement(`A függő felületi megerősítés helyreállt. Hátralévő idő: ${status.remaining_seconds} másodperc.`);
    }).catch(() => {
      window.sessionStorage.removeItem(pendingControlStorageKey);
      setAnnouncement("A korábbi felületi megerősítés állapota nem ellenőrizhető.");
    });
  }, []);

  useEffect(() => {
    const onPreference = (event: Event) => {
      const preference = (event as CustomEvent<ProviderPreference>).detail;
      setProviderId(preference.provider_id);
      setModel(preference.model);
    };
    window.addEventListener(providerPreferenceEvent, onPreference);
    return () => window.removeEventListener(providerPreferenceEvent, onPreference);
  }, []);

  useEffect(() => {
    const onRemoteConsent = (event: Event) => setRemoteApproved(Boolean((event as CustomEvent<boolean>).detail));
    window.addEventListener(remoteConsentSessionEvent, onRemoteConsent);
    return () => window.removeEventListener(remoteConsentSessionEvent, onRemoteConsent);
  }, []);

  useEffect(() => {
    let active = true;
    void activeDashboardGateway().listProviders().then((options) => {
      if (!active) return;
      setProviderOptions(options);
      const preference = resolveProviderPreference(options);
      if (preference) {
        setProviderId(preference.provider_id);
        setModel(preference.model);
      }
    }).catch((error: unknown) => {
      if (active) setAnnouncement(error instanceof Error ? error.message : "A providerlista nem érhető el.");
    });
    return () => { active = false; };
  }, []);

  useEffect(() => {
    let active = true;
    const refresh = () => void activeDashboardGateway().getSnapshot().then((snapshot) => {
      if (active) setDashboardSnapshot(snapshot);
    }).catch(() => { if (active) setDashboardSnapshot(null); });
    refresh();
    const timer = window.setInterval(refresh, 10_000);
    return () => { active = false; window.clearInterval(timer); };
  }, []);

  const fitGeometry = (item: ShellWindow) => {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    const nextWidth = Math.min(Math.max(320, item.width), Math.max(320, width - 16));
    const nextHeight = Math.min(Math.max(220, item.height), Math.max(220, height - 16));
    return { ...item, width: nextWidth, height: nextHeight, x: Math.max(8, Math.min(item.x, width - nextWidth - 8)), y: Math.max(8, Math.min(item.y, height - nextHeight - 8)) };
  };

  useEffect(() => {
    const timer = window.setTimeout(() => {
      try {
        const stored = window.localStorage.getItem("all-is-one-shell-layout-v1");
        if (stored) {
          const parsed = (JSON.parse(stored) as Partial<ShellWindow>[]).filter((item) => item.id && item.title).map((item, index) => ({
            id: item.id!, title: item.title!, x: Number.isFinite(item.x) ? item.x! : 58 + index * 34, y: Number.isFinite(item.y) ? item.y! : 46 + index * 30,
            width: Number.isFinite(item.width) ? item.width! : 470, height: Number.isFinite(item.height) ? item.height! : 320,
            minimized: Boolean(item.minimized), maximized: Boolean(item.maximized), dock: item.dock ?? "none", z: Number.isFinite(item.z) ? item.z! : 10 + index,
            previousGeometry: item.previousGeometry,
          }));
          setWindows(parsed.map((item) => fitGeometry(item)));
        }
      } catch {
        window.localStorage.removeItem("all-is-one-shell-layout-v1");
      } finally {
        layoutHydrated.current = true;
      }
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  useEffect(() => {
    if (!layoutHydrated.current) return;
    window.localStorage.setItem("all-is-one-shell-layout-v1", JSON.stringify(windows));
  }, [windows]);

  useEffect(() => {
    const onPointerMove = (event: PointerEvent) => {
      const action = windowAction.current;
      if (!action) return;
      const dx = event.clientX - action.startX;
      const dy = event.clientY - action.startY;
      if (action.mode === "move") {
        const corner = 84;
        if (event.clientX < corner && event.clientY < 120) setSnapTarget("top-left");
        else if (event.clientX > window.innerWidth - corner && event.clientY < 120) setSnapTarget("top-right");
        else if (event.clientX < corner && event.clientY > window.innerHeight - corner) setSnapTarget("bottom-left");
        else if (event.clientX > window.innerWidth - corner && event.clientY > window.innerHeight - corner) setSnapTarget("bottom-right");
        else if (event.clientX < 30) setSnapTarget("left");
        else if (event.clientX > window.innerWidth - 30) setSnapTarget("right");
        else if (event.clientY < 88) setSnapTarget("maximize");
        else setSnapTarget(null);
      }
      setWindows((current) => current.map((item) => {
        if (item.id !== action.id) return item;
        let { x, y, width, height } = action;
        if (action.mode === "move") return fitGeometry({ ...item, x: x + dx, y: y + dy, dock: "none", maximized: false });
        if (action.mode.includes("e")) width = Math.max(320, width + dx);
        if (action.mode.includes("s")) height = Math.max(220, height + dy);
        if (action.mode.includes("w")) { const change = Math.min(dx, width - 320); x += change; width -= change; }
        if (action.mode.includes("n")) { const change = Math.min(dy, height - 220); y += change; height -= change; }
        return fitGeometry({ ...item, x, y, width, height, dock: "none", maximized: false });
      }));
    };
    const onPointerUp = (event: PointerEvent) => {
      const action = windowAction.current;
      if (!action) return;
      windowAction.current = null;
      setSnapTarget(null);
      if (action.mode !== "move") return;
      const corner = 84;
      if (event.clientX < corner && event.clientY < 120) dockWindow(action.id, "top-left");
      else if (event.clientX > window.innerWidth - corner && event.clientY < 120) dockWindow(action.id, "top-right");
      else if (event.clientX < corner && event.clientY > window.innerHeight - corner) dockWindow(action.id, "bottom-left");
      else if (event.clientX > window.innerWidth - corner && event.clientY > window.innerHeight - corner) dockWindow(action.id, "bottom-right");
      else if (event.clientX < 30) dockWindow(action.id, "left");
      else if (event.clientX > window.innerWidth - 30) dockWindow(action.id, "right");
      else if (event.clientY < 88) toggleMaximize(action.id, true);
    };
    const onResize = () => setWindows((current) => current.map((item) => fitGeometry(item)));
    window.addEventListener("pointermove", onPointerMove);
    window.addEventListener("pointerup", onPointerUp);
    window.addEventListener("resize", onResize);
    return () => { window.removeEventListener("pointermove", onPointerMove); window.removeEventListener("pointerup", onPointerUp); window.removeEventListener("resize", onResize); };
  }, []);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setCommandPaletteOpen(true);
        window.setTimeout(() => document.getElementById("command-input")?.focus(), 0);
      }
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "l") {
        event.preventDefault();
        setChatOpen(true);
        window.setTimeout(() => document.getElementById("chat-input")?.focus(), 0);
      }
      if ((event.metaKey || event.ctrlKey) && event.shiftKey && event.key.toLowerCase() === "a") { event.preventDefault(); setApprovalReviewOpen(true); }
      if (event.key === "Escape") { setUserMenuOpen(false); setWindowMenuOpen(false); setShelfMenu(null); setResetConfirm(false); setCommandPaletteOpen(false); setNotificationCenterOpen(false); setApprovalReviewOpen(false); }
      const navigationSelector = userMenuOpen ? ".user-hub-menu" : windowMenuOpen ? ".window-global-menu" : shelfMenu ? ".shelf-menu" : commandPaletteOpen ? ".command-palette" : null;
      if (navigationSelector && ["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key)) {
        const container = document.querySelector<HTMLElement>(navigationSelector);
        const controls = container ? Array.from(container.querySelectorAll<HTMLElement>('button:not([disabled]), input:not([disabled])')).filter((item) => !item.hidden) : [];
        if (controls.length) {
          event.preventDefault();
          const currentIndex = controls.indexOf(document.activeElement as HTMLElement);
          const nextIndex = event.key === "Home" ? 0 : event.key === "End" ? controls.length - 1 : event.key === "ArrowDown" ? (currentIndex + 1 + controls.length) % controls.length : (currentIndex - 1 + controls.length) % controls.length;
          controls[nextIndex].focus();
          return;
        }
      }
      const active = [...windows].sort((a, b) => b.z - a.z).find((item) => !item.minimized);
      if (!active) return;
      const commandKey = event.metaKey || event.ctrlKey;
      if (commandKey && event.key.toLowerCase() === "m") { event.preventDefault(); setWindows((current) => current.map((item) => item.id === active.id ? { ...item, minimized: true } : item)); }
      if (commandKey && event.shiftKey && event.key.toLowerCase() === "f") { event.preventDefault(); toggleMaximize(active.id); }
      if (commandKey && event.key.toLowerCase() === "w") { event.preventDefault(); setWindows((current) => current.filter((item) => item.id !== active.id)); }
      if (event.altKey && ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].includes(event.key)) {
        event.preventDefault();
        const step = 16;
        setWindows((current) => current.map((item) => {
          if (item.id !== active.id || item.maximized || item.dock !== "none") return item;
          if (event.shiftKey) {
            const width = Math.max(320, item.width + (event.key === "ArrowRight" ? step : event.key === "ArrowLeft" ? -step : 0));
            const height = Math.max(220, item.height + (event.key === "ArrowDown" ? step : event.key === "ArrowUp" ? -step : 0));
            return fitGeometry({ ...item, width, height });
          }
          return fitGeometry({ ...item, x: item.x + (event.key === "ArrowRight" ? step : event.key === "ArrowLeft" ? -step : 0), y: item.y + (event.key === "ArrowDown" ? step : event.key === "ArrowUp" ? -step : 0) });
        }));
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [windows, userMenuOpen, windowMenuOpen, shelfMenu, commandPaletteOpen]);

  const submitMessage = async () => {
    const trimmed = message.trim();
    if (!trimmed) return;
    const selectedRoute = providerRoute(providerOptions, providerId);
    const remoteConsent = selectedRoute !== "remote" || remoteApproved || ensureRemoteConsentSession(
      locale === "hu-HU"
        ? "A kiválasztott AI-szolgáltató távoli. Engedélyezed, hogy az ALL-is-One ennek a Dashboard-munkamenetnek az üzeneteit elküldje a kiválasztott szolgáltatónak?"
        : "The selected AI provider is remote. Allow ALL-is-One to send messages from this Dashboard session to the selected provider?",
    );
    if (!remoteConsent) {
      appendConversationMessages({
        id: `remote-consent-denied-${Date.now()}`,
        origin: "system",
        text: locale === "hu-HU"
          ? "A távoli AI-kapcsolat nem kapott munkamenet-engedélyt. Nem küldtem el az üzenetet."
          : "The remote AI connection was not granted session consent. The message was not sent.",
        attribution: "RENDSZER",
      });
      return;
    }
    if (selectedRoute === "remote" && !remoteApproved) setRemoteApproved(true);
    const providerPayload = providerId && model ? {
      provider_id: providerId,
      model,
      approve_remote_transmission: selectedRoute === "remote" && remoteConsent,
    } : {};
    const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "communication", {
      message: trimmed,
      mode: chatMode === "talk" ? "conversation" : chatMode,
      conversation_id: conversationId,
      ...providerPayload,
    }));
    if (result.control) await applyControlInstruction(result.control);
    const attribution = result.response_origin === "provider_assisted"
      ? `ALL-is-One · ${(result.provider_id || providerId || "AI provider").toUpperCase()} KÖZREMŰKÖDÉSÉVEL`
      : "ALL-is-One · HELYI";
    appendConversationMessages(
      { id: `human-${Date.now()}`, origin: "human", text: trimmed },
      { id: `ai-${Date.now()}`, origin: result.accepted ? "ai" : "system", text: result.human_message || result.reason || "A Dashboard Gateway nem adott választ.", attribution },
    );
    if (result.accepted && (settings.autoSpeakResponses || chatMode === "talk") && result.human_message) {
      try {
        await activeDashboardGateway().readResponse(result.human_message, { voiceName: locale === "hu-HU" ? settings.voiceHungarian : settings.voiceEnglish, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
      } catch (error) {
        const reason = error instanceof Error ? error.message : "A hangos válasz nem indítható el.";
        appendConversationMessages({ id: `speech-error-${Date.now()}`, origin: "system", text: `Hangkimeneti hiba: ${reason}`, attribution: "RENDSZER" });
      }
    }
    setMessage("");
    setAnnouncement(result.preview ? (locale === "hu-HU" ? "Az előnézeti üzenet elküldve." : "Preview message sent.") : (locale === "hu-HU" ? "Az üzenet a Core Gatewayhez került." : "Message sent to the Core Gateway."));
  };

  const prepareDictation = async () => {
    setChatMode("dictate");
    setDictationBusy(true);
    setDictationDecisionId(null);
    try {
      const catalog = await activeDashboardGateway().getDictationStatus();
      const result = await activeDashboardGateway().proposeDictation(catalog.preferred_locale || "hu_HU");
      if (result.status !== "proposed") throw new Error(result.human_message || result.reason || "A diktálás nem készíthető elő.");
      setDictationStatus("Hallgatlak…");
      const transcript = await transcribeBrowserSpeechOnce("hu-HU");
      setMessage(transcript);
      setDictationStatus("A diktálás elkészült. Ellenőrizd és szerkeszd küldés előtt.");
    } catch (error) {
      setDictationStatus(error instanceof Error ? error.message : "A diktálás nem érhető el.");
    } finally { setDictationBusy(false); }
  };

  const startDictation = async () => {
    if (!dictationDecisionId) return;
    setDictationBusy(true);
    try {
      const result = await activeDashboardGateway().approveDictation(dictationDecisionId);
      if (result.draft?.text) setMessage(result.draft.text);
      setDictationDecisionId(null);
      setDictationStatus(result.human_message || result.reason || "A diktálás lezárult.");
    } catch (error) {
      setDictationStatus(error instanceof Error ? error.message : "A diktálás nem sikerült.");
    } finally { setDictationBusy(false); }
  };

  const submitRecognizedConversation = async (text: string) => {
    const route = providerRoute(providerOptions, providerId);
    browserConversation.current?.pause();
    setVoicePhase("processing");
    setVoiceSessionStatus("Feldolgozás…");
    try {
      const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "communication", {
        message: text,
        mode: "conversation",
        conversation_id: conversationId,
        ...(providerId && model ? { provider_id: providerId, model, approve_remote_transmission: route === "remote" && (remoteApproved || readRemoteConsentSession()) } : {}),
      }));
      const answer = result.human_message || result.reason || "A Dashboard Gateway nem adott választ.";
      const attribution = result.response_origin === "provider_assisted"
        ? `ALL-is-One · ${(result.provider_id || providerId || "AI provider").toUpperCase()} KÖZREMŰKÖDÉSÉVEL`
        : "ALL-is-One · HELYI";
      appendConversationMessages(
        { id: `browser-voice-human-${Date.now()}`, origin: "human", text },
        { id: `browser-voice-answer-${Date.now()}`, origin: result.accepted ? "ai" : "system", text: answer, attribution },
      );
      if (result.accepted && answer) {
        setVoicePhase("speaking");
        setVoiceSessionStatus("Válaszolok…");
        await activeDashboardGateway().readResponse(answer, { voiceName: locale === "hu-HU" ? settings.voiceHungarian : settings.voiceEnglish, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
      }
    } catch (error) {
      const reason = error instanceof Error ? error.message : "A hangos válasz nem indítható el.";
      appendConversationMessages({ id: `browser-voice-error-${Date.now()}`, origin: "system", text: `Hangkimeneti hiba: ${reason}`, attribution: "RENDSZER" });
      setVoicePhase("error");
      setVoiceSessionStatus(reason);
    } finally {
      browserConversation.current?.resume();
    }
    if (browserConversation.current) {
      setVoicePhase("listening");
      setVoiceSessionStatus("Hallgatlak…");
    }
  };

  const prepareVoiceSession = async () => {
    setChatMode("talk");
    const selectedRoute = providerRoute(providerOptions, providerId);
    if (selectedRoute === "remote" && !remoteApproved) {
      const granted = ensureRemoteConsentSession(
        locale === "hu-HU"
          ? "A Beszélgetés mód folyamatosan küldheti a felismert mondatokat a kiválasztott távoli AI-szolgáltatónak ebben a munkamenetben. Engedélyezed?"
          : "Conversation mode may continuously send recognized utterances to the selected remote AI provider during this session. Allow it?",
      );
      if (!granted) {
        setVoicePhase("paused");
        setVoiceSessionStatus(locale === "hu-HU" ? "A Beszélgetés mód nem indult el távoli AI-engedély nélkül." : "Conversation mode did not start without remote AI consent.");
        return;
      }
      setRemoteApproved(true);
    }
    try {
      const current = await activeDashboardGateway().getVoiceSession();
      const prepared = current.session && !["stopped", "expired"].includes(current.status)
        ? current
        : await activeDashboardGateway().prepareVoiceSession(1800);
      const sessionId = prepared.session?.session_id;
      if (!sessionId) throw new Error(prepared.human_message || prepared.reason || "A hangmunkamenet nem készíthető elő.");
      const active = prepared.status === "active" ? prepared : await activeDashboardGateway().transitionVoiceSession(sessionId, "active");
      setVoiceSessionId(sessionId);
      setVoiceSessionState(active.status);
      browserConversation.current?.stop();
      browserConversation.current = startBrowserConversation(
        (text) => { setVoicePhase("recognizing"); setVoiceSessionStatus("Felismerés…"); void submitRecognizedConversation(text).catch((error) => { setVoicePhase("error"); setVoiceSessionStatus(error instanceof Error ? error.message : "A felismert mondat nem küldhető el."); }); },
        (status) => { setVoicePhase(status.includes("hallgatlak") ? "listening" : status.includes("szünetel") ? "paused" : status.includes("leállt") ? "idle" : "error"); setVoiceSessionStatus(status); },
      );
    } catch (error) { setVoicePhase("error"); setVoiceSessionStatus(error instanceof Error ? error.message : "A hangmunkamenet nem érhető el."); }
  };

  const transitionVoiceSession = async (target: "active" | "paused" | "stopped") => {
    if (!voiceSessionId) return;
    try {
      if (target === "stopped") await activeDashboardGateway().stopResponse();
      const result = await activeDashboardGateway().transitionVoiceSession(voiceSessionId, target);
      if (target === "paused") browserConversation.current?.pause();
      if (target === "active") browserConversation.current?.resume();
      if (target === "stopped") { browserConversation.current?.stop(); browserConversation.current = null; }
      setVoicePhase(target === "active" ? "listening" : target === "paused" ? "paused" : "idle");
      setVoiceSessionState(result.status);
      setVoiceSessionStatus(result.human_message || result.reason || "A hangmunkamenet állapota nem változott.");
      if (result.status === "stopped" || result.status === "expired") setVoiceSessionId(null);
    } catch (error) { setVoicePhase("error"); setVoiceSessionStatus(error instanceof Error ? error.message : "A hangmunkamenet nem vezérelhető."); }
  };

  useEffect(() => {
    if (!voiceSessionId || voiceSessionState !== "active" || dashboardCollapsed) return;
    let cancelled = false;
    const consume = async () => {
      if (voicePollBusy.current || cancelled) return;
      voicePollBusy.current = true;
      try {
        const drained = await activeDashboardGateway().drainVoiceSegments(voiceSessionId);
        for (const item of drained.segments.filter((entry) => entry.final)) {
          if (cancelled) break;
          const route = providerRoute(providerOptions, providerId);
          const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "communication", {
            message: item.text, mode: "conversation",
            conversation_id: conversationId,
            ...(providerId && model ? { provider_id: providerId, model, approve_remote_transmission: route === "remote" && (remoteApproved || readRemoteConsentSession()) } : {}),
          }));
          const answer = result.human_message || result.reason || "A Dashboard Gateway nem adott választ.";
          const attribution = result.response_origin === "provider_assisted" ? `ALL-is-One · ${(result.provider_id || providerId || "AI provider").toUpperCase()} KÖZREMŰKÖDÉSÉVEL` : "ALL-is-One · HELYI";
          appendConversationMessages(
            { id: `voice-human-${item.sequence}-${Date.now()}`, origin: "human", text: item.text },
            { id: `voice-answer-${item.sequence}-${Date.now()}`, origin: result.accepted ? "ai" : "system", text: answer, attribution },
          );
          if (result.accepted && answer) {
            const paused = await activeDashboardGateway().transitionVoiceSession(voiceSessionId, "paused");
            setVoiceSessionState(paused.status); setVoiceSessionStatus("Az ALL-is-One válaszol; a mikrofon szünetel.");
            await activeDashboardGateway().readResponse(answer, { voiceName: locale === "hu-HU" ? settings.voiceHungarian : settings.voiceEnglish, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
            const current = await activeDashboardGateway().getVoiceSession();
            if (current.status === "paused") {
              const resumed = await activeDashboardGateway().transitionVoiceSession(voiceSessionId, "active");
              setVoiceSessionState(resumed.status); setVoiceSessionStatus(resumed.human_message);
            }
          }
        }
      } catch (error) {
        if (!cancelled) setVoiceSessionStatus(error instanceof Error ? error.message : "A folyamatos hangátirat nem érhető el.");
      } finally { voicePollBusy.current = false; }
    };
    void consume();
    const timer = window.setInterval(() => void consume(), 900);
    return () => { cancelled = true; window.clearInterval(timer); };
  }, [conversationId, dashboardCollapsed, locale, model, providerId, providerOptions, remoteApproved, settings.voiceEnglish, settings.voiceHungarian, settings.voicePitch, settings.voiceRate, settings.voiceVolume, voiceSessionId, voiceSessionState]);

  const openSurface = (id: string, title: string) => {
    setWindowSequence((value) => value + 1);
    setAnnouncement(`${title} ablak megnyitva vagy előtérbe hozva.`);
    setWindows((current) => {
      const existing = current.find((item) => item.id === id);
      if (existing) return current.map((item) => item.id === id ? { ...item, minimized: false, z: windowSequence + 1 } : item);
      return [...current, { id, title, x: 58 + current.length * 34, y: 46 + current.length * 30, width: 590, height: 480, minimized: false, maximized: false, dock: "none", z: windowSequence + 1 }];
    });
  };

  const openWindow = (key: (typeof navigationKeys)[number]) => openSurface(key, copy[key as MessageKey]);

  const beginWindowAction = (event: ReactPointerEvent, item: ShellWindow, mode: ResizeMode) => {
    if (item.maximized || item.dock !== "none") return;
    event.preventDefault();
    event.stopPropagation();
    setWindowSequence((value) => value + 1);
    setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, z: windowSequence + 1 } : entry));
    windowAction.current = { id: item.id, mode, startX: event.clientX, startY: event.clientY, x: item.x, y: item.y, width: item.width, height: item.height };
  };

  function toggleMaximize(id: string, force = false) {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    setWindows((current) => current.map((item) => {
      if (item.id !== id) return item;
      if (item.maximized && !force && item.previousGeometry) return { ...item, ...item.previousGeometry, maximized: false, dock: "none", previousGeometry: undefined };
      if (force && item.maximized) return item;
      return { ...item, previousGeometry: { x: item.x, y: item.y, width: item.width, height: item.height }, x: 8, y: 8, width: width - 16, height: height - 16, maximized: true, dock: "none" };
    }));
  }

  function dockWindow(id: string, dock: Exclude<DockMode, "none">) {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    const isLeft = dock.includes("left");
    const isRight = dock.includes("right");
    const isQuarter = dock.includes("top") || dock.includes("bottom");
    setWindows((current) => current.map((item) => item.id === id ? {
      ...item,
      previousGeometry: item.dock === "none" && !item.maximized ? { x: item.x, y: item.y, width: item.width, height: item.height } : item.previousGeometry,
      x: isLeft ? 8 : isRight ? width / 2 + 4 : item.x,
      y: dock.includes("bottom") ? height / 2 + 4 : 8,
      width: width / 2 - 12,
      height: isQuarter ? height / 2 - 12 : height - 16,
      dock, maximized: false,
    } : item));
  }

  const restoreGeometry = (id: string) => setWindows((current) => current.map((item) => item.id === id && item.previousGeometry ? { ...item, ...item.previousGeometry, dock: "none", maximized: false, previousGeometry: undefined } : item));
  const resetLayout = () => {
    window.localStorage.removeItem("all-is-one-shell-layout-v1");
    setWindows([]);
    setResetConfirm(false);
    setUserMenuOpen(false);
    setWindowMenuOpen(false);
    setAnnouncement("Az ablakelrendezés alaphelyzetbe állt.");
  };

  const shutdownRuntime = async () => {
    const result = await activeDashboardGateway().shutdownRuntime();
    setAnnouncement(result.human_message || result.reason || "A leállítási kérés elküldve.");
  };

  const restoreDashboard = () => {
    const url = new URL(window.location.href);
    url.searchParams.delete("surface");
    window.history.replaceState({}, "", url);
    setView("static");
    setDashboardCollapsed(false);
    setWidgetVisible(false);
  };

  const restoreStoredLayout = () => {
    const stored = window.localStorage.getItem("all-is-one-shell-layout-v1");
    if (!stored) return false;
    const parsed = (JSON.parse(stored) as ShellWindow[]).filter((item) => item.id && item.title);
    setWindows(parsed.map((item) => fitGeometry(item)));
    return true;
  };

  async function applyControlInstruction(instruction: DashboardControlInstruction) {
    const gateway = activeDashboardGateway();
    const baseOutcome = {
      instruction_id: instruction.instruction_id,
      intent_name: instruction.intent_name,
      target: instruction.target,
      observed_at: new Date().toISOString(),
    };
    if (instruction.status === "confirmation_required") {
      await gateway.reportControlOutcome({ ...baseOutcome, state: "confirmation_required" });
      window.sessionStorage.setItem(pendingControlStorageKey, JSON.stringify(instruction));
      setPendingControlConfirmation(instruction);
      setResetConfirm(true);
      setAnnouncement(`${instruction.human_message} A változtatás csak a látható megerősítés után történhet meg.`);
      await announceSystemAction("A művelethez jóváhagyás szükséges.", "The action requires approval.");
      return;
    }
    try {
      const effect = planDashboardControl(instruction);
      if (effect.kind === "surface") {
        if (effect.target === "widget") {
          setWidgetVisible(true);
          setDashboardCollapsed(true);
        } else {
          restoreDashboard();
          if (effect.target === "orbital" || effect.target === "static") setView(effect.target);
        }
      } else if (effect.kind === "window") {
        if (effect.operation === "open") openSurface(effect.target, copy[effect.target as MessageKey] || effect.target);
        if (effect.operation === "close") setWindows((current) => current.filter((item) => item.id !== effect.target));
        if (effect.operation === "minimize") setWindows((current) => current.map((item) => item.id === effect.target ? { ...item, minimized: true } : item));
        if (effect.operation === "restore") setWindows((current) => current.map((item) => item.id === effect.target ? { ...item, minimized: false } : item));
      } else if (effect.kind === "layout") {
        if (effect.operation === "restore" && !restoreStoredLayout()) throw new Error("Nincs mentett Dashboard-elrendezés.");
        if (effect.operation === "reset") resetLayout();
      } else {
        setChatMode(effect.mode === "conversation" ? "talk" : effect.mode);
        setChatOpen(true);
      }
      await gateway.reportControlOutcome({ ...baseOutcome, state: "applied" });
      window.sessionStorage.removeItem(pendingControlStorageKey);
      setAnnouncement(instruction.human_message);
      await announceSystemAction("A kért felületi művelet befejeződött.", "The requested interface action is complete.");
    } catch (error) {
      const reason = error instanceof Error ? error.message : "A felületi utasítás alkalmazása sikertelen.";
      await gateway.reportControlOutcome({ ...baseOutcome, state: "failed", reason });
      setAnnouncement(reason);
      await announceSystemAction("A felületi művelet nem sikerült.", "The interface action failed.");
    }
  }

  async function confirmResetLayout() {
    if (!pendingControlConfirmation) {
      resetLayout();
      return;
    }
    if (controlConfirmationBusy) return;
    setControlConfirmationBusy(true);
    try {
      const result = await activeDashboardGateway().confirmControlInstruction(pendingControlConfirmation.instruction_id);
      if (!result.control) throw new Error(result.reason || "A Core nem adott végrehajtható felületi utasítást.");
      setPendingControlConfirmation(null);
      setResetConfirm(false);
      await applyControlInstruction(result.control);
    } catch (error) {
      const reason = error instanceof Error ? error.message : "A felületi megerősítés sikertelen.";
      if (/expired|consumed|unknown/i.test(reason)) {
        window.sessionStorage.removeItem(pendingControlStorageKey);
        setPendingControlConfirmation(null);
        setResetConfirm(false);
        setAnnouncement("A megerősítési kérés lejárt vagy már lezárult. Nem történt változtatás.");
      } else setAnnouncement(reason);
    } finally {
      setControlConfirmationBusy(false);
    }
  }

  async function cancelResetLayout() {
    if (!pendingControlConfirmation) {
      setResetConfirm(false);
      return;
    }
    const instruction = pendingControlConfirmation;
    if (controlConfirmationBusy) return;
    setControlConfirmationBusy(true);
    try {
      await activeDashboardGateway().reportControlOutcome({
        instruction_id: instruction.instruction_id,
        intent_name: instruction.intent_name,
        target: instruction.target,
        state: "rejected",
        observed_at: new Date().toISOString(),
        reason: "A felhasználó a látható Dashboard-megerősítésnél megszakította a kérést.",
      });
      window.sessionStorage.removeItem(pendingControlStorageKey);
      setPendingControlConfirmation(null);
      setResetConfirm(false);
      setAnnouncement("Az elrendezés alaphelyzetbe állítását megszakítottad. Nem történt változtatás.");
      await announceSystemAction("A műveletet megszakítottad.", "The action was cancelled.");
    } catch (error) {
      setAnnouncement(error instanceof Error ? error.message : "A felületi elutasítás rögzítése sikertelen.");
    } finally {
      setControlConfirmationBusy(false);
    }
  }

  return (
    <main className={`dashboard-shell sidebar-${sidebarMode} view-${view} ${dashboardCollapsed ? "widget-only" : ""} ${presentation.className}`} style={presentation.style}>
      <a className="skip-link" href="#main-workspace">{copy.workspace}</a>
      <header className="global-header">
        <div className="brand-block">
          <button aria-label={copy.sidebarToggle} className="icon-button sidebar-toggle" onClick={() => setSidebarMode((value) => value === "open" ? "compact" : "open")} type="button">☰</button>
          <div className="user-hub">
            <button aria-expanded={userMenuOpen} aria-haspopup="menu" className="user-hub-button" onClick={() => setUserMenuOpen((value) => !value)} type="button"><span>G</span><b>Gábor</b><small>⌄</small></button>
            {userMenuOpen && <section className="user-hub-menu" role="menu">
              <header><span>G</span><div><strong>Gábor</strong><small>{copy.sessionActive} · {copy.dataLocal}</small></div><i /></header>
              <div className="user-menu-group"><p>SZEMÉLYES</p><button onClick={() => { setUserMenuOpen(false); openWindow("owner"); }} role="menuitem" type="button"><span>●</span><div><strong>{copy.owner}</strong><small>Profil, azonosság és munkamenet</small></div><b>›</b></button><button onClick={() => setLocale((value) => value === "hu-HU" ? "en-US" : "hu-HU")} role="menuitem" type="button"><span>文</span><div><strong>{copy.language}</strong><small>{locale}</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openWindow("settings"); }} role="menuitem" type="button"><span>◐</span><div><strong>Megjelenés és felület</strong><small>Téma, betűméret és Dashboard</small></div><b>›</b></button></div>
              <div className="user-menu-group"><p>RENDSZER</p><button onClick={() => { setUserMenuOpen(false); openWindow("settings"); }} role="menuitem" type="button"><span>⚙</span><div><strong>{copy.settings}</strong><small>Rendszer, hang és szolgáltatók</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openSurface("security", "Biztonsági központ"); }} role="menuitem" type="button"><span>◇</span><div><strong>Biztonság és adatvédelem</strong><small>Engedélyek és adatút</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openWindow("system"); }} role="menuitem" type="button"><span>◎</span><div><strong>Rendszer és diagnosztika</strong><small>Állapot, naplók és környezet</small></div><b>›</b></button></div>
              <footer><button onClick={() => setResetConfirm(true)} type="button">Elrendezés alaphelyzetbe állítása</button><button className="danger" onClick={() => void shutdownRuntime()} type="button">ALL-is-One leállítása</button><span>{copy.preview}</span></footer>
            </section>}
          </div>
          <div><strong aria-label={copy.appName} className="brand-wordmark"><span>ALL</span><span>-is-</span><span>One</span></strong><small>{copy.theme}</small></div>
          <span className="origin-badge">{copy.preview}</span>
        </div>
        <div aria-label="Nézet" className="view-switch" role="group">
          <button aria-pressed={view === "static"} onClick={() => setView("static")} type="button">▦ <span>{copy.viewStatic}</span></button>
          <button aria-pressed={view === "orbital"} onClick={() => setView("orbital")} type="button">◎ <span>{copy.viewOrbital}</span></button>
        </div>
        <div className="core-status" title={`${copy.sessionActive} · ${copy.dataLocal}`}><i /><span><strong>{copy.coreReady}</strong><small>{copy.sessionActive} · {copy.dataLocal}</small></span></div>
        <label className="command-field" data-shortcut="Parancspaletta · ⌘/Ctrl K"><span>⌕</span><input id="command-input" aria-keyshortcuts="Meta+K Control+K" aria-label={copy.command} onChange={(event) => { setCommandQuery(event.target.value); setCommandPaletteOpen(true); }} onFocus={() => setCommandPaletteOpen(true)} placeholder={copy.command} value={commandQuery} /><kbd>⌘ K</kbd></label>
        <TimelineContextUtilities locale={locale} />
        <div className="header-actions">
          {!chatOpen && <button aria-keyshortcuts="Meta+L Control+L" aria-label={copy.expandChat} className="chat-reopen-button" data-shortcut="Chat megnyitása · ⌘/Ctrl L" onClick={() => setChatOpen(true)} title={copy.expandChat} type="button"><span>◌</span><b>Chat</b></button>}
          <button aria-label="Dashboard összecsukása Widget nézetbe" aria-pressed={dashboardCollapsed} className="widget-launcher" onClick={() => { setWidgetVisible(true); setDashboardCollapsed(true); }} type="button"><Image alt="" height={20} src="/all-is-one-icon.png" unoptimized width={20} /><span>Widget</span></button>
          <div className="window-menu-wrap"><button aria-expanded={windowMenuOpen} aria-haspopup="menu" className="window-center-button" onClick={() => setWindowMenuOpen((value) => !value)} title="Ablakkezelés" type="button"><span>□</span><b>Ablakok</b></button>{windowMenuOpen && <div className="window-global-menu" role="menu"><p>ABLAKKEZELÉS</p><button onClick={() => { setWindows((current) => current.map((item) => ({ ...item, minimized: false }))); setWindowMenuOpen(false); setAnnouncement("Minden ablak megjelent."); }} role="menuitem" type="button"><span>□</span><div><strong>Minden ablak megjelenítése</strong><small>Minimalizált panelek visszaállítása</small></div></button><button onClick={() => { setWindows((current) => current.map((item) => ({ ...item, minimized: true }))); setWindowMenuOpen(false); setAnnouncement("Minden ablak az Ablakpolcra került."); }} role="menuitem" type="button"><span>−</span><div><strong>Minden ablak elrejtése</strong><small>Panelek áthelyezése az Ablakpolcra</small></div></button><button onClick={() => { setWindowMenuOpen(false); setResetConfirm(true); }} role="menuitem" type="button"><span>↺</span><div><strong>Elrendezés alaphelyzetbe állítása</strong><small>Mentett geometria és nyitott ablakok törlése</small></div></button></div>}</div>
          <button aria-keyshortcuts="Meta+Shift+A Control+Shift+A" className="header-action approval-action" data-shortcut="Jóváhagyások · ⌘/Ctrl Shift A" onClick={() => setApprovalReviewOpen(true)} title={copy.approvals} type="button"><span>◇</span><b>2</b></button>
          <button aria-expanded={notificationCenterOpen} className="header-action" onClick={() => setNotificationCenterOpen((value) => !value)} title={copy.notifications} type="button"><span>♢</span><i /></button>
          <button className="connection-pill" title={copy.connection} type="button"><i /> <span>{copy.connection}</span></button>
        </div>
      </header>

      {commandPaletteOpen && <div className="command-palette-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) setCommandPaletteOpen(false); }}><section aria-label="Parancspaletta" className="command-palette" role="dialog"><header><span>⌕</span><input aria-label="Parancs keresése" autoFocus onChange={(event) => setCommandQuery(event.target.value)} placeholder="Felület vagy parancs keresése…" value={commandQuery} /><kbd>ESC</kbd></header><p>FELÜLETEK</p><div>{navigationKeys.filter((key) => copy[key as MessageKey].toLocaleLowerCase(locale).includes(commandQuery.toLocaleLowerCase(locale))).map((key) => <button key={key} onClick={() => { openWindow(key); setActiveNav(key); setCommandPaletteOpen(false); setCommandQuery(""); }} type="button"><span>{navIcons[key]}</span><div><strong>{copy[key as MessageKey]}</strong><small>Megnyitás lebegő PREVIEW ablakban</small></div><kbd>↵</kbd></button>)}</div><footer><span>↑↓ navigáció</span><span>↵ megnyitás</span><span>ESC bezárás</span></footer></section></div>}

      {notificationCenterOpen && <aside aria-label={copy.notifications} className="notification-center"><header><div><p className="eyebrow">HELYI KÖZPONT</p><h2>{copy.notifications}</h2></div><button aria-label="Bezárás" onClick={() => setNotificationCenterOpen(false)} type="button">×</button></header><div className="notification-filter"><button aria-pressed="true" type="button">Mind</button><button type="button">Rendszer</button><button type="button">Feladatok</button></div><article className="unread"><span>◇</span><div><strong>Két jóváhagyás vár döntésre</strong><p>Ellenőrizd a célokat, a kockázatot és az adatútvonalat.</p><small>PREVIEW · most</small></div><button onClick={() => { setApprovalReviewOpen(true); setNotificationCenterOpen(false); }} type="button">Megnyitás</button></article><article><span>✓</span><div><strong>A helyi diagnosztika elkészült</strong><p>A felületi ellenőrzés nem talált kritikus hibát.</p><small>PREVIEW · 12 perce</small></div></article><article><span>◎</span><div><strong>A rendszer készen áll</strong><p>A munkamenet aktív, az adatút helyi.</p><small>PREVIEW · 28 perce</small></div></article><footer><button onClick={() => { openWindow("activity"); setNotificationCenterOpen(false); }} type="button">Teljes aktivitás megnyitása</button></footer></aside>}

      <aside className="global-sidebar" aria-label={copy.navigation}>
        <div className="sidebar-section-label">{copy.favorites}</div>
        <nav>
          {navigationKeys.filter((key) => key !== "owner" && key !== "settings").map((key, index) => (
            <button aria-current={activeNav === key ? "page" : undefined} aria-label={copy[key as MessageKey]} className={activeNav === key ? "active" : ""} key={key} onClick={() => { setActiveNav(key); openWindow(key); }} title={copy[key as MessageKey]} type="button">
              <span>{navIcons[key]}</span><b>{copy[key as MessageKey]}</b>{key === "approvals" && <em>2</em>}{index === 0 && <i />}
            </button>
          ))}
        </nav>
        <div className="sidebar-footer">
          <button onClick={() => setLocale((value) => value === "hu-HU" ? "en-US" : "hu-HU")} title={copy.language} type="button"><span>文</span><b>{locale}</b></button>
          <small>Shell · Batch A</small>
        </div>
      </aside>

      <section className="main-workspace" id="main-workspace" tabIndex={-1}>
        {view === "static" ? <StaticWorkspace copy={copy} snapshot={dashboardSnapshot} /> : <OrbitalSceneSlot copy={copy} />}
      </section>

      <section className="window-layer" aria-label="Megnyitott ablakok">
        {windows.filter((item) => !item.minimized).map((item) => <article className={`shell-window ${item.maximized ? "maximized" : ""} dock-${item.dock}`} key={item.id} style={{ left: item.x, top: item.y, width: item.width, height: item.height, zIndex: item.z }} onPointerDown={() => { setWindowSequence((value) => value + 1); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, z: windowSequence + 1 } : entry)); }}>
          <header onDoubleClick={() => toggleMaximize(item.id)} onPointerDown={(event) => beginWindowAction(event, item, "move")}>
            <span>{navIcons[item.id as keyof typeof navIcons]}</span><div><strong>{item.title}</strong><small>{copy.preview} · {copy.updated}</small></div>
            <button aria-label={item.dock === "none" ? "Dokkolás" : "Dokkolás feloldása"} onClick={(event) => { event.stopPropagation(); if (item.dock === "none") dockWindow(item.id, "right"); else restoreGeometry(item.id); }} onPointerDown={(event) => event.stopPropagation()} type="button">◫</button>
            <button aria-label="Minimalizálás" onClick={(event) => { event.stopPropagation(); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: true } : entry)); }} onPointerDown={(event) => event.stopPropagation()} type="button">−</button>
            <button aria-label={item.maximized ? "Visszaállítás" : "Maximalizálás"} onClick={(event) => { event.stopPropagation(); toggleMaximize(item.id); }} onPointerDown={(event) => event.stopPropagation()} type="button">{item.maximized ? "❐" : "□"}</button>
            <button aria-label="Bezárás" onClick={(event) => { event.stopPropagation(); setWindows((current) => current.filter((entry) => entry.id !== item.id)); }} onPointerDown={(event) => event.stopPropagation()} type="button">×</button>
          </header>
          <div className="shell-window-content"><PreviewWindowContent onOpenApprovalReview={() => setApprovalReviewOpen(true)} snapshot={dashboardSnapshot} surfaceId={item.id} /></div>
          {(["n", "e", "s", "w", "ne", "se", "sw", "nw"] as ResizeMode[]).map((mode) => <i aria-hidden="true" className={`resize-handle resize-${mode}`} key={mode} onPointerDown={(event) => beginWindowAction(event, item, mode)} />)}
        </article>)}
      </section>

      {widgetVisible && <DashboardWidget onClose={restoreDashboard} onOpenDashboard={restoreDashboard} onShutdown={() => void shutdownRuntime()} voiceSurfaceActive={dashboardCollapsed} />}

      {snapTarget && <div aria-hidden="true" className={`snap-preview snap-${snapTarget}`}><span /></div>}

      {windows.some((item) => item.minimized) && <div className="window-shelf">{windows.filter((item) => item.minimized).map((item) => <div className="shelf-item" key={item.id}>
        <button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); setAnnouncement(`${item.title} ablak visszaállt.`); }} type="button"><span>{navIcons[item.id as keyof typeof navIcons]}</span>{item.title}</button>
        <button aria-expanded={shelfMenu === item.id} aria-label={`${item.title} műveletei`} className="shelf-menu-toggle" onClick={() => setShelfMenu((current) => current === item.id ? null : item.id)} type="button">•••</button>
        {shelfMenu === item.id && <div className="shelf-menu" role="menu"><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); }} role="menuitem" type="button">Visszaállítás</button><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); dockWindow(item.id, "left"); }} role="menuitem" type="button">Dokkolás balra</button><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); dockWindow(item.id, "right"); }} role="menuitem" type="button">Dokkolás jobbra</button><button className="danger" onClick={() => { setShelfMenu(null); setWindows((current) => current.filter((entry) => entry.id !== item.id)); }} role="menuitem" type="button">Bezárás</button></div>}
      </div>)}</div>}

      {resetConfirm && <div className="reset-modal-backdrop"><section aria-labelledby="reset-layout-title" aria-modal="true" aria-busy={controlConfirmationBusy} className="reset-modal" role="dialog"><span>↺</span><p className="eyebrow">HELYI ELRENDEZÉS</p><h2 id="reset-layout-title">Ablakelrendezés alaphelyzetbe állítása?</h2><p>Minden nyitott ablak bezárul, a mentett helyek és méretek törlődnek. Rendszer- vagy személyes adat nem változik.</p><div><button autoFocus disabled={controlConfirmationBusy} onClick={() => void cancelResetLayout()} type="button">Mégse</button><button className="primary" disabled={controlConfirmationBusy} onClick={() => void confirmResetLayout()} type="button">{controlConfirmationBusy ? "Feldolgozás…" : "Alaphelyzetbe állítás"}</button></div></section></div>}

      {approvalReviewOpen && <div className="reset-modal-backdrop"><section aria-labelledby="approval-review-title" aria-modal="true" className="approval-review-modal" role="dialog"><header><span>◇</span><div><p className="eyebrow">JÓVÁHAGYÁSI REVIEW · PREVIEW</p><h2 id="approval-review-title">Távoli szolgáltató használata</h2></div></header><div className="approval-risk"><span>KÖZEPES KOCKÁZAT</span><strong>Felhasználói döntés szükséges</strong></div><dl><div><dt>Cél</dt><dd>Dokumentum tartalmi összefoglalása</dd></div><div><dt>Adatút</dt><dd>Helyi → távoli AI-szolgáltató</dd></div><div><dt>Hatókör</dt><dd>Egy kijelölt dokumentum, egyszeri hozzáférés</dd></div><div><dt>Megőrzés</dt><dd>Nincs tartós távoli tárolás jelezve</dd></div></dl><p className="approval-note">Ez egy felületi PREVIEW. A gombok nem engedélyeznek és nem indítanak valós műveletet.</p><footer><button autoFocus onClick={() => setApprovalReviewOpen(false)} type="button">Elutasítás</button><button onClick={() => { setApprovalReviewOpen(false); setAnnouncement("A PREVIEW jóváhagyási döntés helyben rögzítve."); }} type="button">Jóváhagyás előnézete</button></footer></section></div>}

      {chatOpen && <section className="communication-dock open" aria-label={copy.conversation} style={chatStyle}>
        <div className="chat-status-row">
          <span><i /> {copy.chatContext}</span><span>{providerId && model ? `${providerId} · ${model}` : copy.chatModel}</span><span>● {providerRoute(providerOptions, providerId) === "remote" ? "Távoli adatút" : copy.dataLocal}</span>
          {providerRoute(providerOptions, providerId) === "remote" && <label className="remote-consent"><input checked={remoteApproved} onChange={(event) => writeRemoteConsentSession(event.target.checked)} type="checkbox" /> Távoli AI engedélyezése ebben a munkamenetben</label>}
          <button aria-label="Beszélgetés másolása" onClick={() => { const transcript = chatHistory.map((item) => `${item.origin === "human" ? "Gábor" : item.attribution || "ALL-is-One"}: ${item.text}`).join("\n\n"); void navigator.clipboard.writeText(transcript).then(() => setAnnouncement("A beszélgetést a vágólapra másoltam.")).catch(() => setAnnouncement("A böngésző nem engedte a másolást; a beszélgetés szövege kézzel kijelölhető.")); }} title="Beszélgetés másolása" type="button">⧉</button>
          <button aria-label={chatOpen ? copy.collapseChat : copy.expandChat} onClick={() => setChatOpen((value) => !value)} type="button">{chatOpen ? "⌄" : "⌃"}</button>
        </div>
        {chatOpen && <><div aria-label="Beszélgetési előzmények" className="chat-preview-history" ref={chatHistoryRef} tabIndex={0}>{chatHistory.map((item) => <article className={`origin-${item.origin}`} key={item.id}><span>{item.origin === "human" ? "G" : item.origin === "ai" ? "✦" : "◎"}</span><div><small>{item.origin === "human" ? "GÁBOR" : item.origin === "ai" ? item.attribution || "ALL-is-One" : "RENDSZER"}</small><p>{item.text}</p></div></article>)}</div><div className="chat-compose">
          <div className="chat-modes" role="group" aria-label={copy.conversation}>
            {(["write", "dictate", "talk"] as ChatMode[]).map((mode) => <button aria-pressed={chatMode === mode} key={mode} onClick={() => mode === "dictate" ? void prepareDictation() : mode === "talk" ? void prepareVoiceSession() : setChatMode(mode)} type="button">{mode === "write" ? "⌨" : mode === "dictate" ? "◉" : "◌"} {copy[mode]}</button>)}
          </div>
          {chatMode === "dictate" && <div className="dictation-review"><span>{dictationStatus || "A diktálás külön jóváhagyás után indul; az átirat nem küldődik el automatikusan."}</span>{dictationDecisionId && <button disabled={dictationBusy} onClick={() => void startDictation()} type="button">{dictationBusy ? "Indítás…" : "Diktálás indítása"}</button>}</div>}
          {chatMode === "talk" && <div className="dictation-review voice-progress" data-phase={voicePhase} role="status"><span className="voice-progress-indicator" aria-hidden="true" /><span>{voiceSessionStatus || `Hangmunkamenet: ${voiceSessionState}.`}</span><div>{voiceSessionState === "prepared" && <button onClick={() => void transitionVoiceSession("active")} type="button">Aktiválás</button>}{voiceSessionState === "active" && <button onClick={() => void transitionVoiceSession("paused")} type="button">Szünet</button>}{voiceSessionState === "paused" && <button onClick={() => void transitionVoiceSession("active")} type="button">Folytatás</button>}{voiceSessionId && <button onClick={() => void transitionVoiceSession("stopped")} type="button">Leállítás</button>}</div></div>}
          <label><textarea id="chat-input" onChange={(event) => setMessage(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); void submitMessage(); } }} placeholder={copy.chatPlaceholder} rows={view === "orbital" ? chatLineCount : 1} value={message} /><span>⌘ ↵</span></label>
          <button className="send-button" disabled={!message.trim()} onClick={() => void submitMessage()} type="button"><span>{copy.send}</span> ↑</button>
        </div></>}
      </section>}
      <div aria-live="polite" className="sr-only">{announcement}</div>
    </main>
  );
}

function StaticWorkspace({ copy, snapshot }: { copy: Record<MessageKey, string>; snapshot: DashboardSnapshot | null }) {
  const monitorDomain = snapshot?.domains.find((item) => item.id === "monitors");
  const metrics = Array.isArray(monitorDomain?.details.metrics) ? monitorDomain.details.metrics.filter((item): item is { metric_id: string; status: string; value: number | null; unit: string; details: Record<string, unknown> } => typeof item === "object" && item !== null && "metric_id" in item) : [];
  const headlineMetrics = metrics.filter((item) => ["cpu", "memory", "storage"].includes(item.metric_id));
  return <div className="static-dashboard">
    <section className="workspace-primary">
      <article className="hero-card panel">
        <div className="hero-copy"><p className="eyebrow">{copy.focus} · {copy.preview}</p><h1>{copy.welcome}</h1><p>{copy.welcomeDetail}</p><div className="hero-actions"><button type="button">{copy.reviewApprovals}<span>2</span></button><button type="button">{copy.openSystem} →</button></div></div>
        <div aria-label="ALL-is-One Föld és biztonsági gyűrű 3D előnézete" className="hero-earth-model" role="img"><CinematicEarthVisual state="working" widgetScale /></div>
      </article>
      <section className="summary-strip" aria-label={copy.systemSummary}>
        {[["◎", copy.runtime, copy.runtimeValue], ["✦", copy.provider, copy.providerValue], ["◇", copy.assurance, copy.assuranceValue]].map(([icon, label, value]) => <article className="panel" key={label}><span>{icon}</span><div><small>{label}</small><strong>{value}</strong><em>{copy.updated}</em></div></article>)}
      </section>
      <section className="task-panel panel"><header><div><p className="eyebrow">{copy.workspace}</p><h2>{copy.currentTasks}</h2></div><button type="button">{copy.viewAll} →</button></header><div className="task-list"><article><i className="task-progress">64%</i><div><strong>{copy.taskOne}</strong><small>{copy.taskOneState} · Batch A</small><span><b style={{ width: "64%" }} /></span></div><em>⋯</em></article><article><i className="task-orbital">◎</i><div><strong>{copy.taskTwo}</strong><small>{copy.taskTwoState}</small><span><b style={{ width: "38%" }} /></span></div><em>⋯</em></article></div></section>
    </section>
    <aside className="workspace-rail">
      <section className="decision-panel panel"><header><div><p className="eyebrow">{copy.approvals}</p><h2>{copy.pendingDecisions}</h2></div><span>2</span></header>{[copy.approvalOne, copy.approvalTwo].map((item, index) => <article key={item}><div><i>{index ? "✦" : "◇"}</i><span><strong>{item}</strong><small>{copy.riskMedium} · {copy.preview}</small></span></div><button type="button">{copy.inspect}</button></article>)}</section>
      <section className="monitor-panel panel"><header><p className="eyebrow">{copy.monitors}</p><span>● {monitorDomain?.origin === "live" ? "ÉLŐ" : "ISMERETLEN"}</span></header>{headlineMetrics.map((metric) => { const progress = metric.unit === "percent" && typeof metric.value === "number" ? Math.min(100, Math.max(0, metric.value)) : 0; const label = metric.metric_id === "cpu" ? "CPU" : metric.metric_id === "memory" ? "Memória" : "Tárhely"; return <article key={metric.metric_id}><div><span>{label}<small>{metric.status === "observed" ? "Helyi pillanatkép" : "Nincs elérhető mérés"}</small></span><strong>{metric.status === "observed" && typeof metric.value === "number" ? `${Math.round(metric.value)}%` : "—"}</strong></div><i><b style={{ width: `${progress}%` }} /></i></article>; })}{headlineMetrics.length === 0 && <article><div><span>Rendszerállapot<small>Az élő mérés nem érhető el</small></span><strong>—</strong></div><i><b style={{ width: "0%" }} /></i></article>}</section>
      <section className="activity-panel panel"><header><p className="eyebrow">{copy.recentActivity}</p><button type="button">→</button></header><ol><li><i /><div><span>{copy.activityOne}</span><small>2 perce</small></div></li><li><i /><div><span>{copy.activityTwo}</span><small>12 perce</small></div></li></ol></section>
    </aside>
  </div>;
}

function OrbitalSceneSlot({ copy }: { copy: Record<MessageKey, string> }) {
  return <section className="orbital-scene-slot" aria-label={copy.sceneReady}>
    <header><span className="origin-badge">{copy.preview}</span><div><p className="eyebrow">SCENE SLOT · READY</p><h1>{copy.sceneReady}</h1><p>{copy.sceneDetail}</p></div></header>
  </section>;
}
