"use client";

import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import { activeDashboardGateway, createDashboardIntent, type DashboardProviderOption } from "../dashboard-contract";
import { appendConversationMessages, conversationHistoryEvent, readConversationHistory, readConversationId, type ConversationSessionMessage } from "../conversation-session";
import { providerPreferenceEvent, providerRoute, resolveProviderPreference, type ProviderPreference } from "../provider-preference";
import { effectiveTheme, usePersonalization } from "../personalization";
import { startBrowserConversation, transcribeBrowserSpeechOnce, type BrowserConversationController } from "../browser-speech";
import { ensureRemoteConsentSession, readRemoteConsentSession, remoteConsentSessionEvent, writeRemoteConsentSession } from "../remote-consent-session";
import { TimelineWidgetVisual } from "../themes/TimelineUniverse";
import { QuietIntelligenceVisual, type QuietIntelligenceState } from "../themes/QuietIntelligence";
import "./widget.css";

type WidgetState = "idle" | "working" | "speaking";
type WidgetMode = "write" | "dictate" | "conversation";

export function DashboardWidget({ onClose, onOpenDashboard, onShutdown, voiceSurfaceActive }: { onClose: () => void; onOpenDashboard: () => void; onShutdown: () => void; voiceSurfaceActive: boolean }) {
  const { settings } = usePersonalization();
  const [state, setState] = useState<WidgetState>("working");
  const [mode, setMode] = useState<WidgetMode>("write");
  const [menuOpen, setMenuOpen] = useState(false);
  const [chatOpen, setChatOpen] = useState(false);
  const [hidden, setHidden] = useState(false);
  const [docked, setDocked] = useState(false);
  const [alwaysVisible, setAlwaysVisible] = useState(false);
  const [message, setMessage] = useState("");
  const [providerOptions, setProviderOptions] = useState<DashboardProviderOption[]>([]);
  const [providerId, setProviderId] = useState("");
  const [model, setModel] = useState("");
  const [remoteApproved, setRemoteApproved] = useState(readRemoteConsentSession);
  const [dictationDecisionId, setDictationDecisionId] = useState<string | null>(null);
  const [dictationStatus, setDictationStatus] = useState("");
  const [dictationBusy, setDictationBusy] = useState(false);
  const [voiceSessionId, setVoiceSessionId] = useState<string | null>(null);
  const [voiceSessionState, setVoiceSessionState] = useState("idle");
  const [voiceSessionStatus, setVoiceSessionStatus] = useState("");
  const [conversationId] = useState(readConversationId);
  const [history, setHistory] = useState<ConversationSessionMessage[]>(readConversationHistory);
  const historyRef = useRef<HTMLDivElement | null>(null);
  const [position, setPosition] = useState<{ x: number; y: number } | null>(null);
  const drag = useRef<{ x: number; y: number } | null>(null);
  const dragged = useRef(false);
  const voicePollBusy = useRef(false);
  const browserConversation = useRef<BrowserConversationController | null>(null);
  const quietState: QuietIntelligenceState = state === "speaking" ? "speaking" : dictationBusy ? "dictating" : voiceSessionState === "active" ? "listening" : state === "working" ? "processing" : "idle";

  useEffect(() => {
    const onHistory = (event: Event) => setHistory((event as CustomEvent<ConversationSessionMessage[]>).detail);
    window.addEventListener(conversationHistoryEvent, onHistory);
    return () => {
      window.removeEventListener(conversationHistoryEvent, onHistory);
      browserConversation.current?.stop();
      browserConversation.current = null;
    };
  }, []);

  useEffect(() => {
    const element = historyRef.current;
    if (element) element.scrollTop = element.scrollHeight;
  }, [history]);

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
    const timer = window.setTimeout(() => {
      try {
        const stored = window.localStorage.getItem("all-is-one-widget-layout-v1");
        if (stored) {
          const parsed = JSON.parse(stored) as { position?: { x: number; y: number }; docked?: boolean };
          if (parsed.position) setPosition(parsed.position);
          setDocked(Boolean(parsed.docked));
        }
      } catch { window.localStorage.removeItem("all-is-one-widget-layout-v1"); }
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  useEffect(() => {
    let active = true;
    void activeDashboardGateway().listProviders().then((options) => {
      if (!active) return;
      setProviderOptions(options);
      const preference = resolveProviderPreference(options);
      if (preference) { setProviderId(preference.provider_id); setModel(preference.model); }
    }).catch(() => undefined);
    return () => { active = false; };
  }, []);

  useEffect(() => {
    window.localStorage.setItem("all-is-one-widget-layout-v1", JSON.stringify({ position, docked }));
  }, [docked, position]);

  const startDrag = (event: ReactPointerEvent<HTMLButtonElement>) => {
    if (docked) return;
    const bounds = event.currentTarget.parentElement?.getBoundingClientRect();
    if (!bounds) return;
    drag.current = { x: event.clientX - bounds.left, y: event.clientY - bounds.top };
    dragged.current = false;
    event.currentTarget.setPointerCapture(event.pointerId);
  };

  const moveDrag = (event: ReactPointerEvent<HTMLButtonElement>) => {
    if (!drag.current || !event.currentTarget.hasPointerCapture(event.pointerId) || docked) return;
    dragged.current = true;
    setPosition({ x: Math.max(8, Math.min(window.innerWidth - 168, event.clientX - drag.current.x)), y: Math.max(68, Math.min(window.innerHeight - 168, event.clientY - drag.current.y)) });
  };

  const submit = async (recognizedText?: string) => {
    const value = (recognizedText ?? message).trim();
    if (!value) return;
    const route = providerRoute(providerOptions, providerId);
    const remoteConsent = route !== "remote" || remoteApproved || ensureRemoteConsentSession(
      "A kiválasztott AI-szolgáltató távoli. Engedélyezed, hogy az ALL-is-One ennek a Widget-munkamenetnek az üzeneteit elküldje a kiválasztott szolgáltatónak?",
    );
    if (!remoteConsent) {
      appendConversationMessages({ id: `widget-remote-consent-denied-${Date.now()}`, origin: "system", attribution: "RENDSZER", text: "A távoli AI-kapcsolat nem kapott munkamenet-engedélyt. Nem küldtem el az üzenetet." });
      return;
    }
    if (route === "remote" && !remoteApproved) setRemoteApproved(true);
    const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "widget", {
      message: value,
      mode,
      conversation_id: conversationId,
      ...(providerId && model ? { provider_id: providerId, model, approve_remote_transmission: route === "remote" && remoteConsent } : {}),
    }));
    const attribution = result.response_origin === "provider_assisted"
      ? `ALL-is-One · ${result.provider_id || providerId || "AI provider"} közreműködésével`
      : "ALL-is-One · helyi";
    const answer = result.human_message || result.reason || "A Dashboard Gateway nem adott választ.";
    appendConversationMessages(
      { id: `widget-human-${Date.now()}`, origin: "human", attribution: "Gábor", text: value },
      { id: `widget-answer-${Date.now()}`, origin: result.accepted ? "ai" : "system", attribution, text: answer },
    );
    if (result.accepted && (settings.autoSpeakResponses || mode === "conversation") && answer) {
      if (mode === "conversation") setVoiceSessionStatus("Válaszolok…");
      try {
        await activeDashboardGateway().readResponse(answer, { voiceName: settings.voiceHungarian, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
      } catch (error) {
        const reason = error instanceof Error ? error.message : "A hangos válasz nem indítható el.";
        appendConversationMessages({ id: `widget-speech-error-${Date.now()}`, origin: "system", attribution: "RENDSZER", text: `Hangkimeneti hiba: ${reason}` });
        setVoiceSessionStatus(reason);
      }
    }
    setMessage("");
  };

  const prepareDictation = async () => {
    setMode("dictate"); setChatOpen(true); setDictationBusy(true); setDictationDecisionId(null);
    try {
      const catalog = await activeDashboardGateway().getDictationStatus();
      const result = await activeDashboardGateway().proposeDictation(catalog.preferred_locale || "hu_HU");
      if (result.status !== "proposed") throw new Error(result.human_message || result.reason || "A diktálás nem készíthető elő.");
      setDictationStatus("Hallgatlak…");
      setMessage(await transcribeBrowserSpeechOnce("hu-HU"));
      setDictationStatus("A diktálás elkészült. Ellenőrizd és szerkeszd küldés előtt.");
    } catch (error) { setDictationStatus(error instanceof Error ? error.message : "A diktálás nem érhető el."); }
    finally { setDictationBusy(false); }
  };

  const startDictation = async () => {
    if (!dictationDecisionId) return;
    setDictationBusy(true);
    try {
      const result = await activeDashboardGateway().approveDictation(dictationDecisionId);
      if (result.draft?.text) setMessage(result.draft.text);
      setDictationDecisionId(null);
      setDictationStatus(result.human_message || result.reason || "A diktálás lezárult.");
    } catch (error) { setDictationStatus(error instanceof Error ? error.message : "A diktálás nem sikerült."); }
    finally { setDictationBusy(false); }
  };

  const prepareVoiceSession = async () => {
    setMode("conversation"); setChatOpen(true);
    const route = providerRoute(providerOptions, providerId);
    if (route === "remote" && !remoteApproved) {
      const granted = ensureRemoteConsentSession("A Beszélgetés mód folyamatosan küldheti a felismert mondatokat a kiválasztott távoli AI-szolgáltatónak ebben a munkamenetben. Engedélyezed?");
      if (!granted) { setVoiceSessionStatus("A Beszélgetés mód nem indult el távoli AI-engedély nélkül."); return; }
      setRemoteApproved(true);
    }
    try {
      const current = await activeDashboardGateway().getVoiceSession();
      const prepared = current.session && !["stopped", "expired"].includes(current.status) ? current : await activeDashboardGateway().prepareVoiceSession(1800);
      const sessionId = prepared.session?.session_id;
      if (!sessionId) throw new Error(prepared.human_message || prepared.reason || "A hangmunkamenet nem készíthető elő.");
      const active = prepared.status === "active" ? prepared : await activeDashboardGateway().transitionVoiceSession(sessionId, "active");
      setVoiceSessionId(sessionId); setVoiceSessionState(active.status);
      browserConversation.current?.stop();
      browserConversation.current = startBrowserConversation((text) => {
        browserConversation.current?.pause();
        setVoiceSessionStatus("Feldolgozás…");
        void submit(text).finally(() => { browserConversation.current?.resume(); setVoiceSessionStatus("Hallgatlak…"); });
      }, setVoiceSessionStatus);
    } catch (error) { setVoiceSessionStatus(error instanceof Error ? error.message : "A hangmunkamenet nem érhető el."); }
  };

  const transitionVoiceSession = async (target: "active" | "paused" | "stopped") => {
    if (!voiceSessionId) return;
    try {
      if (target === "stopped") await activeDashboardGateway().stopResponse();
      const result = await activeDashboardGateway().transitionVoiceSession(voiceSessionId, target);
      if (target === "paused") browserConversation.current?.pause();
      if (target === "active") browserConversation.current?.resume();
      if (target === "stopped") { browserConversation.current?.stop(); browserConversation.current = null; }
      setVoiceSessionState(result.status); setVoiceSessionStatus(result.human_message || result.reason || "A hangmunkamenet állapota nem változott.");
      if (["stopped", "expired"].includes(result.status)) setVoiceSessionId(null);
    } catch (error) { setVoiceSessionStatus(error instanceof Error ? error.message : "A hangmunkamenet nem vezérelhető."); }
  };

  useEffect(() => {
    if (!voiceSurfaceActive || !voiceSessionId || voiceSessionState !== "active") return;
    let cancelled = false;
    const consume = async () => {
      if (voicePollBusy.current || cancelled) return;
      voicePollBusy.current = true;
      try {
        const drained = await activeDashboardGateway().drainVoiceSegments(voiceSessionId);
        for (const item of drained.segments.filter((entry) => entry.final)) {
          if (cancelled) break;
          const route = providerRoute(providerOptions, providerId);
          const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "widget", {
            message: item.text, mode: "conversation",
            conversation_id: conversationId,
            ...(providerId && model ? { provider_id: providerId, model, approve_remote_transmission: route === "remote" && (remoteApproved || readRemoteConsentSession()) } : {}),
          }));
          const answer = result.human_message || result.reason || "A Dashboard Gateway nem adott választ.";
          const attribution = result.response_origin === "provider_assisted" ? `ALL-is-One · ${result.provider_id || providerId || "AI provider"} közreműködésével` : "ALL-is-One · helyi";
          appendConversationMessages(
            { id: `widget-voice-human-${item.sequence}-${Date.now()}`, origin: "human", attribution: "Gábor", text: item.text },
            { id: `widget-voice-answer-${item.sequence}-${Date.now()}`, origin: result.accepted ? "ai" : "system", attribution, text: answer },
          );
          if (result.accepted && answer) {
            const paused = await activeDashboardGateway().transitionVoiceSession(voiceSessionId, "paused");
            setVoiceSessionState(paused.status); setVoiceSessionStatus("Az ALL-is-One válaszol; a mikrofon szünetel.");
            await activeDashboardGateway().readResponse(answer, { voiceName: settings.voiceHungarian, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume });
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
  }, [conversationId, model, providerId, providerOptions, remoteApproved, settings.voiceHungarian, settings.voicePitch, settings.voiceRate, settings.voiceVolume, voiceSessionId, voiceSessionState, voiceSurfaceActive]);

  if (hidden) return <button aria-label="ALL-is-One Widget visszahozása" className="aio-widget-reveal" onClick={() => setHidden(false)} type="button">‹</button>;

  return <aside className={`aio-widget state-${state} ${docked ? "docked" : ""} ${alwaysVisible ? "always-visible" : ""}`} style={position && !docked ? { left: position.x, top: position.y } : undefined}>
    <button aria-label="Widget áthelyezése" className="aio-widget-drag" onPointerDown={startDrag} onPointerMove={moveDrag} onPointerUp={(event) => { drag.current = null; if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId); }} type="button">✥</button>
    <button aria-expanded={menuOpen} aria-label="Widget gyorsmenü" className="aio-widget-menu-toggle" onClick={() => setMenuOpen((value) => !value)} type="button">•••</button>
    <button aria-label="Dashboard megnyitása" className="aio-widget-core" onClick={() => { if (!dragged.current) onOpenDashboard(); dragged.current = false; }} type="button"><span>{effectiveTheme(settings.theme) === "timeline-universe" ? <TimelineWidgetVisual state={state} /> : <QuietIntelligenceVisual state={quietState} />}</span></button>
    <button aria-label="Widget elrejtése jobbra" className="aio-widget-hide" onClick={() => { setHidden(true); setMenuOpen(false); }} type="button">›</button>

    <section aria-label="Widget chat" className={`aio-widget-chat ${chatOpen ? "open" : ""}`}>
      <div className="aio-widget-chat-row"><button aria-pressed={mode === "write"} onClick={() => setMode("write")} title="Írás" type="button">⌨</button><button aria-pressed={mode === "dictate"} onClick={() => void prepareDictation()} title="Diktálás" type="button">⌁</button><button aria-pressed={mode === "conversation"} onClick={() => void prepareVoiceSession()} title="Beszélgetés" type="button">◉</button><input aria-label="Üzenet az ALL-is-One rendszernek" onChange={(event) => setMessage(event.target.value)} onFocus={() => setChatOpen(true)} onKeyDown={(event) => { if (event.key === "Enter") void submit(); }} placeholder="Kérdezz vagy adj utasítást…" value={message} /><button aria-label="Küldés" onClick={() => void submit()} type="button">↑</button><button aria-label={chatOpen ? "Chat összecsukása" : "Chat kibontása"} onClick={() => setChatOpen((value) => !value)} type="button">{chatOpen ? "⌃" : "⌄"}</button></div>
      {chatOpen && <div aria-label="Widget beszélgetési előzmények" className="aio-widget-chat-history" ref={historyRef} tabIndex={0}>{providerRoute(providerOptions, providerId) === "remote" && <label className="aio-widget-consent"><input checked={remoteApproved} onChange={(event) => writeRemoteConsentSession(event.target.checked)} type="checkbox" /> Távoli AI engedélyezése ebben a munkamenetben</label>}{history.length ? history.map((item) => <p key={item.id}><strong>{item.origin === "human" ? "Gábor" : item.attribution || "ALL-is-One"}</strong> {item.text}</p>) : <p><strong>ALL-is-One</strong> A rendszer készen áll.</p>}{mode === "dictate" && <small>{dictationStatus || "Diktálás · az átirat elküldés előtt szerkeszthető"}</small>}{mode === "dictate" && dictationDecisionId && <button disabled={dictationBusy} onClick={() => void startDictation()} type="button">{dictationBusy ? "Indítás…" : "Diktálás indítása"}</button>}{mode === "conversation" && <small>{voiceSessionStatus || `Hangmunkamenet: ${voiceSessionState}.`}</small>}{mode === "conversation" && voiceSessionState === "prepared" && <button onClick={() => void transitionVoiceSession("active")} type="button">Aktiválás</button>}{mode === "conversation" && voiceSessionState === "active" && <button onClick={() => void transitionVoiceSession("paused")} type="button">Szünet</button>}{mode === "conversation" && voiceSessionState === "paused" && <button onClick={() => void transitionVoiceSession("active")} type="button">Folytatás</button>}{mode === "conversation" && voiceSessionId && <button onClick={() => void transitionVoiceSession("stopped")} type="button">Leállítás</button>}</div>}
    </section>

    <div aria-label="Widget állapota" className="aio-widget-state"><button aria-pressed={state === "idle"} onClick={() => setState("idle")} type="button"><i />Készenlét</button><button aria-pressed={state === "working"} onClick={() => setState("working")} type="button"><i />Működik</button><button aria-pressed={state === "speaking"} onClick={() => setState("speaking")} type="button"><i />Beszél</button></div>
    {menuOpen && <div className="aio-widget-menu" role="menu"><button aria-checked={alwaysVisible} onClick={() => setAlwaysVisible((value) => !value)} role="menuitemcheckbox" type="button"><span>{alwaysVisible ? "●" : "○"}</span>Mindig látható</button><button onClick={() => setHidden(true)} role="menuitem" type="button"><span>—</span>Elrejtés</button><button onClick={() => { setDocked(true); setPosition(null); setMenuOpen(false); }} role="menuitem" type="button"><span>⌁</span>Tálcára rakás</button><button onClick={() => { setState("idle"); setMenuOpen(false); }} role="menuitem" type="button"><span>Ⅱ</span>Szüneteltetés</button><button onClick={() => { setState("idle"); setDocked(true); setMenuOpen(false); }} role="menuitem" type="button"><span>☾</span>Alvó mód</button><button className="danger" onClick={onShutdown} role="menuitem" type="button"><span>⏻</span>ALL-is-One leállítása</button><button onClick={onClose} role="menuitem" type="button"><span>×</span>Widget bezárása</button></div>}
  </aside>;
}
