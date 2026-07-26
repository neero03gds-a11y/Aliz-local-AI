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
    label: "Folyamatban",
    detail: "A Core feldolgozza az eseményeket",
  },
  speaking: {
    label: "Beszéd",
    detail: "Hangvezérelt vizuális reakció",
  },
};

const navItems = [
  ["Áttekintés", "⌘", "PREVIEW"],
  ["Rendszerkép", "◉", "PREVIEW"],
  ["Monitorok", "▥", "PREVIEW"],
  ["Beszélgetés", "◌", "PREVIEW"],
  ["Aktivitás", "⌁", "PREVIEW"],
  ["Képességek", "✦", "PREVIEW"],
  ["Integrációk", "⌘", "VISION"],
  ["Engedélyek", "◇", "PREVIEW"],
  ["Beállítások", "⚙", "LOCAL"],
] as const;

const surfaceStatus: Record<string, "PREVIEW" | "VISION" | "LOCAL"> = Object.fromEntries(
  navItems.map(([label, , status]) => [label, status]),
) as Record<string, "PREVIEW" | "VISION" | "LOCAL">;

const monitors = [
  ["CPU", "28%", 28, "2,4 GHz · 8 mag"],
  ["Memória", "46%", 46, "7,3 / 16 GB"],
  ["Tárhely", "62%", 62, "620 GB / 1 TB"],
  ["Hálózat", "38%", 38, "↓ 312 · ↑ 285 Mbps"],
] as const;

function LivingCoreVisual({ state }: { state: CoreState }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const context = canvas.getContext("2d");
    if (!context) return;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let frame = 0;
    let start = performance.now();
    let width = 0;
    let height = 0;
    let pixelRatio = 1;

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      pixelRatio = Math.min(window.devicePixelRatio || 1, 2.5);
      width = Math.max(1, rect.width);
      height = Math.max(1, rect.height);
      canvas.width = Math.round(width * pixelRatio);
      canvas.height = Math.round(height * pixelRatio);
      context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
    };
    const observer = new ResizeObserver(resize);
    observer.observe(canvas);
    resize();

    const drawOrbit = (cx: number, cy: number, radius: number, time: number, front: boolean) => {
      context.save();
      context.translate(cx, cy);
      context.rotate(-0.14);
      context.beginPath();
      const steps = 180;
      for (let index = 0; index <= steps; index += 1) {
        const angle = (index / steps) * Math.PI * 2;
        if (front && angle > Math.PI) continue;
        const audioWave = state === "speaking" ? Math.sin(angle * 12 - time * 0.012) * radius * 0.018 : 0;
        const x = Math.cos(angle) * (radius * 1.55 + audioWave);
        const y = Math.sin(angle) * (radius * 0.42 + audioWave * 0.35);
        if (index === 0 || (front && angle < 0.04)) context.moveTo(x, y);
        else context.lineTo(x, y);
      }
      context.strokeStyle = front ? "#ffd36b" : "rgba(255,189,60,.28)";
      context.lineWidth = front ? 3.2 : 2;
      context.shadowColor = "#ffbd3c";
      context.shadowBlur = front ? 18 : 8;
      context.stroke();
      context.restore();
    };

    const draw = (now: number) => {
      const elapsed = reducedMotion ? 0 : now - start;
      const speed = state === "idle" ? 0 : state === "speaking" ? 0.00016 : 0.00009;
      const rotation = elapsed * speed;
      context.clearRect(0, 0, width, height);
      const cx = width / 2;
      const cy = height / 2 - 4;
      const radius = Math.min(width, height) * 0.31;
      const accent = getComputedStyle(canvas).getPropertyValue("--ui-accent").trim() || "#2ed7ff";

      for (let index = 0; index < 42; index += 1) {
        const x = (Math.sin(index * 91.73) * 0.5 + 0.5) * width;
        const y = (Math.sin(index * 47.11 + 1.7) * 0.5 + 0.5) * height;
        const pulse = 0.2 + (Math.sin(elapsed * 0.0015 + index) + 1) * 0.18;
        context.fillStyle = `rgba(80,215,255,${pulse})`;
        context.fillRect(x, y, index % 5 === 0 ? 1.5 : 0.8, index % 5 === 0 ? 1.5 : 0.8);
      }

      drawOrbit(cx, cy, radius, elapsed, false);

      context.save();
      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      context.clip();
      const ocean = context.createRadialGradient(cx - radius * 0.35, cy - radius * 0.38, radius * 0.06, cx, cy, radius * 1.05);
      ocean.addColorStop(0, "#11a8cf");
      ocean.addColorStop(0.42, "#035171");
      ocean.addColorStop(0.76, "#01283d");
      ocean.addColorStop(1, "#000b13");
      context.fillStyle = ocean;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

      context.strokeStyle = "rgba(88,221,255,.2)";
      context.lineWidth = 1;
      for (let latitude = -2; latitude <= 2; latitude += 1) {
        const y = cy + latitude * radius * 0.28;
        context.beginPath();
        context.ellipse(cx, y, radius * Math.sqrt(1 - (latitude * 0.22) ** 2), radius * 0.11, 0, 0, Math.PI * 2);
        context.stroke();
      }
      for (let longitude = -2; longitude <= 2; longitude += 1) {
        context.beginPath();
        context.ellipse(cx, cy, radius * (0.22 + Math.abs(longitude) * 0.12), radius, rotation + longitude * 0.22, 0, Math.PI * 2);
        context.stroke();
      }

      const landShift = Math.sin(rotation) * radius * 0.18;
      context.fillStyle = "rgba(74,232,124,.82)";
      context.shadowColor = "#55e778";
      context.shadowBlur = 15;
      const lands = [
        [-0.35, -0.28, 0.42, 0.25, 0.18],
        [-0.05, 0.08, 0.22, 0.43, -0.22],
        [0.48, -0.02, 0.31, 0.2, 0.24],
        [0.55, 0.45, 0.16, 0.11, 0],
      ];
      lands.forEach(([x, y, rx, ry, tilt]) => {
        context.beginPath();
        context.ellipse(cx + x * radius + landShift, cy + y * radius, rx * radius, ry * radius, tilt, 0, Math.PI * 2);
        context.fill();
      });
      context.shadowBlur = 0;

      const nodes = Array.from({ length: 9 }, (_, index) => {
        const longitude = rotation * 4 + index * 1.73;
        const latitude = Math.sin(index * 2.17) * 0.72;
        return {
          x: cx + Math.sin(longitude) * Math.cos(latitude) * radius * 0.88,
          y: cy + Math.sin(latitude) * radius * 0.78,
          visible: Math.cos(longitude) > -0.25,
        };
      });
      context.strokeStyle = `${accent}66`;
      context.lineWidth = 0.8;
      nodes.forEach((node, index) => {
        const next = nodes[(index + 3) % nodes.length];
        if (!node.visible || !next.visible) return;
        context.beginPath();
        context.moveTo(node.x, node.y);
        context.lineTo(next.x, next.y);
        context.stroke();
      });
      nodes.forEach((node, index) => {
        if (!node.visible) return;
        const pulse = 2.2 + (Math.sin(elapsed * 0.004 + index) + 1) * (state === "working" ? 1.5 : 0.7);
        context.beginPath();
        context.arc(node.x, node.y, pulse, 0, Math.PI * 2);
        context.fillStyle = index % 3 === 0 ? "#ffffff" : accent;
        context.shadowColor = accent;
        context.shadowBlur = 12;
        context.fill();
      });
      context.restore();

      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      context.strokeStyle = "rgba(112,235,255,.9)";
      context.lineWidth = 1.4;
      context.shadowColor = accent;
      context.shadowBlur = state === "idle" ? 12 + Math.sin(elapsed * 0.002) * 4 : 24;
      context.stroke();
      context.shadowBlur = 0;

      drawOrbit(cx, cy, radius, elapsed, true);
      frame = requestAnimationFrame(draw);
    };
    frame = requestAnimationFrame(draw);
    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
    };
  }, [state]);
  return <canvas className="living-core-canvas" ref={canvasRef} aria-hidden="true" />;
}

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

function ChatView({
  dataRoute,
  message,
  messages,
  provider,
  onDataRoute,
  onMessage,
  onProvider,
  onSend,
  onSendSuggestion,
}: {
  dataRoute: string;
  message: string;
  messages: string[];
  provider: string;
  onDataRoute: (value: string) => void;
  onMessage: (value: string) => void;
  onProvider: (value: string) => void;
  onSend: () => void;
  onSendSuggestion: (value: string) => void;
}) {
  const transcriptRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    transcriptRef.current?.scrollTo({ top: transcriptRef.current.scrollHeight, behavior: "smooth" });
  }, [messages]);
  return (
    <section className="chat-workspace">
      <header className="chat-workspace-header glass-panel">
        <div>
          <p className="eyebrow">CORE INTERAKCIÓ</p>
          <h2>Beszélgetési központ</h2>
          <p>Minden kérés a Gatewayen keresztül jut a Core-hoz; ez a nézet még szimulált válaszokat használ.</p>
        </div>
        <div className="chat-routing">
          <label>Provider
            <select aria-label="AI-provider" value={provider} onChange={(event) => onProvider(event.target.value)}>
              <option>Helyi szimulátor</option>
              <option>Automatikus választás</option>
              <option>Külső provider · nincs bekötve</option>
            </select>
          </label>
          <label>Adatútvonal
            <select aria-label="Adatútvonal" value={dataRoute} onChange={(event) => onDataRoute(event.target.value)}>
              <option>Csak helyi</option>
              <option>Jóváhagyással távoli</option>
            </select>
          </label>
        </div>
      </header>

      <div className="chat-workspace-grid">
        <section className="chat-main glass-panel" aria-label="Beszélgetés">
          <div className="chat-transcript" aria-live="polite" ref={transcriptRef}>
            <div className="chat-system-note"><span>✓</span> Preview munkamenet · nincs valódi providerhívás</div>
            <div className="chat-bubble assistant">
              <span className="assistant-mark">◉</span>
              <div>
                <p>Készen állok. Mit szeretnél ellenőrizni vagy megtervezni?</p>
                <p className="inline-suggestions">
                  Például megkérdezheted:{" "}
                  {["Mutasd a rendszer állapotát", "Milyen Agentek érhetők el?", "Mi vár jóváhagyásra?"].map((item, index) => (
                    <span key={item}>
                      {index > 0 && " · "}
                      <button onClick={() => onSendSuggestion(item)} type="button">{item}</button>
                    </span>
                  ))}
                </p>
                <small>ALL-is-One Core · szimulált</small>
              </div>
            </div>
            {messages.map((item, index) => (
              <div className="chat-turn" key={`${item}-${index}`}>
                <div className="chat-bubble user"><p>{item}</p><small>most</small></div>
                <div className="chat-bubble assistant simulated-reply">
                  <span className="assistant-mark">◉</span>
                  <div>
                    <p>
                      A Preview állapot alapján feldolgoztam a kérésedet. A rendszer stabil,
                      a kapcsolódó adatok pedig csak helyi, szimulált forrásból származnak.
                    </p>
                    <p className="inline-suggestions">
                      Innen továbbléphetsz:{" "}
                      {["Részletes állapot megnyitása", "Kapcsolódó Agentek megtekintése", "Jóváhagyások ellenőrzése"].map((suggestion, suggestionIndex) => (
                        <span key={suggestion}>
                          {suggestionIndex > 0 && " · "}
                          <button onClick={() => onSendSuggestion(suggestion)} type="button">{suggestion}</button>
                        </span>
                      ))}
                    </p>
                    <small>ALL-is-One Core · szimulált válasz</small>
                  </div>
                </div>
              </div>
            ))}
          </div>
          <div className="chat-composer-large">
            <button aria-label="Hangbevitel" type="button">⌁</button>
            <textarea
              aria-label="Üzenet a Core számára"
              onChange={(event) => onMessage(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && !event.shiftKey) {
                  event.preventDefault();
                  onSend();
                }
              }}
              placeholder="Kérdezz vagy adj utasítást a Core-nak…"
              value={message}
            />
            <button className="chat-send-large" aria-label="Üzenet küldése" onClick={onSend} type="button">↑</button>
          </div>
        </section>

        <aside className="chat-context">
          <section className="glass-panel">
            <p className="eyebrow">AKTÍV ÚTVONAL</p>
            <h3>{provider}</h3>
            <span className="route-badge">{dataRoute}</span>
            <p>A Core választ providert és minden külső adatküldés előtt érvényesíti a szabályokat.</p>
          </section>
          <section className="glass-panel approval-preview">
            <p className="eyebrow">MŰVELETI JAVASLAT</p>
            <strong>2</strong>
            <h3>jóváhagyásra vár</h3>
            <p>A chat csak javaslatot hoz létre; végrehajtást nem indít közvetlenül.</p>
            <button type="button">Javaslatok megtekintése</button>
          </section>
        </aside>
      </div>
    </section>
  );
}

function CapabilitiesView() {
  const [filter, setFilter] = useState("Összes");
  const agents = [
    { name: "Core Orchestrator", role: "Döntések és feladatirányítás", state: "Aktív", tone: "green", capabilities: ["Tervezés", "Jóváhagyás", "Delegálás"] },
    { name: "Visual Agent", role: "Felületek és vizuális élmény", state: "Aktív", tone: "blue", capabilities: ["Dashboard", "Animáció", "Akadálymentesség"] },
    { name: "System Agent", role: "Helyi rendszermegfigyelés", state: "Korlátozott", tone: "gold", capabilities: ["Monitorok", "Diagnosztika", "Javaslat"] },
  ];
  const capabilityRows = [
    ["Fájlrendszer olvasása", "Elérhető", "Core policy", "Helyi"],
    ["Fájl módosítása", "Jóváhagyással", "Tulajdonos", "Helyi"],
    ["Program vezérlése", "Korlátozott", "Platformadapter", "Helyi"],
    ["AI-provider használata", "Nincs bekötve", "Provider gateway", "Külső"],
    ["Távoli hozzáférés", "Tervezett", "Trust + VPN", "Távoli"],
  ];
  const visibleRows = filter === "Összes" ? capabilityRows : capabilityRows.filter((row) => row[3] === filter);
  return (
    <section className="capabilities-view">
      <header className="capabilities-header glass-panel">
        <div>
          <p className="eyebrow">KÉPESSÉGTÁR</p>
          <h2>Képességek és Agentek</h2>
          <p>Átlátható állapotkép arról, mi észlelt, elérhető, engedélyezett vagy korlátozott.</p>
        </div>
        <div className="capability-summary">
          <span><strong>3</strong> Agent</span>
          <span><strong>5</strong> képesség</span>
          <span><strong>0</strong> közvetlen végrehajtás</span>
        </div>
      </header>

      <section className="agent-section">
        <div className="view-section-heading"><div><p className="eyebrow">AGENTEK</p><h3>Aktív szereplők</h3></div><span>Szimulált állapot</span></div>
        <div className="agent-grid">
          {agents.map((agent) => (
            <article className="agent-card glass-panel" key={agent.name}>
              <div className="agent-card-top"><span className={`agent-avatar agent-${agent.tone}`}>{agent.name.slice(0, 1)}</span><span className={`surface-status status-${agent.tone}`}>{agent.state}</span></div>
              <h3>{agent.name}</h3>
              <p>{agent.role}</p>
              <div className="agent-tags">{agent.capabilities.map((item) => <span key={item}>{item}</span>)}</div>
              <button type="button">Részletek és engedélyek</button>
            </article>
          ))}
        </div>
      </section>

      <section className="capability-table-panel glass-panel">
        <div className="view-section-heading">
          <div><p className="eyebrow">KÉPESSÉGEK</p><h3>Elérhetőség és végrehajtási határ</h3></div>
          <div className="capability-filters" role="group" aria-label="Képességszűrő">
            {["Összes", "Helyi", "Külső", "Távoli"].map((item) => <button className={filter === item ? "active" : ""} onClick={() => setFilter(item)} type="button" key={item}>{item}</button>)}
          </div>
        </div>
        <div className="capability-table" role="table" aria-label="Képességek">
          <div className="capability-row capability-head" role="row"><span>Képesség</span><span>Állapot</span><span>Végrehajtási út</span><span>Tér</span></div>
          {visibleRows.map(([name, state, path, space]) => (
            <div className="capability-row" role="row" key={name}><strong>{name}</strong><span>{state}</span><span>{path}</span><span>{space}</span></div>
          ))}
        </div>
      </section>
    </section>
  );
}

function IntegrationsView() {
  const [category, setCategory] = useState("Összes");
  const items = [
    { name: "macOS adapter", category: "Platform", icon: "⌘", status: "Szimulált", tone: "green", detail: "A natív rendszerfunkciók későbbi, Core-on átmenő végrehajtási rétege.", route: "Helyi · platformadapter" },
    { name: "Hangrendszer", category: "Program", icon: "◌", status: "Előkészítve", tone: "blue", detail: "Mikrofon, rendszerhangok és hangvezérelt vizualizáció kapcsolata.", route: "Helyi · engedélyköteles" },
    { name: "Fájlrendszer", category: "Program", icon: "▱", status: "Korlátozott", tone: "gold", detail: "Olvasási és módosítási szándékok, tulajdonosi jóváhagyási határral.", route: "Helyi · Core policy" },
    { name: "Helyi AI", category: "AI-provider", icon: "◎", status: "Tervezett", tone: "blue", detail: "Eszközön futó modell, külső adatküldés nélkül.", route: "Helyi · provider gateway" },
    { name: "Felhős AI-provider", category: "AI-provider", icon: "◇", status: "Nincs bekötve", tone: "gold", detail: "Távoli intelligenciaszolgáltatás, csak látható adatútvonallal és szabályellenőrzéssel.", route: "Külső · jóváhagyással" },
    { name: "Távoli kliens", category: "Távoli", icon: "⌁", status: "Későbbi fázis", tone: "gold", detail: "Hitelesített eszközös és webes hozzáférés VPN-en keresztül.", route: "Távoli · Trust + VPN" },
  ];
  const visibleItems = category === "Összes" ? items : items.filter((item) => item.category === category);
  return (
    <section className="integrations-view">
      <header className="integrations-header glass-panel">
        <div>
          <p className="eyebrow">KAPCSOLATI RÉTEG</p>
          <h2>Programok és AI-providerek</h2>
          <p>A felület minden kapcsolatot jelez, de a tényleges kérések kizárólag a Gatewayen és a Core-on haladhatnak át.</p>
        </div>
        <div className="integration-health">
          <span><i className="event-green" /> 1 előkészítve</span>
          <span><i className="event-gold" /> 5 tervezett vagy korlátozott</span>
        </div>
      </header>

      <div className="integration-toolbar">
        <div className="integration-filters" role="group" aria-label="Integrációszűrő">
          {["Összes", "Platform", "Program", "AI-provider", "Távoli"].map((item) => (
            <button className={category === item ? "active" : ""} onClick={() => setCategory(item)} type="button" key={item}>{item}</button>
          ))}
        </div>
        <button className="add-integration" type="button"><span>＋</span> Kapcsolat hozzáadása</button>
      </div>

      <div className="integration-grid">
        {visibleItems.map((item) => (
          <article className="integration-item glass-panel" key={item.name}>
            <div className="integration-item-top">
              <span className={`integration-icon integration-${item.tone}`}>{item.icon}</span>
              <span className={`surface-status status-${item.tone}`}>{item.status}</span>
            </div>
            <p className="eyebrow">{item.category}</p>
            <h3>{item.name}</h3>
            <p>{item.detail}</p>
            <div className="integration-route"><span>Útvonal</span><strong>{item.route}</strong></div>
            <button type="button">Részletek és beállítások</button>
          </article>
        ))}
      </div>

      <section className="gateway-boundary glass-panel">
        <span className="gateway-node">UI</span><i>→</i><span className="gateway-node">Gateway</span><i>→</i><span className="gateway-node core-node">Core</span><i>→</i><span className="gateway-node">Adapter / Provider</span>
        <p>Nincs közvetlen UI → program vagy UI → provider kapcsolat.</p>
      </section>
    </section>
  );
}

function PermissionsView() {
  const proposals = [
    { id: 1, title: "Dashboard-beállítás mentése", source: "Visual Agent", risk: "Alacsony", tone: "green", consequence: "A helyi felületi profil frissül ezen az eszközön.", reversible: "Igen · alaphelyzet visszaállítható", scope: "Helyi beállítások" },
    { id: 2, title: "Fájl módosítása", source: "System Agent", risk: "Közepes", tone: "gold", consequence: "Egy projektfájl tartalma megváltozik. A Preview nem hajtja végre.", reversible: "Igen · verzióból visszaállítható", scope: "1 kijelölt fájl" },
    { id: 3, title: "Külső provider használata", source: "Core Orchestrator", risk: "Magas", tone: "red", consequence: "A kijelölt beszélgetési tartalom elhagyhatja a helyi eszközt.", reversible: "Nem · az elküldött adat nem hívható vissza", scope: "Aktuális munkamenet" },
  ];
  const [selectedId, setSelectedId] = useState(1);
  const [confirmed, setConfirmed] = useState(false);
  const [decision, setDecision] = useState("");
  const selected = proposals.find((proposal) => proposal.id === selectedId) ?? proposals[0];
  function decide(value: string) {
    setDecision(`${selected.title}: ${value} · szimulált döntés`);
    setConfirmed(false);
  }
  return (
    <section className="permissions-view">
      <header className="permissions-header glass-panel">
        <div>
          <p className="eyebrow">CORE POLICY</p>
          <h2>Engedélyek és jóváhagyások</h2>
          <p>A felület következményt mutat és tulajdonosi szándékot közvetít; közvetlenül semmit nem hajt végre.</p>
        </div>
        <div className="permission-count"><strong>3</strong><span>függő javaslat</span></div>
      </header>

      {decision && <div className="decision-toast" role="status"><span>✓</span>{decision}<button aria-label="Értesítés bezárása" onClick={() => setDecision("")} type="button">×</button></div>}

      <div className="permissions-grid">
        <section className="proposal-list glass-panel" aria-label="Műveleti javaslatok">
          <div className="proposal-list-heading"><div><p className="eyebrow">DÖNTÉSRE VÁR</p><h3>Műveleti javaslatok</h3></div><button type="button">Szűrés</button></div>
          {proposals.map((proposal) => (
            <button className={selectedId === proposal.id ? "proposal-row active" : "proposal-row"} onClick={() => { setSelectedId(proposal.id); setConfirmed(false); }} type="button" key={proposal.id}>
              <span className={`proposal-risk risk-${proposal.tone}`} />
              <span><strong>{proposal.title}</strong><small>{proposal.source} · {proposal.scope}</small></span>
              <em className={`surface-status status-${proposal.tone}`}>{proposal.risk}</em>
            </button>
          ))}
        </section>

        <section className="proposal-detail glass-panel" aria-live="polite">
          <div className="proposal-detail-heading">
            <div><p className="eyebrow">KÖVETKEZMÉNY-ELŐNÉZET</p><h3>{selected.title}</h3></div>
            <span className={`surface-status status-${selected.tone}`}>{selected.risk} kockázat</span>
          </div>
          <dl>
            <div><dt>Kezdeményező</dt><dd>{selected.source}</dd></div>
            <div><dt>Hatókör</dt><dd>{selected.scope}</dd></div>
            <div><dt>Várható következmény</dt><dd>{selected.consequence}</dd></div>
            <div><dt>Visszavonhatóság</dt><dd>{selected.reversible}</dd></div>
            <div><dt>Végrehajtási út</dt><dd>UI → Gateway → Core → engedélyezett adapter</dd></div>
          </dl>
          {selected.risk === "Magas" && (
            <label className="high-risk-confirm"><input checked={confirmed} onChange={(event) => setConfirmed(event.target.checked)} type="checkbox" /><span><strong>Értem a következményt</strong><small>A jóváhagyás csak ezután válik elérhetővé.</small></span></label>
          )}
          <div className="permission-actions">
            <button className="reject-action" onClick={() => decide("elutasítva")} type="button">Elutasítás</button>
            <button className="approve-action" disabled={selected.risk === "Magas" && !confirmed} onClick={() => decide("jóváhagyva")} type="button">Jóváhagyás Preview-ban</button>
          </div>
          <p className="permission-disclaimer">Ez a prototípus nem végez valódi fájl-, rendszer- vagy provider-műveletet.</p>
        </section>
      </div>
    </section>
  );
}

function ActivityView() {
  const events = [
    { id: 1, category: "Core", title: "Döntési folyamat befejezve", detail: "A Core szimulált választ készített a helyi munkamenetben.", time: "14:31", result: "Sikeres", tone: "green", source: "Core Orchestrator", route: "Chat → Gateway → Core" },
    { id: 2, category: "Agent", title: "Visual Agent állapotot frissített", detail: "A Dashboard vizuális állapota Folyamatban módra váltott.", time: "14:30", result: "Sikeres", tone: "blue", source: "Visual Agent", route: "View Model → Dashboard" },
    { id: 3, category: "Rendszer", title: "Helyi monitorok ellenőrizve", detail: "CPU, memória, tárhely és hálózat szimulált értékei frissültek.", time: "14:29", result: "Stabil", tone: "green", source: "Preview Simulator", route: "Simulator → View Model" },
    { id: 4, category: "Jóváhagyás", title: "Providerhasználat döntésre vár", detail: "Magas kockázatú, külső adatútvonalat érintő javaslat.", time: "14:27", result: "Függőben", tone: "gold", source: "Core Policy", route: "Core → Approval Gateway" },
    { id: 5, category: "Rendszer", title: "Távoli kapcsolat nem konfigurált", detail: "A Trust és VPN réteg még nincs bekötve a Preview felületbe.", time: "14:25", result: "Ismeretlen", tone: "red", source: "Connection Monitor", route: "Remote Adapter → nincs kapcsolat" },
  ];
  const [filter, setFilter] = useState("Összes");
  const [selectedId, setSelectedId] = useState(1);
  const filtered = filter === "Összes" ? events : events.filter((event) => event.category === filter);
  const selected = events.find((event) => event.id === selectedId) ?? events[0];
  return (
    <section className="activity-view">
      <header className="activity-header glass-panel">
        <div><p className="eyebrow">ESEMÉNYNAPLÓ</p><h2>Élő aktivitás</h2><p>A Core, Agentek és adapterek eseményei egy közös, visszakövethető idővonalon.</p></div>
        <div className="activity-live"><i /> Preview eseményfolyam aktív</div>
      </header>
      <div className="activity-toolbar">
        <div role="group" aria-label="Eseményszűrő">
          {["Összes", "Core", "Agent", "Rendszer", "Jóváhagyás"].map((item) => <button className={filter === item ? "active" : ""} onClick={() => setFilter(item)} type="button" key={item}>{item}</button>)}
        </div>
        <button type="button">Napló exportálása</button>
      </div>
      <div className="activity-layout">
        <section className="activity-timeline glass-panel" aria-label="Események">
          {filtered.map((event) => (
            <button className={selectedId === event.id ? "timeline-event active" : "timeline-event"} onClick={() => setSelectedId(event.id)} type="button" key={event.id}>
              <span className={`timeline-dot timeline-${event.tone}`} />
              <span><small>{event.category} · {event.time}</small><strong>{event.title}</strong><p>{event.detail}</p></span>
              <em className={`surface-status status-${event.tone}`}>{event.result}</em>
            </button>
          ))}
        </section>
        <aside className="event-inspector glass-panel">
          <p className="eyebrow">ESEMÉNYRÉSZLETEK</p>
          <span className={`surface-status status-${selected.tone}`}>{selected.result}</span>
          <h3>{selected.title}</h3>
          <p>{selected.detail}</p>
          <dl>
            <div><dt>Időpont</dt><dd>Ma · {selected.time}</dd></div>
            <div><dt>Forrás</dt><dd>{selected.source}</dd></div>
            <div><dt>Kategória</dt><dd>{selected.category}</dd></div>
            <div><dt>Útvonal</dt><dd>{selected.route}</dd></div>
            <div><dt>Hitelesség</dt><dd>Szimulált Preview-adat</dd></div>
          </dl>
          <button type="button">Kapcsolódó nézet megnyitása</button>
        </aside>
      </div>
    </section>
  );
}

type SelfModelStatus = "LIVE" | "PREVIEW" | "VISION" | "UNKNOWN" | "RESTRICTED" | "ERROR";

function MonitorCenterView() {
  const [lastUpdate, setLastUpdate] = useState("most · szimulált");
  const [pinned, setPinned] = useState<string[]>(["CPU", "Memória"]);
  const metrics = [
    { name: "CPU", value: "28%", detail: "2,4 GHz · 8 mag", amount: 28, tone: "cyan", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Memória", value: "46%", detail: "7,3 / 16 GB", amount: 46, tone: "green", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Tárhely", value: "62%", detail: "620 GB / 1 TB", amount: 62, tone: "gold", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Hálózat", value: "38%", detail: "↓ 312 · ↑ 285 Mbps", amount: 38, tone: "cyan", source: "Preview Simulator", status: "PREVIEW" },
  ];
  const unavailable = [
    { name: "Hőmérséklet", value: "Nem érhető el", detail: "Nincs csatlakoztatott platformérzékelő", status: "UNKNOWN" },
    { name: "Akkumulátor", value: "Ismeretlen", detail: "Az eszköztípus nincs hitelesítve", status: "UNKNOWN" },
    { name: "Folyamatlista", value: "Hozzáférés szükséges", detail: "Platformengedély és Core Policy szükséges", status: "RESTRICTED" },
    { name: "Swap", value: "Nincs adat", detail: "A Preview Simulator nem szolgáltat értéket", status: "UNKNOWN" },
  ];
  const togglePinned = (name: string) => setPinned((items) => items.includes(name) ? items.filter((item) => item !== name) : [...items, name]);
  return (
    <section className="monitor-center-view">
      <header className="monitor-center-header glass-panel">
        <div>
          <p className="eyebrow">D.9 · RENDSZERÁLLAPOT</p>
          <h2>Monitorok</h2>
          <p>Minden érték mellett látható az eredet és a frissesség. A jelenlegi számok kizárólag demonstrációs adatok.</p>
        </div>
        <div className="monitor-update">
          <span className="origin-badge origin-preview">PREVIEW</span>
          <small>Frissítve: {lastUpdate}</small>
          <button onClick={() => setLastUpdate(new Date().toLocaleTimeString("hu-HU", { hour: "2-digit", minute: "2-digit", second: "2-digit" }) + " · szimulált")} type="button">Szimulált frissítés</button>
        </div>
      </header>

      <div className="monitor-metric-grid">
        {metrics.map((metric) => (
          <article className="monitor-metric-card glass-panel" key={metric.name}>
            <header><span className={`metric-icon metric-${metric.tone}`}>◉</span><span className="origin-badge origin-preview">{metric.status}</span></header>
            <p>{metric.name}</p>
            <strong>{metric.value}</strong>
            <small>{metric.detail}</small>
            <div className="metric-track"><i className={`metric-fill metric-${metric.tone}`} style={{ width: `${metric.amount}%` }} /></div>
            <footer><span>{metric.source}</span><button className={pinned.includes(metric.name) ? "pinned" : ""} onClick={() => togglePinned(metric.name)} type="button">{pinned.includes(metric.name) ? "Widgeten" : "Widgethez adás"}</button></footer>
          </article>
        ))}
      </div>

      <div className="monitor-lower-grid">
        <section className="monitor-unavailable glass-panel">
          <div className="view-section-heading"><div><p className="eyebrow">NEM IGAZOLT ADATOK</p><h3>Hiányzó és korlátozott érzékelők</h3></div><span className="origin-badge origin-unknown">4 JELZÉS</span></div>
          <div className="unavailable-list">
            {unavailable.map((item) => (
              <article key={item.name}>
                <span className={`origin-badge origin-${item.status.toLowerCase()}`}>{item.status}</span>
                <div><strong>{item.name}</strong><small>{item.detail}</small></div>
                <em>{item.value}</em>
              </article>
            ))}
          </div>
        </section>
        <aside className="monitor-widget-preview glass-panel">
          <p className="eyebrow">LEVÁLASZTHATÓ WIDGET</p>
          <h3>Gépállapot</h3>
          <span className="origin-badge origin-preview">PREVIEW</span>
          <div>
            {metrics.filter((metric) => pinned.includes(metric.name)).map((metric) => (
              <span key={metric.name}><small>{metric.name}</small><strong>{metric.value}</strong></span>
            ))}
            {!pinned.length && <p>Nincs kiválasztott monitor.</p>}
          </div>
          <small>A valódi asztali leválasztást később a natív platformhéj végzi.</small>
        </aside>
      </div>
    </section>
  );
}

function SystemSelfModelView() {
  const systems: Array<{
    name: string;
    status: SelfModelStatus;
    value: string;
    detail: string;
    source: string;
    confidence: string;
    icon: string;
  }> = [
    { name: "Core", status: "PREVIEW", value: "Folyamatban", detail: "A felület szimulált Core-állapotot jelenít meg. Valódi Gateway-kapcsolat még nincs.", source: "Preview Simulator", confidence: "Szimulált", icon: "◎" },
    { name: "Security", status: "VISION", value: "Védelmi modell tervezve", detail: "A Security 4.7–4.8 elvek ismertek, de a Dashboard még nem kap hiteles védelmi állapotot.", source: "Vizuális specifikáció", confidence: "Tervezett", icon: "◇" },
    { name: "Workspace", status: "LIVE", value: "ALL-is-One_Project", detail: "A helyi fejlesztési munkatér elérhető ebben a Preview-környezetben.", source: "Local Preview Runtime", confidence: "Helyi UI-adat", icon: "▱" },
    { name: "AI", status: "PREVIEW", value: "Helyi szimulátor", detail: "Nincs valódi modell- vagy providerhívás. A válaszok demonstrációs tartalmak.", source: "Preview Provider Adapter", confidence: "Szimulált", icon: "✦" },
    { name: "Platform", status: "PREVIEW", value: "macOS", detail: "A platform megjelenítése ismert, de nincs élő platformadapterből hitelesített állapot.", source: "Preview konfiguráció", confidence: "Nem hitelesített", icon: "⌘" },
    { name: "Git", status: "UNKNOWN", value: "Nincs Core-adat", detail: "A Dashboard nem állíthatja, hogy a munkatér tiszta, amíg ezt hiteles adapter nem igazolja.", source: "Nincs csatlakoztatva", confidence: "Ismeretlen", icon: "⌁" },
    { name: "Context", status: "PREVIEW", value: "Helyi munkamenet", detail: "A felületi munkamenet létezik, de nem valódi Core Context objektumból származik.", source: "UI munkamenet", confidence: "Szimulált", icon: "◌" },
    { name: "Approved Actions", status: "PREVIEW", value: "2 függő javaslat", detail: "A jóváhagyások kezelhetők a felületen, de végrehajtási kérés nem indul.", source: "Approval Simulator", confidence: "Szimulált", icon: "✓" },
    { name: "Trust Network", status: "VISION", value: "Távoli kapcsolat tervezve", detail: "A hitelesített távoli kliens, Trust és VPN réteg későbbi fázis.", source: "D.15 roadmap", confidence: "Tervezett", icon: "⌁" },
    { name: "Memory", status: "VISION", value: "Helyi memória koncepció", detail: "A hosszú távú memória adatforrása és tulajdonosi szabályai még nincsenek bekötve.", source: "Self Model koncepció", confidence: "Tervezett", icon: "◫" },
  ];
  const [selectedName, setSelectedName] = useState("Core");
  const selected = systems.find((system) => system.name === selectedName) ?? systems[0];
  const statusCounts = systems.reduce<Record<SelfModelStatus, number>>((counts, system) => {
    counts[system.status] += 1;
    return counts;
  }, { LIVE: 0, PREVIEW: 0, VISION: 0, UNKNOWN: 0, RESTRICTED: 0, ERROR: 0 });
  return (
    <section className="self-model-view">
      <header className="self-model-header glass-panel">
        <div>
          <p className="eyebrow">ALL-IS-ONE SELF MODEL</p>
          <h2>Mit lát és mit tud a rendszer?</h2>
          <p>Emberileg értelmezhető rendszerkép arról, mi élő, mi szimulált, mi tervezett és mi ismeretlen.</p>
        </div>
        <div className="self-model-summary">
          <span className="origin-live"><strong>{statusCounts.LIVE}</strong> LIVE</span>
          <span className="origin-preview"><strong>{statusCounts.PREVIEW}</strong> PREVIEW</span>
          <span className="origin-vision"><strong>{statusCounts.VISION}</strong> VISION</span>
          <span className="origin-unknown"><strong>{statusCounts.UNKNOWN}</strong> UNKNOWN</span>
        </div>
      </header>

      <div className="self-model-layout">
        <section className="self-model-grid" aria-label="Rendszerterületek">
          {systems.map((system) => (
            <button className={selectedName === system.name ? "self-model-card glass-panel active" : "self-model-card glass-panel"} onClick={() => setSelectedName(system.name)} type="button" key={system.name}>
              <span className="self-model-icon">{system.icon}</span>
              <span className={`origin-badge origin-${system.status.toLowerCase()}`}>{system.status}</span>
              <strong>{system.name}</strong>
              <p>{system.value}</p>
              <small>{system.source}</small>
            </button>
          ))}
        </section>

        <aside className="self-model-inspector glass-panel">
          <div className="inspector-orbit"><span>{selected.icon}</span><i /></div>
          <span className={`origin-badge origin-${selected.status.toLowerCase()}`}>{selected.status}</span>
          <p className="eyebrow">{selected.name}</p>
          <h3>{selected.value}</h3>
          <p>{selected.detail}</p>
          <dl>
            <div><dt>Adatforrás</dt><dd>{selected.source}</dd></div>
            <div><dt>Bizonyosság</dt><dd>{selected.confidence}</dd></div>
            <div><dt>Core-kapcsolat</dt><dd>{selected.status === "LIVE" ? "Helyi UI-adat" : selected.status === "PREVIEW" ? "Simulator adapter" : "Nincs bekötve"}</dd></div>
          </dl>
          <button type="button">Kapcsolódó felület megnyitása</button>
        </aside>
      </div>

      <footer className="self-model-legend glass-panel">
        <span><i className="origin-live" />LIVE — hiteles helyi adat</span>
        <span><i className="origin-preview" />PREVIEW — működő szimuláció</span>
        <span><i className="origin-vision" />VISION — tervezett képesség</span>
        <span><i className="origin-unknown" />UNKNOWN — nincs elég adat</span>
        <span><i className="origin-restricted" />RESTRICTED — szabály korlátozza</span>
        <span><i className="origin-error" />ERROR — igazolt hiba</span>
      </footer>
    </section>
  );
}

function OwnerTrustView({ ownerName, onOwnerName }: { ownerName: string; onOwnerName: (name: string) => void }) {
  const [remoteEnabled, setRemoteEnabled] = useState(false);
  const [showRiskInfo, setShowRiskInfo] = useState(false);
  const [profileOpen, setProfileOpen] = useState(false);
  const [transferOpen, setTransferOpen] = useState(false);
  const [transferResult, setTransferResult] = useState("");
  const [qrPreviewOpen, setQrPreviewOpen] = useState(false);
  const [mobileProfileTrusted, setMobileProfileTrusted] = useState(true);
  const [newMachineApproved, setNewMachineApproved] = useState(false);
  const [onboardingOpen, setOnboardingOpen] = useState(false);
  const [onboardingStep, setOnboardingStep] = useState(0);
  const [ownerNameDraft, setOwnerNameDraft] = useState(ownerName);
  const ownerInitial = ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G";
  const onboardingSteps = [
    {
      symbol: "⌘",
      eyebrow: "1 / 3 · HELYI TULAJDONOS",
      title: "Ez a te ALL-is-One rendszered",
      body: "Az aktuálisan feloldott macOS-felhasználót tekintjük a helyi tulajdonosnak. Ugyanezen a megbízható gépen nincs szükség külön ALL-is-One-bejelentkezésre.",
      note: "Preview: a valódi OS-azonosítást később a platformadapter igazolja.",
    },
    {
      symbol: "◉",
      eyebrow: "2 / 3 · HELYI ELSŐBBSÉG",
      title: "A személyes működés helyben marad",
      body: "A memória, a beállítások és az eszközkötés alapértelmezésben ehhez a géphez tartozik. Opcionális profiladatokat csak kényelmi és helyreállítási célból kérünk.",
      note: "Az ALL-is-One nem tárol OS-jelszót, Apple Account-jelszót vagy biometrikus adatot.",
    },
    {
      symbol: "◇",
      eyebrow: "3 / 3 · BIZTONSÁGI HATÁR",
      title: "Csak akkor kérünk megerősítést, amikor indokolt",
      body: "Normál helyi használat közvetlen marad. Új gép, tulajdonosváltás vagy magas kockázatú művelet esetén a Core külön tulajdonosi igazolást kér.",
      note: "Az új gép igazolható passkeyjel, megbízható eszközzel, mobil ALL-is-One profillal vagy helyreállítással.",
    },
  ];
  const onboarding = onboardingSteps[onboardingStep];
  return (
    <section className="owner-view">
      <header className="owner-header glass-panel">
        <div className="owner-identity">
          <span className="owner-avatar-large">{ownerInitial}</span>
          <div>
            <p className="eyebrow">TULAJDONOSI MUNKAMENET</p>
            <h2>{ownerName}</h2>
            <p>Az aktuális helyi OS-felhasználó az ALL-is-One értelmezhető tulajdonosa.</p>
          </div>
        </div>
        <div className="owner-session-state">
          <span className="origin-badge origin-preview">PREVIEW</span>
          <strong><i /> Aktív · helyi</strong>
          <small>Teendő nincs</small>
          <button onClick={() => { setOnboardingStep(0); setOnboardingOpen(true); }} type="button">Első indítás áttekintése</button>
        </div>
      </header>

      {onboardingOpen && (
        <div className="owner-onboarding-backdrop" role="presentation">
          <section aria-labelledby="owner-onboarding-title" aria-modal="true" className="owner-onboarding-dialog glass-panel" role="dialog">
            <button aria-label="Első indítás bezárása" className="owner-onboarding-close" onClick={() => setOnboardingOpen(false)} type="button">×</button>
            <div className="owner-onboarding-progress" aria-label={`${onboardingStep + 1}. lépés a 3-ból`}>
              {onboardingSteps.map((_, index) => <i className={index <= onboardingStep ? "active" : ""} key={index} />)}
            </div>
            <span className="owner-onboarding-symbol">{onboarding.symbol}</span>
            <p className="eyebrow">{onboarding.eyebrow}</p>
            <h2 id="owner-onboarding-title">{onboarding.title}</h2>
            <p>{onboarding.body}</p>
            <aside>{onboarding.note}</aside>
            <div className="owner-onboarding-actions">
              <button disabled={onboardingStep === 0} onClick={() => setOnboardingStep((value) => Math.max(0, value - 1))} type="button">Vissza</button>
              {onboardingStep < onboardingSteps.length - 1 ? (
                <button className="primary" onClick={() => setOnboardingStep((value) => value + 1)} type="button">Tovább</button>
              ) : (
                <button className="primary" onClick={() => setOnboardingOpen(false)} type="button">Értem, folytatás</button>
              )}
            </div>
            <small className="owner-onboarding-footnote">Nincs fióklétrehozás · nincs új jelszó · nincs kötelező adatmegadás</small>
          </section>
        </div>
      )}

      <div className="owner-layout">
        <section className="owner-overview glass-panel">
          <div className="view-section-heading"><div><p className="eyebrow">IDENTITÁS ÉS BIZALOM</p><h3>Tulajdonosi kapcsolat</h3></div><span className="surface-status status-green">Súrlódásmentes</span></div>
          <dl className="owner-facts">
            <div><dt>Identitás forrása</dt><dd><strong>macOS-felhasználó</strong><small>Preview konfiguráció · OS adapter még nincs bekötve</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>OS-szerepkör</dt><dd><strong>Rendszergazda</strong><small>A felület nem kér külön ALL-is-One-fiókot</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>Platformhitelesítés</dt><dd><strong>OS által kezelt</strong><small>Touch ID vagy rendszerjelszó csak indokolt esetben</small></dd><span className="origin-badge origin-vision">VISION</span></div>
            <div><dt>Tulajdonosi hozzáférés</dt><dd><strong>Aktív</strong><small>Normál használathoz nincs további belépés</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>Memória</dt><dd><strong>Helyi</strong><small>Nem kapcsolódik külön felhős identitáshoz</small></dd><span className="origin-badge origin-vision">VISION</span></div>
          </dl>
        </section>

        <aside className="owner-assurance glass-panel">
          <div className="trust-ring"><span>OS</span><i /></div>
          <p className="eyebrow">MUNKAMENET BIZONYOSSÁGA</p>
          <h3>Helyi OS-bizalom</h3>
          <p>A Preview az OS által már feloldott helyi munkamenetet tekinti a tulajdonosi kapcsolat alapjának.</p>
          <div className="assurance-meter"><span style={{ width: "72%" }} /></div>
          <small>Preview assurance · valódi értéket később a Core és a platformadapter ad</small>
        </aside>
      </div>

      <div className="owner-policy-grid">
        <section className="owner-policy-card glass-panel">
          <span className="policy-icon">✓</span>
          <div><p className="eyebrow">NORMÁL HASZNÁLAT</p><h3>Nincs újrahitelesítés</h3><p>Dashboard, helyi chat, megfigyelés és alacsony kockázatú felületi műveletek.</p></div>
          <span className="surface-status status-green">Automatikus</span>
        </section>
        <section className="owner-policy-card glass-panel">
          <span className="policy-icon policy-gold">◇</span>
          <div><p className="eyebrow">MAGAS KOCKÁZAT</p><h3>OS-megerősítés szükséges</h3><p>Érzékeny külső adatküldés, tulajdonosváltás vagy biztonsági szabály módosítása.</p></div>
          <button onClick={() => setShowRiskInfo((value) => !value)} type="button">Mikor szükséges?</button>
        </section>
      </div>

      {showRiskInfo && (
        <section className="risk-info-panel glass-panel">
          <p><strong>Az ALL-is-One nem kér platformjelszót.</strong> A megerősítést mindig az operációs rendszer natív felülete végzi.</p>
          <span>Touch ID / rendszerhitelesítés · későbbi platformadapter</span>
        </section>
      )}

      <section className="continuity-panel glass-panel">
        <div className="continuity-heading">
          <div>
            <p className="eyebrow">TULAJDONOSI FOLYTONOSSÁG</p>
            <h3>Ez a gép megbízható</h3>
            <p>Az eszközkulcs, az Owner ID és a helyi OS-munkamenet együtt biztosítja a folytonosságot.</p>
          </div>
          <span className="origin-badge origin-preview">PREVIEW</span>
        </div>
        <div className="continuity-chain">
          <span><i>G</i><strong>Owner ID</strong><small>AIO-••••-7F2A</small></span>
          <em>＋</em>
          <span><i>⌘</i><strong>Eszközkulcs</strong><small>Ehhez a géphez kötve</small></span>
          <em>＋</em>
          <span><i>✓</i><strong>OS-munkamenet</strong><small>Helyben feloldva</small></span>
          <em>＝</em>
          <span className="continuity-result"><i>●</i><strong>Folytonos bizalom</strong><small>Nincs bejelentkezés</small></span>
        </div>
      </section>

      <div className="owner-transfer-grid">
        <section className="owner-data-card glass-panel">
          <div>
            <p className="eyebrow">OPCIONÁLIS TULAJDONOSI ADATOK</p>
            <h3>Profil és helyreállítás</h3>
            <p>A megadott adatok kényelmi és helyreállítási célúak, nem helyettesítik a kriptográfiai hitelesítést.</p>
          </div>
          <button onClick={() => setProfileOpen((value) => !value)} type="button">{profileOpen ? "Bezárás" : "Adatok megadása"}</button>
          {profileOpen && (
            <form className="owner-profile-form" onSubmit={(event) => event.preventDefault()}>
              <label>Megjelenített név vagy becenév<input onChange={(event) => setOwnerNameDraft(event.target.value)} value={ownerNameDraft} type="text" /></label>
              <label>Kapcsolattartási cím<input placeholder="Opcionális" type="email" /></label>
              <label>Megbízható eszköz neve<input defaultValue="Gábor Macje" type="text" /></label>
              <label className="profile-consent"><input type="checkbox" /> Helyreállítási értesítések engedélyezése</label>
              <button onClick={() => onOwnerName(ownerNameDraft.trim() || ownerName)} type="submit">Helyi profil mentése</button>
              <small>Jelszót, biometrikus adatot vagy Apple Account-hitelesítőt nem tárolunk.</small>
            </form>
          )}
        </section>

        <section className="device-transfer-card glass-panel">
          <div>
            <p className="eyebrow">GÉPVÁLTÁS</p>
            <h3>Új eszköz tulajdonosi átkötése</h3>
            <p>Új gépen az azonos név vagy rendszergazdai szerepkör nem elegendő. Tulajdonosi igazolás szükséges.</p>
          </div>
          <button onClick={() => { setTransferOpen((value) => !value); setTransferResult(""); setQrPreviewOpen(false); }} type="button">{transferOpen ? "Bezárás" : "Gépváltás szimulálása"}</button>
          {transferOpen && (
            <div className="transfer-flow">
              <span className="origin-badge origin-vision">ÚJ ESZKÖZ · VISION</span>
              <p>Válassz tulajdonosi igazolási módot:</p>
              <button onClick={() => setTransferResult("Passkey ellenőrzés előkészítve · szimulált")} type="button"><strong>Passkey használata</strong><small>Platformhitelesítő vagy szinkronizált passkey</small></button>
              <button onClick={() => setTransferResult("Jóváhagyási kérés elküldve a megbízható eszközre · szimulált")} type="button"><strong>Megbízható eszköz jóváhagyása</strong><small>A jelenlegi gépen jelenik meg a kérés</small></button>
              <button onClick={() => { setQrPreviewOpen((value) => !value); setTransferResult(""); }} type="button"><strong>Mobil ALL-is-One profillal</strong><small>QR-belépés csak már hitelesített mobil profillal</small></button>
              {qrPreviewOpen && (
                <div className="mobile-qr-preview">
                  <div className="qr-visual" aria-label="Szimulált egyszer használatos QR-kód">
                    {Array.from({ length: 49 }, (_, index) => <i className={(index * 7 + index % 5 + Math.floor(index / 7) * 3) % 4 !== 0 ? "filled" : ""} key={index} />)}
                  </div>
                  <div>
                    <span className="origin-badge origin-vision">MOBIL PROFIL SZÜKSÉGES</span>
                    <strong>Nyisd meg a mobil ALL-is-One alkalmazást</strong>
                    <p>A QR-kód önmagában nem hitelesít. A mobilon már aktív, tulajdonoshoz kötött ALL-is-One profil hagyja jóvá az új gépet.</p>
                    <small>Egyszer használatos kérés · rövid lejárat · Preview, valódi kapcsolat nem jön létre</small>
                    <button onClick={() => setTransferResult(mobileProfileTrusted ? "Mobilprofil felismerve · tulajdonosi jóváhagyásra vár" : "Nincs aktív, hitelesített mobilprofil · QR-belépés nem használható")} type="button">Szimulált beolvasás</button>
                    {transferResult.includes("jóváhagyásra vár") && (
                      <button onClick={() => { setNewMachineApproved(true); setTransferResult("Új gép jóváhagyva · szimulált eszközkötés létrejött"); }} type="button">Jóváhagyás szimulálása mobilon</button>
                    )}
                  </div>
                </div>
              )}
              <button onClick={() => setTransferResult("Helyreállítási folyamat megnyitva · szimulált")} type="button"><strong>Helyreállítás</strong><small>Helyreállítási kulcs vagy biztonsági eszköz</small></button>
              <button onClick={() => setTransferResult("Új, különálló ALL-is-One példány választva · szimulált")} type="button"><strong>Új ALL-is-One létrehozása</strong><small>A korábbi Owner ID nem kerül átvételre</small></button>
              {transferResult && <output>{transferResult}</output>}
            </div>
          )}
        </section>
      </div>

      <section className="remote-trust-panel glass-panel">
        <div>
          <p className="eyebrow">TÁVOLI HOZZÁFÉRÉS</p>
          <h3>{remoteEnabled ? "Előkészítés alatt" : "Kikapcsolva"}</h3>
          <p>A távoli hozzáférés külön Trust Network, eszközkötés és VPN után engedélyezhető.</p>
        </div>
        <span className="origin-badge origin-vision">VISION</span>
        <label className="owner-switch">
          <input checked={remoteEnabled} onChange={(event) => setRemoteEnabled(event.target.checked)} type="checkbox" />
          <span>{remoteEnabled ? "Szimulált előkészítés" : "Kikapcsolva"}</span>
        </label>
      </section>

      <section className="trust-devices-panel glass-panel">
        <div className="view-section-heading">
          <div><p className="eyebrow">TRUST NETWORK · ESZKÖZÖK</p><h3>Tulajdonosi eszközkötések</h3></div>
          <span className="origin-badge origin-vision">VISION</span>
        </div>
        <p className="trust-devices-intro">Itt lesz látható, mely eszközök igazolhatják a tulajdonost. A Preview nem hoz létre valódi kulcsot, VPN-kapcsolatot vagy távoli hozzáférést.</p>
        <div className="trusted-device-list">
          <article>
            <span className="device-symbol">⌘</span>
            <div><strong>Gábor Macje</strong><small>Ez az eszköz · helyi OS-munkamenet</small></div>
            <span className="surface-status status-green">Megbízható</span>
            <button disabled type="button">Aktuális gép</button>
          </article>
          <article className={!mobileProfileTrusted ? "device-revoked" : ""}>
            <span className="device-symbol">▯</span>
            <div><strong>Mobil ALL-is-One profil</strong><small>{mobileProfileTrusted ? "Tulajdonosi jóváhagyásra használható" : "A kapcsolat visszavonva"}</small></div>
            <span className={`surface-status ${mobileProfileTrusted ? "status-green" : "status-red"}`}>{mobileProfileTrusted ? "Hitelesített" : "Visszavonva"}</span>
            <button onClick={() => { setMobileProfileTrusted((value) => !value); setNewMachineApproved(false); setTransferResult(""); }} type="button">{mobileProfileTrusted ? "Visszavonás" : "Preview visszaállítás"}</button>
          </article>
          {newMachineApproved && (
            <article>
              <span className="device-symbol">◇</span>
              <div><strong>Új ALL-is-One gép</strong><small>Mobilprofil által jóváhagyott · szimulált kötés</small></div>
              <span className="surface-status status-gold">Függőben</span>
              <button onClick={() => setNewMachineApproved(false)} type="button">Eltávolítás</button>
            </article>
          )}
        </div>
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
  const [profileMenuOpen, setProfileMenuOpen] = useState(false);
  const [ownerName, setOwnerName] = useState("Gábor");
  const [message, setMessage] = useState("");
  const [sentMessages, setSentMessages] = useState<string[]>([]);
  const [uiProfile, setUiProfile] = useState<UiProfile>("Általános");
  const [fontScale, setFontScale] = useState(1);
  const [accent, setAccent] = useState("#2ed7ff");
  const [density, setDensity] = useState("Normál");
  const [features, setFeatures] = useState(["Gépállapot-monitor", "Gyors chat"]);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [preferencesReady, setPreferencesReady] = useState(false);
  const [chatProvider, setChatProvider] = useState("Helyi szimulátor");
  const [chatDataRoute, setChatDataRoute] = useState("Csak helyi");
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

  useEffect(() => {
    try {
      const saved = window.localStorage.getItem("all-is-one-ui-preferences");
      if (saved) {
        const value = JSON.parse(saved) as {
          profile?: UiProfile;
          fontScale?: number;
          accent?: string;
          density?: string;
          features?: string[];
          ownerName?: string;
        };
        if (value.profile) setUiProfile(value.profile);
        if (value.fontScale) setFontScale(value.fontScale);
        if (value.accent) setAccent(value.accent);
        if (value.density) setDensity(value.density);
        if (Array.isArray(value.features)) setFeatures(value.features);
        if (value.ownerName) setOwnerName(value.ownerName);
      }
    } catch {
      window.localStorage.removeItem("all-is-one-ui-preferences");
    }
    setPreferencesReady(true);
  }, []);

  useEffect(() => {
    if (!preferencesReady) return;
    window.localStorage.setItem("all-is-one-ui-preferences", JSON.stringify({
      profile: uiProfile,
      fontScale,
      accent,
      density,
      features,
      ownerName,
    }));
  }, [accent, density, features, fontScale, ownerName, preferencesReady, uiProfile]);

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

  function submitSuggestedMessage(text: string) {
    const trimmed = text.trim();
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
          {navItems.map(([label, icon, status]) => (
            <button
              className={activeNav === label ? "nav-item active" : "nav-item"}
              key={label}
              onClick={() => setActiveNav(label)}
              title={`${label} · ${status === "LOCAL" ? "helyi felületi beállítás" : status === "PREVIEW" ? "szimulált Preview" : "tervezett képesség"}`}
              type="button"
            >
              <span className="nav-icon">{icon}</span>
              <span>{label}</span>
              <span aria-label={status} className={`nav-origin nav-origin-${status.toLowerCase()}`}>{status === "PREVIEW" ? "P" : status === "VISION" ? "V" : "L"}</span>
            </button>
          ))}
        </nav>
        {features.includes("Gépállapot-monitor") && (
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
        )}
      </aside>

      <section className="workspace">
        <header className="topbar">
          <div>
            <p className="eyebrow topbar-context">
              <span>ALL-IS-ONE / {activeNav.toUpperCase()}</span>
              <span className={`context-origin context-origin-${(activeNav === "Tulajdonos" ? "PREVIEW" : surfaceStatus[activeNav] ?? "PREVIEW").toLowerCase()}`}>
                {activeNav === "Tulajdonos" ? "PREVIEW · személyes tér" : surfaceStatus[activeNav] === "VISION" ? "VISION · tervezett felület" : surfaceStatus[activeNav] === "LOCAL" ? "LOCAL · helyi beállítás" : "PREVIEW · szimulált adatok"}
              </span>
            </p>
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
            <div className="profile-menu-wrap">
              <button
                aria-expanded={profileMenuOpen}
                aria-haspopup="menu"
                className={`avatar ${activeNav === "Tulajdonos" ? "active" : ""}`}
                aria-label="Fiók és tulajdonosi beállítások"
                onClick={() => setProfileMenuOpen((value) => !value)}
                type="button"
              >
                <span className="avatar-initial">{ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G"}</span>
                <span className="avatar-name">{ownerName}</span>
              </button>
              {profileMenuOpen && (
                <div className="profile-menu glass-panel" role="menu">
                  <header>
                    <span className="owner-avatar-mini">{ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G"}</span>
                    <div><strong>{ownerName}</strong><small>Helyi tulajdonos · Preview</small></div>
                  </header>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◎</i><span><strong>Tulajdonosi központ</strong><small>Identitás, munkamenet és bizalom</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>G</i><span><strong>Személyes profil</strong><small>Opcionális adatok és helyreállítás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◇</i><span><strong>Eszközök és belépés</strong><small>Mobilprofil, QR és gépváltás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>⌘</i><span><strong>Biztonság és munkamenet</strong><small>OS-bizalom és megerősítések</small></span></button>
                  <footer><span><i /> Aktív · ezen a gépen</span><span className="origin-badge origin-preview">PREVIEW</span></footer>
                </div>
              )}
            </div>
          </div>
        </header>

        {activeNav === "Áttekintés" ? (
        <div className={features.includes("Gyors chat") ? "content-grid" : "content-grid content-grid-no-chat"}>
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
              <LivingCoreVisual state={coreState} />
              <div className="core-readout">
                <span className="readout-dot" />
                CORE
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

          {features.includes("Gyors chat") && (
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
          )}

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
            {features.includes("Agent-központ") && (
            <article className="metric-card glass-panel integration-card">
              <p className="eyebrow">AGENT-KÖZPONT</p>
              <div className="connection-row">
                <span><i /> Core</span>
                <span><i /> Visual</span>
                <span><i /> System</span>
              </div>
              <small>3 szimulált Agent elérhető</small>
            </article>
            )}
            {features.includes("Fejlesztői napló") && (
            <article className="activity-card glass-panel">
              <div className="section-heading">
                <div>
                  <p className="eyebrow">FEJLESZTŐI NAPLÓ</p>
                  <h2>Gateway események</h2>
                </div>
                <button type="button">Összes</button>
              </div>
              <ul>
                <li><i className="event-blue" /><span><strong>view.state.changed</strong><small>working → preview</small></span><time>14:31</time></li>
                <li><i className="event-gold" /><span><strong>gateway.intent.ready</strong><small>Szimulált kérés előkészítve</small></span><time>14:30</time></li>
                <li><i className="event-green" /><span><strong>adapter.health.ok</strong><small>Preview adapter elérhető</small></span><time>14:29</time></li>
              </ul>
            </article>
            )}
          </section>
        </div>
        ) : activeNav === "Beszélgetés" ? (
          <ChatView
            dataRoute={chatDataRoute}
            message={message}
            messages={sentMessages}
            onDataRoute={setChatDataRoute}
            onMessage={setMessage}
            onProvider={setChatProvider}
            onSend={submitMessage}
            onSendSuggestion={submitSuggestedMessage}
            provider={chatProvider}
          />
        ) : activeNav === "Rendszerkép" ? (
          <SystemSelfModelView />
        ) : activeNav === "Monitorok" ? (
          <MonitorCenterView />
        ) : activeNav === "Tulajdonos" ? (
          <OwnerTrustView ownerName={ownerName} onOwnerName={setOwnerName} />
        ) : activeNav === "Aktivitás" ? (
          <ActivityView />
        ) : activeNav === "Képességek" ? (
          <CapabilitiesView />
        ) : activeNav === "Integrációk" ? (
          <IntegrationsView />
        ) : activeNav === "Engedélyek" ? (
          <PermissionsView />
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
