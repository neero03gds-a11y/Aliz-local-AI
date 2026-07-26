"use client";

import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent as ReactPointerEvent } from "react";

type CoreState = "idle" | "working" | "speaking";
type LaunchPhase = "icon" | "wordmark" | "portal" | "widget" | "complete";
type UiProfile = "Általános" | "Gamer" | "Fejlesztő";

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

const surfaceContent: Record<string, {
  eyebrow: string;
  title: string;
  description: string;
  cards: Array<{ title: string; detail: string; status: string; tone: string }>;
}> = {
  Beszélgetés: {
    eyebrow: "CORE INTERAKCIÓ",
    title: "Beszélgetési központ",
    description: "Írott és később hangalapú kapcsolat a Core-ral, látható provider- és adatkezelési állapottal.",
    cards: [
      { title: "Aktív munkamenet", detail: "Helyi beszélgetés · 6 üzenet", status: "Folyamatban", tone: "green" },
      { title: "AI-provider", detail: "Helyi szimulátor · külső adatküldés nélkül", status: "Preview", tone: "blue" },
      { title: "Függő kérdés", detail: "Nincs tisztázásra váró Core-kérés", status: "Tiszta", tone: "gold" },
    ],
  },
  Aktivitás: {
    eyebrow: "ESEMÉNYNAPLÓ",
    title: "Élő aktivitás",
    description: "A Core döntései, Agent-műveletek és rendszeresemények közös, szűrhető idővonala.",
    cards: [
      { title: "Core", detail: "Döntési folyamat befejezve · 14:30", status: "Rendben", tone: "green" },
      { title: "Hálózat", detail: "Kapcsolatok ellenőrizve · 14:31", status: "Stabil", tone: "blue" },
      { title: "Jóváhagyás", detail: "2 műveleti javaslat felhasználói döntésre vár", status: "Figyelmet kér", tone: "gold" },
    ],
  },
  Képességek: {
    eyebrow: "KÉPESSÉGTÁR",
    title: "Képességek és Agentek",
    description: "A felfedezett, elérhető és engedélyezett képességek állapota — közvetlen végrehajtás nélkül.",
    cards: [
      { title: "Rendszerfigyelés", detail: "CPU, memória, tárhely és hálózati állapot", status: "Elérhető", tone: "green" },
      { title: "Vizuális Agent", detail: "Dashboard és vizuális élmény tervezése", status: "Aktív", tone: "blue" },
      { title: "Automatizálás", detail: "Munkafolyamatok Core-jóváhagyással", status: "Korlátozott", tone: "gold" },
    ],
  },
  Integrációk: {
    eyebrow: "KAPCSOLATI RÉTEG",
    title: "Programok és AI-providerek",
    description: "A helyi programok, platformadapterek és intelligenciaszolgáltatók kapcsolati állapota.",
    cards: [
      { title: "macOS adapter", detail: "Helyi rendszerkapcsolat", status: "Szimulált", tone: "green" },
      { title: "Hangrendszer", detail: "Bemenet és rendszerhangok", status: "Előkészítve", tone: "blue" },
      { title: "AI-providerek", detail: "Nincs valódi provider bekötve ebben a preview-ban", status: "Nincs kapcsolat", tone: "gold" },
    ],
  },
  Engedélyek: {
    eyebrow: "CORE POLICY",
    title: "Engedélyek és jóváhagyások",
    description: "A műveleti javaslatok következménye és tulajdonosi jóváhagyása egyetlen ellenőrzött felületen.",
    cards: [
      { title: "Fájlművelet", detail: "1 szimulált módosítási javaslat", status: "Jóváhagyásra vár", tone: "gold" },
      { title: "Rendszerművelet", detail: "1 szimulált beállítási javaslat", status: "Jóváhagyásra vár", tone: "gold" },
      { title: "Automatikus műveletek", detail: "Csak alacsony kockázatú műveletek", status: "Korlátozott", tone: "green" },
    ],
  },
  Beállítások: {
    eyebrow: "SZEMÉLYRE SZABÁS",
    title: "Beállítási központ",
    description: "Megjelenés, widgetek, hang, Agentek, providerek, biztonság és diagnosztika kereshető helyen.",
    cards: [
      { title: "Megjelenés", detail: "Sötét téma · kék–arany–zöld állapotnyelv", status: "Személyre szabható", tone: "blue" },
      { title: "Dashboard és widgetek", detail: "Elrendezés, méret és képernyőszél", status: "Helyi profil", tone: "green" },
      { title: "Biztonság és adatvédelem", detail: "Tulajdonosi és Core-szabályok", status: "Védett", tone: "gold" },
    ],
  },
};

function SurfaceView({ name }: { name: string }) {
  const content = surfaceContent[name];
  if (!content) return null;
  return (
    <section className="surface-view" aria-labelledby="surface-title">
      <header className="surface-hero glass-panel">
        <p className="eyebrow">{content.eyebrow}</p>
        <h2 id="surface-title">{content.title}</h2>
        <p>{content.description}</p>
        <span className="surface-preview-badge">Szimulált felületi váz</span>
      </header>
      <div className="surface-card-grid">
        {content.cards.map((card) => (
          <article className="surface-card glass-panel" key={card.title}>
            <span className={`surface-status status-${card.tone}`}>{card.status}</span>
            <h3>{card.title}</h3>
            <p>{card.detail}</p>
            <button type="button">Megnyitás</button>
          </article>
        ))}
      </div>
      <section className="surface-placeholder glass-panel">
        <div>
          <p className="eyebrow">KÖVETKEZŐ BEKÖTÉSI PONT</p>
          <h3>Dashboard Gateway</h3>
          <p>A felület készen áll a platformfüggetlen View Model eseményeinek fogadására.</p>
        </div>
        <span>UI → Gateway → Core</span>
      </section>
    </section>
  );
}

function SettingsView({
  accent,
  density,
  fontScale,
  profile,
  features,
  onAccent,
  onDensity,
  onFontScale,
  onProfile,
  onToggleFeature,
}: {
  accent: string;
  density: string;
  fontScale: number;
  profile: UiProfile;
  features: string[];
  onAccent: (value: string) => void;
  onDensity: (value: string) => void;
  onFontScale: (value: number) => void;
  onProfile: (value: UiProfile) => void;
  onToggleFeature: (value: string) => void;
}) {
  const featureOptions = ["Gépállapot-monitor", "Gyors chat", "Agent-központ", "Fejlesztői napló"];
  return (
    <section className="settings-view" aria-labelledby="settings-title">
      <header className="settings-heading glass-panel">
        <div>
          <p className="eyebrow">SZEMÉLYRE SZABÁS</p>
          <h2 id="settings-title">Felület és funkciók</h2>
          <p>Minden módosítás azonnal megjelenik ezen a helyi Preview felületen.</p>
        </div>
        <span>Aktív profil: <strong>{profile}</strong></span>
      </header>

      <section className="settings-section glass-panel">
        <div className="settings-section-title">
          <div><p className="eyebrow">GYORS PROFILOK</p><h3>Mire használod?</h3></div>
          <p>A profil kiindulópont; utána minden részlet külön módosítható.</p>
        </div>
        <div className="profile-options">
          {(["Általános", "Gamer", "Fejlesztő"] as UiProfile[]).map((item) => (
            <button className={profile === item ? "profile-option active" : "profile-option"} onClick={() => onProfile(item)} type="button" key={item}>
              <span>{item === "Általános" ? "◎" : item === "Gamer" ? "◈" : "⌘"}</span>
              <strong>{item}</strong>
              <small>{item === "Általános" ? "Tiszta, kiegyensúlyozott felület" : item === "Gamer" ? "Erős kontraszt és élő állapotok" : "Sűrű információ és diagnosztika"}</small>
            </button>
          ))}
        </div>
      </section>

      <div className="settings-grid">
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">TIPOGRÁFIA</p><h3>Betűméret</h3></div><output>{Math.round(fontScale * 100)}%</output></div>
          <input aria-label="Betűméret" min="0.85" max="1.25" step="0.05" type="range" value={fontScale} onChange={(event) => onFontScale(Number(event.target.value))} />
          <div className="range-labels"><span>Kompakt</span><span>Nagy</span></div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">SZÍNVILÁG</p><h3>Kiemelőszín</h3></div></div>
          <div className="accent-options">
            {[["#2ed7ff", "Kéklő"], ["#ffbd3c", "Aranyló"], ["#55e778", "Zöldellő"]].map(([value, label]) => (
              <button aria-pressed={accent === value} className={accent === value ? "accent-option active" : "accent-option"} onClick={() => onAccent(value)} type="button" key={value}>
                <i style={{ background: value }} />{label}
              </button>
            ))}
          </div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">MEGJELENÍTÉS</p><h3>Információs sűrűség</h3></div></div>
          <div className="segmented-options">
            {["Levegős", "Normál", "Kompakt"].map((item) => (
              <button className={density === item ? "active" : ""} onClick={() => onDensity(item)} type="button" key={item}>{item}</button>
            ))}
          </div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">MODULOK</p><h3>Funkció hozzáadása</h3></div></div>
          <div className="feature-options">
            {featureOptions.map((item) => (
              <label key={item}><span><strong>{item}</strong><small>Dashboard-modulként megjeleníthető</small></span><input checked={features.includes(item)} onChange={() => onToggleFeature(item)} type="checkbox" /></label>
            ))}
          </div>
        </section>
      </div>
    </section>
  );
}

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
  const [uiProfile, setUiProfile] = useState<UiProfile>("Általános");
  const [fontScale, setFontScale] = useState(1);
  const [accent, setAccent] = useState("#2ed7ff");
  const [density, setDensity] = useState("Normál");
  const [features, setFeatures] = useState(["Gépállapot-monitor", "Gyors chat"]);
  const [isFullscreen, setIsFullscreen] = useState(false);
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

  useEffect(() => {
    const updateFullscreen = () => setIsFullscreen(Boolean(document.fullscreenElement));
    document.addEventListener("fullscreenchange", updateFullscreen);
    return () => document.removeEventListener("fullscreenchange", updateFullscreen);
  }, []);

  async function toggleFullscreen() {
    if (document.fullscreenElement) {
      await document.exitFullscreen();
    } else {
      await document.documentElement.requestFullscreen();
    }
  }

  function applyProfile(profile: UiProfile) {
    setUiProfile(profile);
    if (profile === "Általános") {
      setFontScale(1); setAccent("#2ed7ff"); setDensity("Normál");
      setFeatures(["Gépállapot-monitor", "Gyors chat"]);
    } else if (profile === "Gamer") {
      setFontScale(1.05); setAccent("#55e778"); setDensity("Levegős");
      setFeatures(["Gépállapot-monitor", "Gyors chat", "Agent-központ"]);
    } else {
      setFontScale(0.9); setAccent("#ffbd3c"); setDensity("Kompakt");
      setFeatures(["Gépállapot-monitor", "Agent-központ", "Fejlesztői napló"]);
    }
  }

  function toggleFeature(feature: string) {
    setFeatures((items) => items.includes(feature) ? items.filter((item) => item !== feature) : [...items, feature]);
  }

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
      <main
        className={`dashboard density-${density.toLowerCase()} state-${coreState} ${launchPhase === "complete" || launchPhase === "widget" ? "dashboard-visible" : ""}`}
        style={{ "--ui-accent": accent, "--ui-font-scale": fontScale } as CSSProperties}
      >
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
            <h1>{activeNav === "Áttekintés" ? "Dashboard" : activeNav}</h1>
          </div>
          <div className="topbar-status">
            <button
              className="collapse-to-widget"
              aria-label="Dashboard visszazárása widget nézetbe"
              onClick={() => {
                setWidgetDocked(false);
                setWidgetHidden(false);
                setWidgetMenuOpen(false);
                setLaunchPhase("widget");
              }}
              type="button"
            >
              <span className="collapse-orbit" aria-hidden="true"><i /></span>
              Widget nézet
            </button>
            <div className="window-controls" role="group" aria-label="Ablakkezelés">
              <button
                aria-label="Tálcára helyezés"
                title="Tálcára helyezés"
                onClick={() => {
                  setWidgetDocked(true);
                  setWidgetHidden(false);
                  setWidgetMenuOpen(false);
                  setLaunchPhase("widget");
                }}
                type="button"
              >
                <span aria-hidden="true">—</span>
              </button>
              <button
                aria-label={isFullscreen ? "Vissza ablakos módba" : "Teljes képernyős mód"}
                title={isFullscreen ? "Ablakos mód" : "Teljes képernyő"}
                onClick={toggleFullscreen}
                type="button"
              >
                <span aria-hidden="true">{isFullscreen ? "❐" : "□"}</span>
              </button>
              <button
                className="window-close"
                aria-label="Kilépés az ALL-is-One felületből"
                title="Kilépés"
                onClick={async () => {
                  if (document.fullscreenElement) await document.exitFullscreen();
                  setWidgetDocked(false);
                  setWidgetHidden(false);
                  setWidgetMenuOpen(false);
                  setWidgetPosition(null);
                  setLaunchPhase("icon");
                }}
                type="button"
              >
                <span aria-hidden="true">×</span>
              </button>
            </div>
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

        {activeNav === "Áttekintés" ? (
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
        ) : activeNav === "Beállítások" ? (
          <SettingsView
            accent={accent}
            density={density}
            features={features}
            fontScale={fontScale}
            onAccent={setAccent}
            onDensity={setDensity}
            onFontScale={setFontScale}
            onProfile={applyProfile}
            onToggleFeature={toggleFeature}
            profile={uiProfile}
          />
        ) : (
          <SurfaceView name={activeNav} />
        )}
      </section>
      </main>
    </>
  );
}
