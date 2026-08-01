"use client";

import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import { CinematicEarthVisual } from "../../components/orbital/CinematicEarthVisual";
import { activeDashboardGateway, createDashboardIntent, type DashboardProviderOption } from "../dashboard-contract";
import { availableProviders, providerRoute, resolveProviderPreference, saveProviderPreference } from "../provider-preference";
import "./widget.css";

type WidgetState = "idle" | "working" | "speaking";
type WidgetMode = "write" | "dictate" | "conversation";

export function DashboardWidget({ onClose, onOpenDashboard, onShutdown }: { onClose: () => void; onOpenDashboard: () => void; onShutdown: () => void }) {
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
  const [remoteApproved, setRemoteApproved] = useState(false);
  const [history, setHistory] = useState<string[]>([]);
  const [position, setPosition] = useState<{ x: number; y: number } | null>(null);
  const drag = useRef<{ x: number; y: number } | null>(null);
  const dragged = useRef(false);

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

  const submit = async () => {
    const value = message.trim();
    if (!value) return;
    const route = providerRoute(providerOptions, providerId);
    const result = await activeDashboardGateway().sendIntent(createDashboardIntent("communication.message.submit", "widget", {
      message: value,
      mode,
      ...(providerId && model ? { provider_id: providerId, model, approve_remote_transmission: route === "remote" && remoteApproved } : {}),
    }));
    setHistory((current) => [...current, value, result.human_message || result.reason || "A Dashboard Gateway nem adott választ."]);
    setMessage("");
    setRemoteApproved(false);
  };

  if (hidden) return <button aria-label="ALL-is-One Widget visszahozása" className="aio-widget-reveal" onClick={() => setHidden(false)} type="button">‹</button>;

  return <aside className={`aio-widget state-${state} ${docked ? "docked" : ""} ${alwaysVisible ? "always-visible" : ""}`} style={position && !docked ? { left: position.x, top: position.y } : undefined}>
    <button aria-label="Widget áthelyezése" className="aio-widget-drag" onPointerDown={startDrag} onPointerMove={moveDrag} onPointerUp={(event) => { drag.current = null; if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId); }} type="button">✥</button>
    <button aria-expanded={menuOpen} aria-label="Widget gyorsmenü" className="aio-widget-menu-toggle" onClick={() => setMenuOpen((value) => !value)} type="button">•••</button>
    <button aria-label="Dashboard megnyitása" className="aio-widget-core" onClick={() => { if (!dragged.current) onOpenDashboard(); dragged.current = false; }} type="button"><span><CinematicEarthVisual securityLocked={false} state={state} widgetScale /></span></button>
    <button aria-label="Widget elrejtése jobbra" className="aio-widget-hide" onClick={() => { setHidden(true); setMenuOpen(false); }} type="button">›</button>

    <section aria-label="Widget chat" className={`aio-widget-chat ${chatOpen ? "open" : ""}`}>
      <div className="aio-widget-chat-row"><button aria-pressed={mode === "write"} onClick={() => setMode("write")} title="Írás" type="button">⌨</button><button aria-pressed={mode === "dictate"} onClick={() => { setMode("dictate"); setChatOpen(true); }} title="Diktálás" type="button">⌁</button><button aria-pressed={mode === "conversation"} onClick={() => { setMode("conversation"); setChatOpen(true); }} title="Beszélgetés" type="button">◉</button><input aria-label="Üzenet az ALL-is-One rendszernek" onChange={(event) => setMessage(event.target.value)} onFocus={() => setChatOpen(true)} onKeyDown={(event) => { if (event.key === "Enter") void submit(); }} placeholder="Kérdezz vagy adj utasítást…" value={message} /><button aria-label="Küldés" onClick={() => void submit()} type="button">↑</button><button aria-label={chatOpen ? "Chat összecsukása" : "Chat kibontása"} onClick={() => setChatOpen((value) => !value)} type="button">{chatOpen ? "⌃" : "⌄"}</button></div>
      {chatOpen && <div className="aio-widget-chat-history"><div className="aio-widget-provider"><select aria-label="Widget nyelvi szolgáltató" onChange={(event) => { const next = event.target.value; const nextModel = providerOptions.find((item) => item.provider_id === next)?.models[0] || ""; setProviderId(next); setModel(nextModel); setRemoteApproved(false); if (nextModel) saveProviderPreference({ provider_id: next, model: nextModel }); }} value={providerId}>{availableProviders(providerOptions).map((option) => <option key={option.provider_id} value={option.provider_id}>{option.provider_id}</option>)}</select><select aria-label="Widget nyelvi modell" onChange={(event) => { setModel(event.target.value); setRemoteApproved(false); saveProviderPreference({ provider_id: providerId, model: event.target.value }); }} value={model}>{(providerOptions.find((option) => option.provider_id === providerId)?.models || []).map((name) => <option key={name} value={name}>{name}</option>)}</select></div>{providerRoute(providerOptions, providerId) === "remote" && <label className="aio-widget-consent"><input checked={remoteApproved} onChange={(event) => setRemoteApproved(event.target.checked)} type="checkbox" /> Egyszeri távoli jóváhagyás</label>}{history.length ? history.slice(-4).map((item, index) => <p key={`${item}-${index}`}>{item}</p>) : <p><strong>ALL-is-One</strong> A rendszer készen áll.</p>}{mode !== "write" && <small>{mode === "dictate" ? "Diktálás · az átirat elküldés előtt szerkeszthető" : "Beszélgetési munkamenet · előnézet"}</small>}</div>}
    </section>

    <div aria-label="Widget állapota" className="aio-widget-state"><button aria-pressed={state === "idle"} onClick={() => setState("idle")} type="button"><i />Készenlét</button><button aria-pressed={state === "working"} onClick={() => setState("working")} type="button"><i />Működik</button><button aria-pressed={state === "speaking"} onClick={() => setState("speaking")} type="button"><i />Beszél</button></div>
    {menuOpen && <div className="aio-widget-menu" role="menu"><button aria-checked={alwaysVisible} onClick={() => setAlwaysVisible((value) => !value)} role="menuitemcheckbox" type="button"><span>{alwaysVisible ? "●" : "○"}</span>Mindig látható</button><button onClick={() => setHidden(true)} role="menuitem" type="button"><span>—</span>Elrejtés</button><button onClick={() => { setDocked(true); setPosition(null); setMenuOpen(false); }} role="menuitem" type="button"><span>⌁</span>Tálcára rakás</button><button onClick={() => { setState("idle"); setMenuOpen(false); }} role="menuitem" type="button"><span>Ⅱ</span>Szüneteltetés</button><button onClick={() => { setState("idle"); setDocked(true); setMenuOpen(false); }} role="menuitem" type="button"><span>☾</span>Alvó mód</button><button className="danger" onClick={onShutdown} role="menuitem" type="button"><span>⏻</span>ALL-is-One leállítása</button><button onClick={onClose} role="menuitem" type="button"><span>×</span>Widget bezárása</button></div>}
  </aside>;
}
