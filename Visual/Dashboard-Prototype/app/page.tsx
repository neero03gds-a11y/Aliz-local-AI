"use client";

import { useEffect, useMemo, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";

type CoreState = "idle" | "working" | "speaking";
type LaunchPhase = "icon" | "wordmark" | "portal" | "widget" | "complete";

const stateCopy: Record<CoreState, { label: string; detail: string }> = {
  idle: {
    label: "Készenlét",
    detail: "Minden rendszer elérhető",
  },
  working: {
    label: "Működés",
    detail: "A Core feldolgozza az eseményeket",
  },
  speaking: {
    label: "Beszéd",
    detail: "Hangvezérelt vizuális reakció",
  },
};

const navItems = [
  ["Áttekintés", "⌘"],
  ["Beszélgetés", "◌"],
  ["Aktivitás", "⌁"],
  ["Képességek", "✦"],
  ["Integrációk", "⌘"],
  ["Engedélyek", "◇"],
  ["Beállítások", "⚙"],
];

const monitors = [
  ["CPU", "28%", 28, "2,4 GHz · 8 mag"],
  ["Memória", "46%", 46, "7,3 / 16 GB"],
  ["Tárhely", "62%", 62, "620 GB / 1 TB"],
  ["Hálózat", "38%", 38, "↓ 312 · ↑ 285 Mbps"],
] as const;

export default function Home() {
  const [coreState, setCoreState] = useState<CoreState>("working");
  const [launchPhase, setLaunchPhase] = useState<LaunchPhase>("icon");
  const [widgetDocked, setWidgetDocked] = useState(false);
  const [widgetMenuOpen, setWidgetMenuOpen] = useState(false);
  const [widgetHidden, setWidgetHidden] = useState(false);
  const [widgetPosition, setWidgetPosition] = useState<{ x: number; y: number } | null>(null);
  const [activeNav, setActiveNav] = useState("Áttekintés");
  const [message, setMessage] = useState("");
  const [sentMessages, setSentMessages] = useState<string[]>([]);
  const dragOffset = useRef({ x: 0, y: 0 });
  const widgetWasDragged = useRef(false);

  const currentState = stateCopy[coreState];
  const simulatedPulse = useMemo(
    () => (coreState === "speaking" ? "Audio-szimuláció aktív" : "Preview mód"),
    [coreState],
  );

  useEffect(() => {
    if (launchPhase === "wordmark") {
      const portalTimer = window.setTimeout(() => setLaunchPhase("portal"), 900);
      return () => window.clearTimeout(portalTimer);
    }
    if (launchPhase === "portal") {
      const widgetTimer = window.setTimeout(() => setLaunchPhase("widget"), 1450);
      return () => window.clearTimeout(widgetTimer);
    }
  }, [launchPhase]);

  function submitMessage() {
    const trimmed = message.trim();
    if (!trimmed) return;
    setSentMessages((items) => [...items, trimmed]);
    setMessage("");
  }

  function startWidgetDrag(event: ReactPointerEvent<HTMLButtonElement>) {
    const widget = event.currentTarget.parentElement;
    if (!widget || widgetDocked) return;
    const rect = widget.getBoundingClientRect();
    dragOffset.current = { x: event.clientX - rect.left, y: event.clientY - rect.top };
    widgetWasDragged.current = false;
    event.currentTarget.setPointerCapture(event.pointerId);
  }

  function moveWidget(event: ReactPointerEvent<HTMLButtonElement>) {
    if (!event.currentTarget.hasPointerCapture(event.pointerId) || widgetDocked) return;
    widgetWasDragged.current = true;
    const width = event.currentTarget.parentElement?.offsetWidth ?? 420;
    const height = event.currentTarget.parentElement?.offsetHeight ?? 420;
    setWidgetPosition({
      x: Math.max(12, Math.min(window.innerWidth - width - 12, event.clientX - dragOffset.current.x)),
      y: Math.max(38, Math.min(window.innerHeight - height - 12, event.clientY - dragOffset.current.y)),
    });
  }

  return (
    <>
      {launchPhase !== "complete" && (
        <section className={`launch-screen phase-${launchPhase}`} aria-label="ALL-is-One indítása">
          <div className="launch-stars" aria-hidden="true" />
          <div className="desktop-simulation" aria-hidden="true">
            <div className="desktop-menubar">
              <span className="apple-mark">●</span>
              <strong>Finder</strong>
              <span>Fájl</span>
              <span>Szerkesztés</span>
              <span>Nézet</span>
              <time>13:56</time>
            </div>
            <div className="desktop-folders">
              <span><i>▱</i>Projektek</span>
              <span><i>▱</i>Dokumentumok</span>
            </div>
            <div className="desktop-dock">
              <i />
              <i />
              <i />
              <i />
              <i />
            </div>
          </div>
          <button
            className="launch-icon-button"
            aria-label="ALL-is-One megnyitása"
            onClick={() => setLaunchPhase("wordmark")}
            type="button"
          >
            <img src="/all-is-one-icon.png" alt="" />
            <span className="launch-ring" aria-hidden="true" />
            <span className="desktop-icon-label">ALL-is-One</span>
          </button>
          <div className="launch-wordmark" aria-label="ALL is One">
            <span className="launch-all">ALL</span>
            <span className="launch-is">is</span>
            <span className="launch-one">
              <i className="portal-o">
                O
                <b className="portal-earth" aria-hidden="true">
                  <em />
                </b>
              </i>
              ne
            </span>
          </div>
          <p className="launch-hint">
            {launchPhase === "icon"
              ? "Kattints az ikonra"
              : launchPhase === "widget"
                ? "Kattints a Földre a Dashboard megnyitásához"
                : "A helyi vizuális rendszer indul"}
          </p>
          {launchPhase !== "icon" && launchPhase !== "widget" && (
            <button className="skip-launch" onClick={() => setLaunchPhase("complete")} type="button">
              Átugrás
            </button>
          )}
          {launchPhase === "widget" && (
            <>
            {widgetHidden && (
              <button
                className="widget-reveal"
                onClick={() => setWidgetHidden(false)}
                type="button"
              >
                ALL-is-One megjelenítése
              </button>
            )}
            <div
              className={`${widgetDocked ? "floating-widget widget-docked" : "floating-widget"}${widgetHidden ? " widget-hidden" : ""}`}
              style={widgetPosition && !widgetDocked ? { left: widgetPosition.x, top: widgetPosition.y, right: "auto", transform: "none" } : undefined}
            >
              <button
                className="widget-drag-handle"
                aria-label="Widget áthelyezése"
                onPointerDown={startWidgetDrag}
                onPointerMove={moveWidget}
                onPointerUp={(event) => event.currentTarget.releasePointerCapture(event.pointerId)}
                type="button"
              >
                <span aria-hidden="true">✥</span>
              </button>
              <button
                className="widget-menu-toggle"
                aria-label={widgetMenuOpen ? "Widget menü bezárása" : "Widget menü megnyitása"}
                aria-expanded={widgetMenuOpen}
                onClick={() => {
                  setWidgetMenuOpen((value) => !value);
                }}
                type="button"
              >
                <span aria-hidden="true">•••</span>
              </button>
              <button
                className="widget-core"
                aria-label="Dashboard megnyitása"
                onClick={() => {
                  if (!widgetWasDragged.current) setLaunchPhase("complete");
                  widgetWasDragged.current = false;
                }}
                type="button"
              >
                <span className="widget-earth">
                  <i className="widget-land land-a" />
                  <i className="widget-land land-b" />
                  <i className="widget-node widget-node-a" />
                  <i className="widget-node widget-node-b" />
                </span>
                <span className="widget-orbit">
                  <i />
                  <i />
                  <i />
                </span>
                <span className="widget-status">Dashboard</span>
              </button>
              <div className={widgetMenuOpen ? "widget-menu menu-open" : "widget-menu"} aria-label="Widget gyorsmenü">
                <button
                  onClick={() => {
                    setWidgetHidden(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>—</span>
                  Elrejtés
                </button>
                <button
                  onClick={() => {
                    setWidgetDocked(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>⌁</span>
                  Tálcára rakás
                </button>
                <button
                  onClick={() => {
                    setCoreState("idle");
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>Ⅱ</span>
                  Szüneteltetés
                </button>
                <button
                  onClick={() => {
                    setCoreState("idle");
                    setWidgetDocked(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>☾</span>
                  Alvó mód
                </button>
                <button
                  className="power-stop"
                  onClick={() => {
                    setWidgetDocked(false);
                    setWidgetHidden(false);
                    setWidgetMenuOpen(false);
                    setWidgetPosition(null);
                    setLaunchPhase("icon");
                  }}
                  type="button"
                >
                  <span>⏻</span>
                  Kikapcsolás
                </button>
              </div>
            </div>
            </>
          )}
        </section>
      )}
      <main className={`dashboard state-${coreState} ${launchPhase === "complete" || launchPhase === "widget" ? "dashboard-visible" : ""}`}>
      <div className="ambient-grid" aria-hidden="true" />
      <aside className="sidebar">
        <button
          className="brand brand-button"
          aria-label="Indítási animáció újrajátszása"
          onClick={() => {
            setWidgetDocked(false);
            setWidgetHidden(false);
            setWidgetMenuOpen(false);
            setWidgetPosition(null);
            setLaunchPhase("icon");
          }}
          type="button"
        >
          <span className="brand-all">ALL</span>
          <span className="brand-is">is</span>
          <span className="brand-one">One</span>
        </button>
        <div className="preview-pill">
          <span className="preview-dot" />
          Vizuális Preview
        </div>
        <nav aria-label="Fő navigáció">
          {navItems.map(([label, icon]) => (
            <button
              className={activeNav === label ? "nav-item active" : "nav-item"}
              key={label}
              onClick={() => setActiveNav(label)}
              type="button"
            >
              <span className="nav-icon">{icon}</span>
              <span>{label}</span>
            </button>
          ))}
        </nav>
        <section className="monitor-card" aria-labelledby="machine-title">
          <div className="section-heading">
            <div>
              <p className="eyebrow">HELYI RENDSZER</p>
              <h2 id="machine-title">A gép állapota</h2>
            </div>
            <span className="healthy-dot" title="Egészséges" />
          </div>
          <div className="monitor-list">
            {monitors.map(([label, value, amount, detail]) => (
              <div className="monitor" key={label}>
                <div className="monitor-label">
                  <span>{label}</span>
                  <strong>{value}</strong>
                </div>
                <div className="meter">
                  <span style={{ width: `${amount}%` }} />
                </div>
                <small>{detail}</small>
              </div>
            ))}
          </div>
        </section>
      </aside>

      <section className="workspace">
        <header className="topbar">
          <div>
            <p className="eyebrow">ALL-IS-ONE / {activeNav.toUpperCase()}</p>
            <h1>Dashboard</h1>
          </div>
          <div className="topbar-status">
            <span className="simulated-badge">{simulatedPulse}</span>
            <span className="online"><i /> Online</span>
            <button className="round-button" aria-label="Értesítések" type="button">
              ◇
              <span className="notification-count">2</span>
            </button>
            <button className="avatar" aria-label="Tulajdonosi profil" type="button">
              G
            </button>
          </div>
        </header>

        <div className="content-grid">
          <section className="core-panel glass-panel" aria-labelledby="core-title">
            <div className="core-panel-heading">
              <div>
                <p className="eyebrow">KÖZPONTI ÁLLAPOTMAG</p>
                <h2 id="core-title">{currentState.label}</h2>
                <p>{currentState.detail}</p>
              </div>
              <div className="verified-state">
                <span>✓</span>
                Szimulált állapot
              </div>
            </div>

            <div className="orbital-stage" aria-label={`${currentState.label} vizualizáció`}>
              <div className="star-field" aria-hidden="true" />
              <div className="orbit orbit-back" aria-hidden="true" />
              <div className="earth" aria-hidden="true">
                <span className="continent continent-one" />
                <span className="continent continent-two" />
                <span className="continent continent-three" />
                <span className="continent continent-four" />
                <span className="continent continent-five" />
                <span className="latitude latitude-one" />
                <span className="latitude latitude-two" />
                <span className="latitude latitude-three" />
                <span className="longitude longitude-one" />
                <span className="longitude longitude-two" />
                <span className="network-line line-one" />
                <span className="network-line line-two" />
                <span className="network-line line-three" />
                <i className="node node-one" />
                <i className="node node-two" />
                <i className="node node-three" />
                <i className="node node-four" />
                <i className="node node-five" />
                <i className="node node-six" />
              </div>
              <div className="orbit orbit-front" aria-hidden="true">
                <span className="wave wave-one" />
                <span className="wave wave-two" />
                <span className="wave wave-three" />
              </div>
              <div className="core-readout">
                <span className="readout-dot" />
                CORE
                <strong>{currentState.label}</strong>
              </div>
            </div>

            <div className="state-switcher" role="group" aria-label="Preview állapot">
              {(["idle", "working", "speaking"] as CoreState[]).map((state) => (
                <button
                  className={coreState === state ? "state-button active" : "state-button"}
                  key={state}
                  onClick={() => setCoreState(state)}
                  type="button"
                >
                  <span className={`state-symbol symbol-${state}`} />
                  {stateCopy[state].label}
                </button>
              ))}
            </div>
          </section>

          <aside className="chat-panel glass-panel" aria-labelledby="chat-title">
            <div className="section-heading chat-heading">
              <div>
                <p className="eyebrow">HELYI MUNKAMENET</p>
                <h2 id="chat-title">Beszélgetés</h2>
              </div>
              <span className="model-pill">Helyi · Preview</span>
            </div>
            <div className="conversation" aria-live="polite">
              <div className="message user-message">
                <p>Mi történik most?</p>
                <small>14:31</small>
              </div>
              <div className="message assistant-message">
                <span className="assistant-mark">◉</span>
                <div>
                  <p>A rendszer stabil. Figyelem a folyamatokat és készen állok.</p>
                  <small>ALL-is-One · szimulált válasz</small>
                </div>
              </div>
              {sentMessages.map((item, index) => (
                <div className="message user-message" key={`${item}-${index}`}>
                  <p>{item}</p>
                  <small>most · Preview</small>
                </div>
              ))}
            </div>
            <div className="composer">
              <button aria-label="Mikrofon" type="button">⌁</button>
              <input
                aria-label="Üzenet"
                onChange={(event) => setMessage(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter") submitMessage();
                }}
                placeholder="Kérdezz vagy adj utasítást…"
                value={message}
              />
              <button className="send-button" aria-label="Küldés" onClick={submitMessage} type="button">
                ↑
              </button>
            </div>
          </aside>

          <section className="status-strip">
            <article className="metric-card glass-panel">
              <p className="eyebrow">AUTONÓMIA</p>
              <div className="ring-meter"><strong>62%</strong></div>
              <p>Közepes szint</p>
              <small>Biztonságos működés</small>
            </article>
            <article className="metric-card glass-panel">
              <p className="eyebrow">JÓVÁHAGYÁSRA VÁR</p>
              <strong className="large-number">2</strong>
              <p>műveleti javaslat</p>
              <button type="button">Megtekintés</button>
            </article>
            <article className="metric-card glass-panel integration-card">
              <p className="eyebrow">KAPCSOLATOK</p>
              <div className="connection-row">
                <span><i /> macOS</span>
                <span><i /> Hang</span>
                <span><i /> Hálózat</span>
              </div>
              <small>3 helyi kapcsolat aktív</small>
            </article>
            <article className="activity-card glass-panel">
              <div className="section-heading">
                <div>
                  <p className="eyebrow">ÉLŐ AKTIVITÁS</p>
                  <h2>Legutóbbi események</h2>
                </div>
                <button type="button">Összes</button>
              </div>
              <ul>
                <li><i className="event-blue" /><span><strong>Hálózat ellenőrizve</strong><small>Minden kapcsolat stabil</small></span><time>14:31</time></li>
                <li><i className="event-gold" /><span><strong>Döntési folyamat kész</strong><small>Elemzés befejezve</small></span><time>14:30</time></li>
                <li><i className="event-green" /><span><strong>Rendszer elérhető</strong><small>Szolgáltatások aktívak</small></span><time>14:29</time></li>
              </ul>
            </article>
          </section>
        </div>
      </section>
      </main>
    </>
  );
}
