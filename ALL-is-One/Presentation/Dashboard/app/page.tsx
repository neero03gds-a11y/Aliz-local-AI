"use client";

import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent as ReactPointerEvent } from "react";
import { createDashboardIntent, previewDashboardGateway } from "./dashboard-contract";
import { CinematicEarthVisual } from "../components/orbital/CinematicEarthVisual";
import {
  defaultOrbitalLabelOffsets,
  orbitalEntities,
  showOrbitalFleet,
} from "../config/orbital-layout";

type CoreState = "idle" | "working" | "speaking";
type LaunchPhase = "icon" | "wordmark" | "portal" | "widget" | "complete";
type UiProfile = "Általános" | "Gamer" | "Fejlesztő";
type OrbitalWindowState = {
  id: string;
  entityId: string;
  title: string;
  status: "LIVE" | "PREVIEW" | "VISION";
  x: number;
  y: number;
  width: number;
  height: number;
  originX: number;
  originY: number;
  z: number;
  closing?: boolean;
};

const orbitalPanelContent: Record<string, { title: string; status: "LIVE" | "PREVIEW" | "VISION"; summary: string; items: string[] }> = {
  core: { title: "ALL-is-One rendszer", status: "PREVIEW", summary: "A teljes rendszer emberileg értelmezhető önképe.", items: ["Központi mag és futtatókörnyezet", "Aktív munkamenet", "Feladatok és ügynökök", "MI-szolgáltató és modell", "Kapcsolatok és jóváhagyások"] },
  storage: { title: "Tárhely", status: "PREVIEW", summary: "Memória, tudás és helyi adatfolytonosság.", items: ["Aktuális környezet", "Munkamemória", "Tudásbázisok", "Dokumentumok és alkotások", "Tárhely, mentés és helyreállítás"] },
  security: { title: "Biztonság és szabályok", status: "PREVIEW", summary: "A központi mag ellenőrzött biztonsági és jóváhagyási határa.", items: ["Tulajdonosi munkamenet", "Jogosultságok és szabályok", "Sértetlenség és bizalom", "Adatküldési szabályok", "Függő jóváhagyások"] },
  agents: { title: "Ügynökök", status: "PREVIEW", summary: "Aktív és elérhető ügynökök, feladatok és felelősségi határok.", items: ["Ügynökfa", "Aktív feladatok", "Használt modellek", "Jogosultsági határok", "Események"] },
  ai: { title: "MI-szolgáltatók", status: "PREVIEW", summary: "Helyi és távoli szolgáltatók, modellek és adatútvonalak.", items: ["Szolgáltatói katalógus", "Modellek", "Elérhetőség", "Helyi vagy távoli adatút", "Használati állapot"] },
  skills: { title: "Képességek", status: "PREVIEW", summary: "A rendszer telepített, elérhető és tervezett képességei.", items: ["Készségek", "Kapcsolódások", "Alkalmazások", "Függőségek", "Hiányzó képességek"] },
  platform: { title: "Rendszerkörnyezet", status: "LIVE", summary: "Az aktuális operációs rendszer és natív illesztő állapota.", items: ["macOS-illesztő", "Natív képességek", "Engedélyek", "Folyamatok", "Rendszeresemények"] },
  devices: { title: "Eszközök", status: "VISION", summary: "Helyi és későbbi hitelesített távoli eszközök.", items: ["Helyi Mac", "Megbízható eszközök", "Mobilprofil", "Távoli munkamenetek", "Visszavonás"] },
  automation: { title: "Automatizálás", status: "PREVIEW", summary: "Időzített, eseményvezérelt és jóváhagyást igénylő folyamatok.", items: ["Aktív folyamatok", "Ütemezések", "Eseményindítók", "Jóváhagyások", "Eredmények"] },
  connections: { title: "Kapcsolatok", status: "PREVIEW", summary: "Kommunikációs csatornák, integrációk és adatkapcsolatok.", items: ["Helyi kapcsolatok", "Integrációk", "Hálózat", "Adatútvonalak", "Kapcsolati hibák"] },
};

const stateCopy: Record<CoreState, { label: string; detail: string }> = {
  idle: {
    label: "Készenlét",
    detail: "Minden rendszer elérhető",
  },
  working: {
    label: "Folyamatban",
    detail: "A központi mag feldolgozza az eseményeket",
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

const statusLabel: Record<"LIVE" | "PREVIEW" | "VISION" | "UNKNOWN" | "RESTRICTED" | "ERROR" | "LOCAL", string> = {
  LIVE: "ÉLŐ",
  PREVIEW: "ELŐNÉZET",
  VISION: "TERV",
  UNKNOWN: "ISMERETLEN",
  RESTRICTED: "KORLÁTOZOTT",
  ERROR: "HIBA",
  LOCAL: "HELYI",
};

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

    const continents: Array<Array<[number, number]>> = [
      [[72, -10], [66, 20], [60, 42], [52, 54], [44, 42], [36, 28], [34, 10], [43, -8], [52, -12], [60, -22]],
      [[35, -17], [37, 4], [31, 18], [20, 32], [6, 43], [-12, 39], [-27, 30], [-35, 18], [-28, 7], [-10, -2], [7, -9], [22, -17]],
      [[72, 42], [68, 82], [58, 120], [48, 145], [34, 138], [22, 112], [8, 104], [5, 82], [22, 70], [30, 50], [42, 38], [55, 30]],
      [[72, -168], [68, -130], [55, -100], [48, -74], [32, -82], [20, -104], [28, -118], [46, -128], [60, -150]],
      [[12, -81], [4, -72], [-12, -66], [-28, -58], [-52, -70], [-40, -76], [-18, -80], [0, -78]],
      [[-11, 113], [-20, 146], [-39, 153], [-44, 132], [-31, 113]],
      [[-12, 43], [-17, 50], [-26, 47], [-24, 43]],
    ];

    const project = (lat: number, lon: number, rotation: number, cx: number, cy: number, radius: number) => {
      const phi = lat * Math.PI / 180;
      const lambda = lon * Math.PI / 180 + rotation;
      const cosPhi = Math.cos(phi);
      return {
        x: cx + Math.sin(lambda) * cosPhi * radius,
        y: cy - Math.sin(phi) * radius * 0.94,
        z: Math.cos(lambda) * cosPhi,
      };
    };

    const drawOrbit = (cx: number, cy: number, radius: number, time: number, front: boolean) => {
      context.save();
      context.translate(cx, cy);
      context.rotate(-0.12);
      context.beginPath();
      const steps = 220;
      let drawing = false;
      for (let index = 0; index <= steps; index += 1) {
        const angle = (index / steps) * Math.PI * 2;
        const isFront = Math.sin(angle) >= 0;
        if (isFront !== front) {
          drawing = false;
          continue;
        }
        const audioWave = state === "speaking" ? Math.sin(angle * 15 - time * 0.014) * radius * 0.026 : 0;
        const x = Math.cos(angle) * (radius * 1.63 + audioWave);
        const y = Math.sin(angle) * (radius * 0.39 + audioWave * 0.3);
        if (!drawing) context.moveTo(x, y);
        else context.lineTo(x, y);
        drawing = true;
      }
      const ring = context.createLinearGradient(-radius * 1.6, 0, radius * 1.6, 0);
      ring.addColorStop(0, front ? "#fff0a0" : "rgba(255,189,60,.16)");
      ring.addColorStop(0.42, front ? "#ffb52f" : "rgba(255,189,60,.26)");
      ring.addColorStop(0.72, front ? "#fff7c7" : "rgba(255,220,120,.22)");
      ring.addColorStop(1, front ? "#e58d10" : "rgba(255,189,60,.12)");
      context.strokeStyle = ring;
      context.lineWidth = front ? 3.6 : 1.4;
      context.shadowColor = "#ffbd3c";
      context.shadowBlur = front ? 22 : 7;
      context.stroke();
      if (front) {
        context.globalAlpha = 0.32;
        context.lineWidth = 8;
        context.stroke();
      }
      context.restore();
    };

    const draw = (now: number) => {
      const elapsed = reducedMotion ? 0 : now - start;
      const speed = state === "idle" ? 0 : state === "speaking" ? 0.000045 : 0.000025;
      const rotation = -0.18 + elapsed * speed;
      context.clearRect(0, 0, width, height);
      const cx = width / 2;
      const cy = height / 2 - 2;
      const radius = Math.min(width, height) * 0.325;
      const accent = getComputedStyle(canvas).getPropertyValue("--ui-accent").trim() || "#2ed7ff";

      const spaceGlow = context.createRadialGradient(cx, cy, radius * 0.35, cx, cy, radius * 2.15);
      spaceGlow.addColorStop(0, "rgba(0,150,210,.13)");
      spaceGlow.addColorStop(0.48, "rgba(0,92,145,.045)");
      spaceGlow.addColorStop(1, "rgba(0,0,0,0)");
      context.fillStyle = spaceGlow;
      context.fillRect(0, 0, width, height);

      for (let index = 0; index < 66; index += 1) {
        const x = (Math.sin(index * 91.73) * 0.5 + 0.5) * width;
        const y = (Math.sin(index * 47.11 + 1.7) * 0.5 + 0.5) * height;
        const pulse = 0.14 + (Math.sin(elapsed * 0.0012 + index) + 1) * 0.12;
        context.fillStyle = index % 9 === 0 ? `rgba(255,214,118,${pulse})` : `rgba(80,215,255,${pulse})`;
        const star = index % 7 === 0 ? 1.4 : 0.65;
        context.fillRect(x, y, star, star);
      }

      drawOrbit(cx, cy, radius, elapsed, false);

      context.save();
      context.beginPath();
      context.arc(cx, cy, radius * 1.045, 0, Math.PI * 2);
      context.strokeStyle = "rgba(52,207,255,.12)";
      context.lineWidth = radius * 0.055;
      context.shadowColor = accent;
      context.shadowBlur = 30;
      context.stroke();
      context.restore();

      context.save();
      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      context.clip();

      const ocean = context.createRadialGradient(cx - radius * 0.38, cy - radius * 0.42, radius * 0.02, cx + radius * 0.12, cy + radius * 0.08, radius * 1.18);
      ocean.addColorStop(0, "#28d7f2");
      ocean.addColorStop(0.16, "#078aae");
      ocean.addColorStop(0.46, "#03506f");
      ocean.addColorStop(0.76, "#01283e");
      ocean.addColorStop(1, "#000810");
      context.fillStyle = ocean;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

      const oceanTexture = context.createLinearGradient(cx - radius, cy - radius, cx + radius, cy + radius);
      oceanTexture.addColorStop(0, "rgba(255,255,255,.08)");
      oceanTexture.addColorStop(0.4, "rgba(10,130,170,.02)");
      oceanTexture.addColorStop(0.64, "rgba(0,0,0,.12)");
      oceanTexture.addColorStop(1, "rgba(0,0,0,.42)");
      context.fillStyle = oceanTexture;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

      context.strokeStyle = "rgba(91,220,255,.16)";
      context.lineWidth = 0.75;
      for (let latitude = -60; latitude <= 60; latitude += 20) {
        context.beginPath();
        let active = false;
        for (let longitude = -180; longitude <= 180; longitude += 4) {
          const point = project(latitude, longitude, rotation, cx, cy, radius);
          if (point.z <= 0) {
            active = false;
            continue;
          }
          if (!active) context.moveTo(point.x, point.y);
          else context.lineTo(point.x, point.y);
          active = true;
        }
        context.stroke();
      }
      for (let longitude = -160; longitude < 180; longitude += 20) {
        context.beginPath();
        let active = false;
        for (let latitude = -88; latitude <= 88; latitude += 3) {
          const point = project(latitude, longitude, rotation, cx, cy, radius);
          if (point.z <= 0) {
            active = false;
            continue;
          }
          if (!active) context.moveTo(point.x, point.y);
          else context.lineTo(point.x, point.y);
          active = true;
        }
        context.stroke();
      }

      continents.forEach((continent, continentIndex) => {
        const points = continent.map(([lat, lon]) => project(lat, lon, rotation, cx, cy, radius));
        const visible = points.filter((point) => point.z > -0.08);
        if (visible.length < 3) return;
        context.beginPath();
        context.moveTo(visible[0].x, visible[0].y);
        visible.forEach((point, index) => {
          const next = visible[(index + 1) % visible.length];
          context.quadraticCurveTo(point.x, point.y, (point.x + next.x) / 2, (point.y + next.y) / 2);
        });
        context.closePath();
        const land = context.createLinearGradient(cx - radius * 0.4, cy - radius * 0.5, cx + radius * 0.5, cy + radius * 0.5);
        land.addColorStop(0, continentIndex % 2 ? "#9fe86c" : "#74f28c");
        land.addColorStop(0.48, "#32c878");
        land.addColorStop(1, "#08705d");
        context.fillStyle = land;
        context.shadowColor = "#4bf59b";
        context.shadowBlur = 11;
        context.fill();
        context.shadowBlur = 0;
        context.strokeStyle = "rgba(196,255,188,.72)";
        context.lineWidth = 0.8;
        context.lineJoin = "round";
        context.stroke();
      });

      for (let index = 0; index < 110; index += 1) {
        const lat = Math.sin(index * 2.71) * 58;
        const lon = ((index * 47.3) % 360) - 180;
        const point = project(lat, lon, rotation, cx, cy, radius);
        if (point.z < 0.18 || index % 3 === 0) continue;
        context.fillStyle = index % 8 === 0 ? "rgba(255,213,94,.72)" : "rgba(111,241,255,.38)";
        context.fillRect(point.x, point.y, index % 8 === 0 ? 1.5 : 0.7, index % 8 === 0 ? 1.5 : 0.7);
      }

      const nodeLocations: Array<[number, number]> = [[48, 19], [51, -1], [25, 55], [1, 37], [35, 105], [19, 77], [-26, 28], [-34, 151], [40, -74], [-23, -46]];
      const nodes = nodeLocations.map(([lat, lon]) => {
        const point = project(lat, lon, rotation, cx, cy, radius);
        return { ...point, visible: point.z > 0.08 };
      });
      context.strokeStyle = `${accent}55`;
      context.lineWidth = 0.7;
      nodes.forEach((node, index) => {
        const next = nodes[(index + 2) % nodes.length];
        if (!node.visible || !next.visible) return;
        context.beginPath();
        context.moveTo(node.x, node.y);
        context.quadraticCurveTo(cx, cy - radius * 0.22, next.x, next.y);
        context.stroke();
      });
      nodes.forEach((node, index) => {
        if (!node.visible) return;
        const pulse = 1.6 + (Math.sin(elapsed * 0.004 + index) + 1) * (state === "working" ? 1.15 : 0.5);
        context.beginPath();
        context.arc(node.x, node.y, pulse, 0, Math.PI * 2);
        context.fillStyle = index % 3 === 0 ? "#ffe188" : "#d5fbff";
        context.shadowColor = accent;
        context.shadowBlur = 10;
        context.fill();
      });

      const terminator = context.createLinearGradient(cx - radius * 0.25, cy, cx + radius, cy);
      terminator.addColorStop(0, "rgba(0,0,0,0)");
      terminator.addColorStop(0.56, "rgba(0,5,12,.08)");
      terminator.addColorStop(1, "rgba(0,3,8,.7)");
      context.fillStyle = terminator;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);
      context.restore();

      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      const rim = context.createLinearGradient(cx - radius, cy - radius, cx + radius, cy + radius);
      rim.addColorStop(0, "#d0fbff");
      rim.addColorStop(0.34, "#42dcff");
      rim.addColorStop(0.72, "#1185b0");
      rim.addColorStop(1, "#063247");
      context.strokeStyle = rim;
      context.lineWidth = 1.7;
      context.shadowColor = accent;
      context.shadowBlur = state === "idle" ? 15 : 26;
      context.stroke();
      context.shadowBlur = 0;

      context.beginPath();
      context.arc(cx - radius * 0.3, cy - radius * 0.32, radius * 0.035, 0, Math.PI * 2);
      context.fillStyle = "rgba(255,255,255,.8)";
      context.shadowColor = "#bdf8ff";
      context.shadowBlur = 20;
      context.fill();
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
    description: "Írott és később hangalapú kapcsolat a központi maggal, látható szolgáltatói és adatkezelési állapottal.",
    cards: [
      { title: "Aktív munkamenet", detail: "Helyi beszélgetés · 6 üzenet", status: "Folyamatban", tone: "green" },
      { title: "MI-szolgáltató", detail: "Helyi szimulátor · külső adatküldés nélkül", status: "Előnézet", tone: "blue" },
      { title: "Függő kérdés", detail: "Nincs tisztázásra váró központi kérés", status: "Tiszta", tone: "gold" },
    ],
  },
  Aktivitás: {
    eyebrow: "ESEMÉNYNAPLÓ",
    title: "Élő aktivitás",
    description: "A központi mag döntései, ügynökműveletek és rendszeresemények közös, szűrhető idővonala.",
    cards: [
      { title: "Központi mag", detail: "Döntési folyamat befejezve · 14:30", status: "Rendben", tone: "green" },
      { title: "Hálózat", detail: "Kapcsolatok ellenőrizve · 14:31", status: "Stabil", tone: "blue" },
      { title: "Jóváhagyás", detail: "2 műveleti javaslat felhasználói döntésre vár", status: "Figyelmet kér", tone: "gold" },
    ],
  },
  Képességek: {
    eyebrow: "KÉPESSÉGTÁR",
    title: "Képességek és ügynökök",
    description: "A felfedezett, elérhető és engedélyezett képességek állapota — közvetlen végrehajtás nélkül.",
    cards: [
      { title: "Rendszerfigyelés", detail: "CPU, memória, tárhely és hálózati állapot", status: "Elérhető", tone: "green" },
      { title: "Vizuális ügynök", detail: "Vezérlőpult és vizuális élmény tervezése", status: "Aktív", tone: "blue" },
      { title: "Automatizálás", detail: "Munkafolyamatok központi jóváhagyással", status: "Korlátozott", tone: "gold" },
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
    description: "Megjelenés, minialkalmazások, hang, ügynökök, szolgáltatók, biztonság és diagnosztika kereshető helyen.",
    cards: [
      { title: "Megjelenés", detail: "Sötét téma · kék–arany–zöld állapotnyelv", status: "Személyre szabható", tone: "blue" },
      { title: "Vezérlőpult és minialkalmazások", detail: "Elrendezés, méret és képernyőszél", status: "Helyi profil", tone: "green" },
      { title: "Biztonság és adatvédelem", detail: "Tulajdonosi és központi szabályok", status: "Védett", tone: "gold" },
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
          <h3>Vezérlőpult-átjáró</h3>
          <p>A felület készen áll a platformfüggetlen nézetmodell eseményeinek fogadására.</p>
        </div>
        <span>Felület → Átjáró → Központi mag</span>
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
          <p>Minden kérés az átjárón keresztül jut a központi maghoz; ez a nézet még szimulált válaszokat használ.</p>
        </div>
        <div className="chat-routing">
          <label>Szolgáltató
            <select aria-label="MI-szolgáltató" value={provider} onChange={(event) => onProvider(event.target.value)}>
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
            <div className="chat-system-note"><span>✓</span> Előnézeti munkamenet · nincs valódi szolgáltatáshívás</div>
            <div className="chat-bubble assistant">
              <span className="assistant-mark">◉</span>
              <div>
                <p>Készen állok. Mit szeretnél ellenőrizni vagy megtervezni?</p>
                <p className="inline-suggestions">
                  Például megkérdezheted:{" "}
                  {["Mutasd a rendszer állapotát", "Milyen ügynökök érhetők el?", "Mi vár jóváhagyásra?"].map((item, index) => (
                    <span key={item}>
                      {index > 0 && " · "}
                      <button onClick={() => onSendSuggestion(item)} type="button">{item}</button>
                    </span>
                  ))}
                </p>
                <small>ALL-is-One központi mag · szimulált</small>
              </div>
            </div>
            {messages.map((item, index) => (
              <div className="chat-turn" key={`${item}-${index}`}>
                <div className="chat-bubble user"><p>{item}</p><small>most</small></div>
                <div className="chat-bubble assistant simulated-reply">
                  <span className="assistant-mark">◉</span>
                  <div>
                    <p>
                      Az előnézeti állapot alapján feldolgoztam a kérésedet. A rendszer stabil,
                      a kapcsolódó adatok pedig csak helyi, szimulált forrásból származnak.
                    </p>
                    <p className="inline-suggestions">
                      Innen továbbléphetsz:{" "}
                      {["Részletes állapot megnyitása", "Kapcsolódó ügynökök megtekintése", "Jóváhagyások ellenőrzése"].map((suggestion, suggestionIndex) => (
                        <span key={suggestion}>
                          {suggestionIndex > 0 && " · "}
                          <button onClick={() => onSendSuggestion(suggestion)} type="button">{suggestion}</button>
                        </span>
                      ))}
                    </p>
                    <small>ALL-is-One központi mag · szimulált válasz</small>
                  </div>
                </div>
              </div>
            ))}
          </div>
          <div className="chat-composer-large">
            <button aria-label="Hangbevitel" type="button">⌁</button>
            <textarea
              aria-label="Üzenet a központi mag számára"
              onChange={(event) => onMessage(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && !event.shiftKey) {
                  event.preventDefault();
                  onSend();
                }
              }}
              placeholder="Kérdezz vagy adj utasítást a központi magnak…"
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
            <p>A központi mag választ szolgáltatót és minden külső adatküldés előtt érvényesíti a szabályokat.</p>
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
    { name: "Központi irányító", role: "Döntések és feladatirányítás", state: "Aktív", tone: "green", capabilities: ["Tervezés", "Jóváhagyás", "Delegálás"] },
    { name: "Vizuális ügynök", role: "Felületek és vizuális élmény", state: "Aktív", tone: "blue", capabilities: ["Vezérlőpult", "Animáció", "Akadálymentesség"] },
    { name: "Rendszerügynök", role: "Helyi rendszermegfigyelés", state: "Korlátozott", tone: "gold", capabilities: ["Monitorok", "Diagnosztika", "Javaslat"] },
  ];
  const capabilityRows = [
    ["Fájlrendszer olvasása", "Elérhető", "Központi szabály", "Helyi"],
    ["Fájl módosítása", "Jóváhagyással", "Tulajdonos", "Helyi"],
    ["Program vezérlése", "Korlátozott", "Rendszerillesztő", "Helyi"],
    ["MI-szolgáltató használata", "Nincs bekötve", "Szolgáltatói átjáró", "Külső"],
    ["Távoli hozzáférés", "Tervezett", "Bizalom + VPN", "Távoli"],
  ];
  const visibleRows = filter === "Összes" ? capabilityRows : capabilityRows.filter((row) => row[3] === filter);
  return (
    <section className="capabilities-view">
      <header className="capabilities-header glass-panel">
        <div>
          <p className="eyebrow">KÉPESSÉGTÁR</p>
          <h2>Képességek és ügynökök</h2>
          <p>Átlátható állapotkép arról, mi észlelt, elérhető, engedélyezett vagy korlátozott.</p>
        </div>
        <div className="capability-summary">
          <span><strong>3</strong> ügynök</span>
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
    { name: "macOS-illesztő", category: "Rendszerkörnyezet", icon: "⌘", status: "Szimulált", tone: "green", detail: "A natív rendszerfunkciók későbbi, központi magon átmenő végrehajtási rétege.", route: "Helyi · rendszerillesztő" },
    { name: "Hangrendszer", category: "Program", icon: "◌", status: "Előkészítve", tone: "blue", detail: "Mikrofon, rendszerhangok és hangvezérelt vizualizáció kapcsolata.", route: "Helyi · engedélyköteles" },
    { name: "Fájlrendszer", category: "Program", icon: "▱", status: "Korlátozott", tone: "gold", detail: "Olvasási és módosítási szándékok, tulajdonosi jóváhagyási határral.", route: "Helyi · központi szabály" },
    { name: "Helyi MI", category: "MI-szolgáltató", icon: "◎", status: "Tervezett", tone: "blue", detail: "Eszközön futó modell, külső adatküldés nélkül.", route: "Helyi · szolgáltatói átjáró" },
    { name: "Felhős MI-szolgáltató", category: "MI-szolgáltató", icon: "◇", status: "Nincs bekötve", tone: "gold", detail: "Távoli intelligenciaszolgáltatás, csak látható adatútvonallal és szabályellenőrzéssel.", route: "Külső · jóváhagyással" },
    { name: "Távoli ügyfélalkalmazás", category: "Távoli", icon: "⌁", status: "Későbbi szakasz", tone: "gold", detail: "Hitelesített eszközös és webes hozzáférés VPN-en keresztül.", route: "Távoli · bizalom + VPN" },
  ];
  const visibleItems = category === "Összes" ? items : items.filter((item) => item.category === category);
  return (
    <section className="integrations-view">
      <header className="integrations-header glass-panel">
        <div>
          <p className="eyebrow">KAPCSOLATI RÉTEG</p>
          <h2>Programok és MI-szolgáltatók</h2>
          <p>A felület minden kapcsolatot jelez, de a tényleges kérések kizárólag az átjárón és a központi magon haladhatnak át.</p>
        </div>
        <div className="integration-health">
          <span><i className="event-green" /> 1 előkészítve</span>
          <span><i className="event-gold" /> 5 tervezett vagy korlátozott</span>
        </div>
      </header>

      <div className="integration-toolbar">
        <div className="integration-filters" role="group" aria-label="Integrációszűrő">
          {["Összes", "Rendszerkörnyezet", "Program", "MI-szolgáltató", "Távoli"].map((item) => (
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
        <span className="gateway-node">Felület</span><i>→</i><span className="gateway-node">Átjáró</span><i>→</i><span className="gateway-node core-node">Központi mag</span><i>→</i><span className="gateway-node">Illesztő / szolgáltató</span>
        <p>Nincs közvetlen UI → program vagy UI → provider kapcsolat.</p>
      </section>
    </section>
  );
}

function PermissionsView() {
  const proposals = [
    { id: 1, title: "Vezérlőpult-beállítás mentése", source: "Vizuális ügynök", risk: "Alacsony", tone: "green", consequence: "A helyi felületi profil frissül ezen az eszközön.", reversible: "Igen · alaphelyzet visszaállítható", scope: "Helyi beállítások" },
    { id: 2, title: "Fájl módosítása", source: "Rendszerügynök", risk: "Közepes", tone: "gold", consequence: "Egy projektfájl tartalma megváltozik. Az előnézet nem hajtja végre.", reversible: "Igen · verzióból visszaállítható", scope: "1 kijelölt fájl" },
    { id: 3, title: "Külső szolgáltató használata", source: "Központi irányító", risk: "Magas", tone: "red", consequence: "A kijelölt beszélgetési tartalom elhagyhatja a helyi eszközt.", reversible: "Nem · az elküldött adat nem hívható vissza", scope: "Aktuális munkamenet" },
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
            <div><dt>Végrehajtási út</dt><dd>Felület → Átjáró → Központi mag → engedélyezett illesztő</dd></div>
          </dl>
          {selected.risk === "Magas" && (
            <label className="high-risk-confirm"><input checked={confirmed} onChange={(event) => setConfirmed(event.target.checked)} type="checkbox" /><span><strong>Értem a következményt</strong><small>A jóváhagyás csak ezután válik elérhetővé.</small></span></label>
          )}
          <div className="permission-actions">
            <button className="reject-action" onClick={() => decide("elutasítva")} type="button">Elutasítás</button>
            <button className="approve-action" disabled={selected.risk === "Magas" && !confirmed} onClick={() => decide("jóváhagyva")} type="button">Jóváhagyás az előnézetben</button>
          </div>
          <p className="permission-disclaimer">Ez a prototípus nem végez valódi fájl-, rendszer- vagy provider-műveletet.</p>
        </section>
      </div>
    </section>
  );
}

function ActivityView() {
  const events = [
    { id: 1, category: "Központi mag", title: "Döntési folyamat befejezve", detail: "A központi mag szimulált választ készített a helyi munkamenetben.", time: "14:31", result: "Sikeres", tone: "green", source: "Központi irányító", route: "Csevegés → Átjáró → Központi mag" },
    { id: 2, category: "Ügynök", title: "A vizuális ügynök állapotot frissített", detail: "A vezérlőpult vizuális állapota Folyamatban módra váltott.", time: "14:30", result: "Sikeres", tone: "blue", source: "Vizuális ügynök", route: "Nézetmodell → Vezérlőpult" },
    { id: 3, category: "Rendszer", title: "Helyi monitorok ellenőrizve", detail: "CPU, memória, tárhely és hálózat szimulált értékei frissültek.", time: "14:29", result: "Stabil", tone: "green", source: "Előnézeti szimulátor", route: "Szimulátor → Nézetmodell" },
    { id: 4, category: "Jóváhagyás", title: "Szolgáltatóhasználat döntésre vár", detail: "Magas kockázatú, külső adatútvonalat érintő javaslat.", time: "14:27", result: "Függőben", tone: "gold", source: "Központi szabály", route: "Központi mag → Jóváhagyási átjáró" },
    { id: 5, category: "Rendszer", title: "Távoli kapcsolat nincs beállítva", detail: "A bizalmi és VPN-réteg még nincs bekötve az előnézeti felületbe.", time: "14:25", result: "Ismeretlen", tone: "red", source: "Kapcsolatfigyelő", route: "Távoli illesztő → nincs kapcsolat" },
  ];
  const [filter, setFilter] = useState("Összes");
  const [selectedId, setSelectedId] = useState(1);
  const filtered = filter === "Összes" ? events : events.filter((event) => event.category === filter);
  const selected = events.find((event) => event.id === selectedId) ?? events[0];
  return (
    <section className="activity-view">
      <header className="activity-header glass-panel">
        <div><p className="eyebrow">ESEMÉNYNAPLÓ</p><h2>Élő aktivitás</h2><p>A központi mag, az ügynökök és az illesztők eseményei egy közös, visszakövethető idővonalon.</p></div>
        <div className="activity-live"><i /> Előnézeti eseményfolyam aktív</div>
      </header>
      <div className="activity-toolbar">
        <div role="group" aria-label="Eseményszűrő">
          {["Összes", "Központi mag", "Ügynök", "Rendszer", "Jóváhagyás"].map((item) => <button className={filter === item ? "active" : ""} onClick={() => setFilter(item)} type="button" key={item}>{item}</button>)}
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
            <div><dt>Hitelesség</dt><dd>Szimulált előnézeti adat</dd></div>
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
  const [pinned, setPinned] = useState<string[]>(["Processzor", "Memória"]);
  const metrics = [
    { name: "Processzor", value: "28%", detail: "2,4 GHz · 8 mag", amount: 28, tone: "cyan", source: "Előnézeti szimulátor", status: "PREVIEW" },
    { name: "Memória", value: "46%", detail: "7,3 / 16 GB", amount: 46, tone: "green", source: "Előnézeti szimulátor", status: "PREVIEW" },
    { name: "Tárhely", value: "62%", detail: "620 GB / 1 TB", amount: 62, tone: "gold", source: "Előnézeti szimulátor", status: "PREVIEW" },
    { name: "Hálózat", value: "38%", detail: "↓ 312 · ↑ 285 Mbps", amount: 38, tone: "cyan", source: "Előnézeti szimulátor", status: "PREVIEW" },
  ];
  const unavailable = [
    { name: "Hőmérséklet", value: "Nem érhető el", detail: "Nincs csatlakoztatott rendszerérzékelő", status: "UNKNOWN" },
    { name: "Akkumulátor", value: "Ismeretlen", detail: "Az eszköztípus nincs hitelesítve", status: "UNKNOWN" },
    { name: "Folyamatlista", value: "Hozzáférés szükséges", detail: "Rendszerengedély és központi szabály szükséges", status: "RESTRICTED" },
    { name: "Lapozófájl", value: "Nincs adat", detail: "Az előnézeti szimulátor nem szolgáltat értéket", status: "UNKNOWN" },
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
          <span className="origin-badge origin-preview">ELŐNÉZET</span>
          <small>Frissítve: {lastUpdate}</small>
          <button onClick={() => setLastUpdate(new Date().toLocaleTimeString("hu-HU", { hour: "2-digit", minute: "2-digit", second: "2-digit" }) + " · szimulált")} type="button">Szimulált frissítés</button>
        </div>
      </header>

      <div className="monitor-metric-grid">
        {metrics.map((metric) => (
          <article className="monitor-metric-card glass-panel" key={metric.name}>
            <header><span className={`metric-icon metric-${metric.tone}`}>◉</span><span className="origin-badge origin-preview">{statusLabel[metric.status as "PREVIEW"]}</span></header>
            <p>{metric.name}</p>
            <strong>{metric.value}</strong>
            <small>{metric.detail}</small>
            <div className="metric-track"><i className={`metric-fill metric-${metric.tone}`} style={{ width: `${metric.amount}%` }} /></div>
            <footer><span>{metric.source}</span><button className={pinned.includes(metric.name) ? "pinned" : ""} onClick={() => togglePinned(metric.name)} type="button">{pinned.includes(metric.name) ? "Minialkalmazásban" : "Minialkalmazáshoz adás"}</button></footer>
          </article>
        ))}
      </div>

      <div className="monitor-lower-grid">
        <section className="monitor-unavailable glass-panel">
          <div className="view-section-heading"><div><p className="eyebrow">NEM IGAZOLT ADATOK</p><h3>Hiányzó és korlátozott érzékelők</h3></div><span className="origin-badge origin-unknown">4 JELZÉS</span></div>
          <div className="unavailable-list">
            {unavailable.map((item) => (
              <article key={item.name}>
                <span className={`origin-badge origin-${item.status.toLowerCase()}`}>{statusLabel[item.status as "UNKNOWN" | "RESTRICTED"]}</span>
                <div><strong>{item.name}</strong><small>{item.detail}</small></div>
                <em>{item.value}</em>
              </article>
            ))}
          </div>
        </section>
        <aside className="monitor-widget-preview glass-panel">
          <p className="eyebrow">LEVÁLASZTHATÓ MINIALKALMAZÁS</p>
          <h3>Gépállapot</h3>
          <span className="origin-badge origin-preview">ELŐNÉZET</span>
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
    { name: "Központi mag", status: "PREVIEW", value: "Folyamatban", detail: "A felület szimulált központi állapotot jelenít meg. Valódi átjárókapcsolat még nincs.", source: "Előnézeti szimulátor", confidence: "Szimulált", icon: "◎" },
    { name: "Biztonság", status: "VISION", value: "Védelmi modell tervezve", detail: "A biztonsági alapelvek ismertek, de a vezérlőpult még nem kap hiteles védelmi állapotot.", source: "Vizuális specifikáció", confidence: "Tervezett", icon: "◇" },
    { name: "Munkatér", status: "LIVE", value: "ALL-is-One_Project", detail: "A helyi fejlesztési munkatér elérhető ebben az előnézeti környezetben.", source: "Helyi előnézeti futtatókörnyezet", confidence: "Helyi felületi adat", icon: "▱" },
    { name: "Mesterséges intelligencia", status: "PREVIEW", value: "Helyi szimulátor", detail: "Nincs valódi modell- vagy szolgáltatóhívás. A válaszok demonstrációs tartalmak.", source: "Előnézeti szolgáltatóillesztő", confidence: "Szimulált", icon: "✦" },
    { name: "Rendszerkörnyezet", status: "PREVIEW", value: "macOS", detail: "A rendszerkörnyezet ismert, de nincs élő illesztőből hitelesített állapot.", source: "Előnézeti beállítás", confidence: "Nem hitelesített", icon: "⌘" },
    { name: "Git", status: "UNKNOWN", value: "Nincs központi adat", detail: "A vezérlőpult nem állíthatja, hogy a munkatér tiszta, amíg ezt hiteles illesztő nem igazolja.", source: "Nincs csatlakoztatva", confidence: "Ismeretlen", icon: "⌁" },
    { name: "Környezet", status: "PREVIEW", value: "Helyi munkamenet", detail: "A felületi munkamenet létezik, de nem valódi központi környezetobjektumból származik.", source: "Felületi munkamenet", confidence: "Szimulált", icon: "◌" },
    { name: "Jóváhagyott műveletek", status: "PREVIEW", value: "2 függő javaslat", detail: "A jóváhagyások kezelhetők a felületen, de végrehajtási kérés nem indul.", source: "Jóváhagyási szimulátor", confidence: "Szimulált", icon: "✓" },
    { name: "Bizalmi hálózat", status: "VISION", value: "Távoli kapcsolat tervezve", detail: "A hitelesített távoli kliens, a bizalmi és VPN-réteg későbbi fázis.", source: "D.15 ütemterv", confidence: "Tervezett", icon: "⌁" },
    { name: "Memória", status: "VISION", value: "Helyi memória koncepció", detail: "A hosszú távú memória adatforrása és tulajdonosi szabályai még nincsenek bekötve.", source: "Rendszer-önkép koncepció", confidence: "Tervezett", icon: "◫" },
  ];
  const [selectedName, setSelectedName] = useState("Központi mag");
  const selected = systems.find((system) => system.name === selectedName) ?? systems[0];
  const statusCounts = systems.reduce<Record<SelfModelStatus, number>>((counts, system) => {
    counts[system.status] += 1;
    return counts;
  }, { LIVE: 0, PREVIEW: 0, VISION: 0, UNKNOWN: 0, RESTRICTED: 0, ERROR: 0 });
  return (
    <section className="self-model-view">
      <header className="self-model-header glass-panel">
        <div>
          <p className="eyebrow">ALL-IS-ONE RENDSZER-ÖNKÉP</p>
          <h2>Mit lát és mit tud a rendszer?</h2>
          <p>Emberileg értelmezhető rendszerkép arról, mi élő, mi szimulált, mi tervezett és mi ismeretlen.</p>
        </div>
        <div className="self-model-summary">
          <span className="origin-live"><strong>{statusCounts.LIVE}</strong> ÉLŐ</span>
          <span className="origin-preview"><strong>{statusCounts.PREVIEW}</strong> ELŐNÉZET</span>
          <span className="origin-vision"><strong>{statusCounts.VISION}</strong> TERV</span>
          <span className="origin-unknown"><strong>{statusCounts.UNKNOWN}</strong> ISMERETLEN</span>
        </div>
      </header>

      <div className="self-model-layout">
        <section className="self-model-grid" aria-label="Rendszerterületek">
          {systems.map((system) => (
            <button className={selectedName === system.name ? "self-model-card glass-panel active" : "self-model-card glass-panel"} onClick={() => setSelectedName(system.name)} type="button" key={system.name}>
              <span className="self-model-icon">{system.icon}</span>
              <span className={`origin-badge origin-${system.status.toLowerCase()}`}>{statusLabel[system.status]}</span>
              <strong>{system.name}</strong>
              <p>{system.value}</p>
              <small>{system.source}</small>
            </button>
          ))}
        </section>

        <aside className="self-model-inspector glass-panel">
          <div className="inspector-orbit"><span>{selected.icon}</span><i /></div>
          <span className={`origin-badge origin-${selected.status.toLowerCase()}`}>{statusLabel[selected.status]}</span>
          <p className="eyebrow">{selected.name}</p>
          <h3>{selected.value}</h3>
          <p>{selected.detail}</p>
          <dl>
            <div><dt>Adatforrás</dt><dd>{selected.source}</dd></div>
            <div><dt>Bizonyosság</dt><dd>{selected.confidence}</dd></div>
            <div><dt>Központi kapcsolat</dt><dd>{selected.status === "LIVE" ? "Helyi felületi adat" : selected.status === "PREVIEW" ? "Szimulátorillesztő" : "Nincs bekötve"}</dd></div>
          </dl>
          <button type="button">Kapcsolódó felület megnyitása</button>
        </aside>
      </div>

      <footer className="self-model-legend glass-panel">
        <span><i className="origin-live" />ÉLŐ — hiteles helyi adat</span>
        <span><i className="origin-preview" />ELŐNÉZET — működő szimuláció</span>
        <span><i className="origin-vision" />TERV — tervezett képesség</span>
        <span><i className="origin-unknown" />ISMERETLEN — nincs elég adat</span>
        <span><i className="origin-restricted" />KORLÁTOZOTT — szabály korlátozza</span>
        <span><i className="origin-error" />HIBA — igazolt hiba</span>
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
      note: "Előnézet: a valódi rendszerazonosítást később a rendszerillesztő igazolja.",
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
      body: "Normál helyi használat közvetlen marad. Új gép, tulajdonosváltás vagy magas kockázatú művelet esetén a központi mag külön tulajdonosi igazolást kér.",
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
          <span className="origin-badge origin-preview">ELŐNÉZET</span>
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
            <div><dt>Azonosság forrása</dt><dd><strong>macOS-felhasználó</strong><small>Előnézeti beállítás · a rendszerillesztő még nincs bekötve</small></dd><span className="origin-badge origin-preview">ELŐNÉZET</span></div>
            <div><dt>Rendszerszerepkör</dt><dd><strong>Rendszergazda</strong><small>A felület nem kér külön ALL-is-One-fiókot</small></dd><span className="origin-badge origin-preview">ELŐNÉZET</span></div>
            <div><dt>Rendszerhitelesítés</dt><dd><strong>Az operációs rendszer kezeli</strong><small>Touch ID vagy rendszerjelszó csak indokolt esetben</small></dd><span className="origin-badge origin-vision">TERV</span></div>
            <div><dt>Tulajdonosi hozzáférés</dt><dd><strong>Aktív</strong><small>Normál használathoz nincs további belépés</small></dd><span className="origin-badge origin-preview">ELŐNÉZET</span></div>
            <div><dt>Memória</dt><dd><strong>Helyi</strong><small>Nem kapcsolódik külön felhős azonossághoz</small></dd><span className="origin-badge origin-vision">TERV</span></div>
          </dl>
        </section>

        <aside className="owner-assurance glass-panel">
          <div className="trust-ring"><span>OS</span><i /></div>
          <p className="eyebrow">MUNKAMENET BIZONYOSSÁGA</p>
          <h3>Helyi OS-bizalom</h3>
          <p>Az előnézet az operációs rendszer által már feloldott helyi munkamenetet tekinti a tulajdonosi kapcsolat alapjának.</p>
          <div className="assurance-meter"><span style={{ width: "72%" }} /></div>
          <small>Előnézeti bizonyosság · valódi értéket később a központi mag és a rendszerillesztő ad</small>
        </aside>
      </div>

      <div className="owner-policy-grid">
        <section className="owner-policy-card glass-panel">
          <span className="policy-icon">✓</span>
          <div><p className="eyebrow">NORMÁL HASZNÁLAT</p><h3>Nincs újrahitelesítés</h3><p>Vezérlőpult, helyi csevegés, megfigyelés és alacsony kockázatú felületi műveletek.</p></div>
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
            <p>Az eszközkulcs, a tulajdonosi azonosító és a helyi rendszer-munkamenet együtt biztosítja a folytonosságot.</p>
          </div>
          <span className="origin-badge origin-preview">ELŐNÉZET</span>
        </div>
        <div className="continuity-chain">
          <span><i>G</i><strong>Tulajdonosi azonosító</strong><small>AIO-••••-7F2A</small></span>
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
              <span className="origin-badge origin-vision">ÚJ ESZKÖZ · TERV</span>
              <p>Válassz tulajdonosi igazolási módot:</p>
              <button onClick={() => setTransferResult("Jelkulcs-ellenőrzés előkészítve · szimulált")} type="button"><strong>Jelkulcs használata</strong><small>Rendszerhitelesítő vagy szinkronizált jelkulcs</small></button>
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
                    <small>Egyszer használatos kérés · rövid lejárat · előnézet, valódi kapcsolat nem jön létre</small>
                    <button onClick={() => setTransferResult(mobileProfileTrusted ? "Mobilprofil felismerve · tulajdonosi jóváhagyásra vár" : "Nincs aktív, hitelesített mobilprofil · QR-belépés nem használható")} type="button">Szimulált beolvasás</button>
                    {transferResult.includes("jóváhagyásra vár") && (
                      <button onClick={() => { setNewMachineApproved(true); setTransferResult("Új gép jóváhagyva · szimulált eszközkötés létrejött"); }} type="button">Jóváhagyás szimulálása mobilon</button>
                    )}
                  </div>
                </div>
              )}
              <button onClick={() => setTransferResult("Helyreállítási folyamat megnyitva · szimulált")} type="button"><strong>Helyreállítás</strong><small>Helyreállítási kulcs vagy biztonsági eszköz</small></button>
              <button onClick={() => setTransferResult("Új, különálló ALL-is-One példány választva · szimulált")} type="button"><strong>Új ALL-is-One létrehozása</strong><small>A korábbi tulajdonosi azonosító nem kerül átvételre</small></button>
              {transferResult && <output>{transferResult}</output>}
            </div>
          )}
        </section>
      </div>

      <section className="remote-trust-panel glass-panel">
        <div>
          <p className="eyebrow">TÁVOLI HOZZÁFÉRÉS</p>
          <h3>{remoteEnabled ? "Előkészítés alatt" : "Kikapcsolva"}</h3>
          <p>A távoli hozzáférés külön bizalmi hálózat, eszközkötés és VPN után engedélyezhető.</p>
        </div>
        <span className="origin-badge origin-vision">TERV</span>
        <label className="owner-switch">
          <input checked={remoteEnabled} onChange={(event) => setRemoteEnabled(event.target.checked)} type="checkbox" />
          <span>{remoteEnabled ? "Szimulált előkészítés" : "Kikapcsolva"}</span>
        </label>
      </section>

      <section className="trust-devices-panel glass-panel">
        <div className="view-section-heading">
          <div><p className="eyebrow">TRUST NETWORK · ESZKÖZÖK</p><h3>Tulajdonosi eszközkötések</h3></div>
          <span className="origin-badge origin-vision">TERV</span>
        </div>
        <p className="trust-devices-intro">Itt lesz látható, mely eszközök igazolhatják a tulajdonost. Az előnézet nem hoz létre valódi kulcsot, VPN-kapcsolatot vagy távoli hozzáférést.</p>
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
            <button onClick={() => { setMobileProfileTrusted((value) => !value); setNewMachineApproved(false); setTransferResult(""); }} type="button">{mobileProfileTrusted ? "Visszavonás" : "Előnézet visszaállítása"}</button>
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
  const featureOptions = ["Gépállapot-monitor", "Gyors csevegés", "Ügynökközpont", "Fejlesztői napló"];
  return (
    <section className="settings-view" aria-labelledby="settings-title">
      <header className="settings-heading glass-panel">
        <div>
          <p className="eyebrow">SZEMÉLYRE SZABÁS</p>
          <h2 id="settings-title">Felület és funkciók</h2>
          <p>Minden módosítás azonnal megjelenik ezen a helyi előnézeti felületen.</p>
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
              <label key={item}><span><strong>{item}</strong><small>Vezérlőpult-modulként megjeleníthető</small></span><input checked={features.includes(item)} onChange={() => onToggleFeature(item)} type="checkbox" /></label>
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
  const [widgetChatExpanded, setWidgetChatExpanded] = useState(false);
  const [widgetAlwaysOnTop, setWidgetAlwaysOnTop] = useState(false);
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
  const [features, setFeatures] = useState(["Gépállapot-monitor", "Gyors csevegés"]);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [preferencesReady, setPreferencesReady] = useState(false);
  const [chatProvider, setChatProvider] = useState("Helyi szimulátor");
  const [chatDataRoute, setChatDataRoute] = useState("Csak helyi");
  const [orbitalChatMode, setOrbitalChatMode] = useState<"write" | "dictate" | "conversation">("write");
  const [orbitalChatCollapsed, setOrbitalChatCollapsed] = useState(false);
  const [voiceSessionState, setVoiceSessionState] = useState<"off" | "listening" | "active" | "paused">("off");
  const [selectedOrbit, setSelectedOrbit] = useState("core");
  const [dashboardView, setDashboardView] = useState<"classic" | "orbital">("orbital");
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [sidebarPinned, setSidebarPinned] = useState(true);
  const [securityLocked, setSecurityLocked] = useState(false);
  const [securityMenuOpen, setSecurityMenuOpen] = useState(false);
  const [orbitalWindows, setOrbitalWindows] = useState<OrbitalWindowState[]>([]);
  const [orbitalWindowSequence, setOrbitalWindowSequence] = useState(20);
  const [orbitalLabelOffsets, setOrbitalLabelOffsets] =
    useState<Record<string, { x: number; y: number }>>(defaultOrbitalLabelOffsets);
  const [orbitalLabelOffsetsLoaded, setOrbitalLabelOffsetsLoaded] = useState(false);
  const orbitalLabelDrag = useRef<{ id: string; startX: number; startY: number; x: number; y: number } | null>(null);
  const orbitalWindowAction = useRef<{
    id: string;
    mode: "move" | "resize-n" | "resize-e" | "resize-s" | "resize-w" | "resize-ne" | "resize-se" | "resize-sw" | "resize-nw";
    startX: number;
    startY: number;
    x: number;
    y: number;
    width: number;
    height: number;
  } | null>(null);
  const dragOffset = useRef({ x: 0, y: 0 });
  const widgetWasDragged = useRef(false);

  const currentState = stateCopy[coreState];
  const simulatedPulse = useMemo(
    () => (coreState === "speaking" ? "Hangszimuláció aktív" : "Előnézeti mód"),
    [coreState],
  );


  useEffect(() => {
    try {
      const stored = window.localStorage.getItem("all-is-one-orbital-label-offsets");
      if (stored) {
        setOrbitalLabelOffsets({
          ...defaultOrbitalLabelOffsets,
          ...JSON.parse(stored),
        });
      }
    } catch {
      window.localStorage.removeItem("all-is-one-orbital-label-offsets");
    } finally {
      setOrbitalLabelOffsetsLoaded(true);
    }
  }, []);

  useEffect(() => {
    if (!orbitalLabelOffsetsLoaded) return;
    window.localStorage.setItem("all-is-one-orbital-label-offsets", JSON.stringify(orbitalLabelOffsets));
  }, [orbitalLabelOffsets, orbitalLabelOffsetsLoaded]);

  function orbitalLabelProps(id: string) {
    const offset = orbitalLabelOffsets[id] ?? { x: 0, y: 0 };
    return {
      style: { "--label-x": `${offset.x}px`, "--label-y": `${offset.y}px` } as CSSProperties,
      onClick: (event: ReactPointerEvent<HTMLSpanElement>) => event.stopPropagation(),
      onPointerDown: (event: ReactPointerEvent<HTMLSpanElement>) => {
        event.stopPropagation();
        orbitalLabelDrag.current = { id, startX: event.clientX, startY: event.clientY, x: offset.x, y: offset.y };
        event.currentTarget.setPointerCapture(event.pointerId);
      },
      onPointerMove: (event: ReactPointerEvent<HTMLSpanElement>) => {
        const drag = orbitalLabelDrag.current;
        if (!drag || drag.id !== id || !event.currentTarget.hasPointerCapture(event.pointerId)) return;
        setOrbitalLabelOffsets((current) => ({
          ...current,
          [id]: { x: drag.x + event.clientX - drag.startX, y: drag.y + event.clientY - drag.startY },
        }));
      },
      onPointerUp: (event: ReactPointerEvent<HTMLSpanElement>) => {
        orbitalLabelDrag.current = null;
        if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId);
      },
    };
  }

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
    if (activeNav !== "Áttekintés" || dashboardView !== "orbital") return;
    const stage = document.querySelector<HTMLElement>(".core-panel-orbital .orbital-stage");
    if (!stage) return;
    const keepWindowsInsideStage = () => {
      const rect = stage.getBoundingClientRect();
      setOrbitalWindows((windows) => {
        let changed = false;
        const fitted = windows.map((windowState) => {
          const width = Math.min(windowState.width, Math.max(240, rect.width - 24));
          const height = Math.min(windowState.height, Math.max(180, rect.height - 24));
          const x = Math.max(12, Math.min(windowState.x, Math.max(12, rect.width - width - 12)));
          const y = Math.max(12, Math.min(windowState.y, Math.max(12, rect.height - height - 12)));
          if (width !== windowState.width || height !== windowState.height || x !== windowState.x || y !== windowState.y) changed = true;
          return { ...windowState, width, height, x, y };
        });
        return changed ? fitted : windows;
      });
    };
    keepWindowsInsideStage();
    const observer = new ResizeObserver(keepWindowsInsideStage);
    observer.observe(stage);
    return () => observer.disconnect();
  }, [activeNav, dashboardView, sidebarCollapsed]);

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
      setFeatures(["Gépállapot-monitor", "Gyors csevegés"]);
    } else if (profile === "Gamer") {
      setFontScale(1.05); setAccent("#55e778"); setDensity("Levegős");
      setFeatures(["Gépállapot-monitor", "Gyors csevegés", "Ügynökközpont"]);
    } else {
      setFontScale(0.9); setAccent("#ffbd3c"); setDensity("Kompakt");
      setFeatures(["Gépállapot-monitor", "Ügynökközpont", "Fejlesztői napló"]);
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
    void previewDashboardGateway.sendIntent(createDashboardIntent("communication.message.submit", "chat", { text: trimmed, mode: orbitalChatMode }));
  }

  function submitSuggestedMessage(text: string) {
    const trimmed = text.trim();
    if (!trimmed) return;
    setSentMessages((items) => [...items, trimmed]);
    setMessage("");
  }

  function selectOrbitalChatMode(mode: "write" | "dictate" | "conversation") {
    setOrbitalChatMode(mode);
    setVoiceSessionState(mode === "write" ? "off" : mode === "dictate" ? "listening" : "active");
    setCoreState(mode === "write" ? "working" : "speaking");
    void previewDashboardGateway.sendIntent(createDashboardIntent(`communication.mode.${mode}` as "communication.mode.write" | "communication.mode.dictate" | "communication.mode.conversation", "chat"));
  }

  function openOrbitalWindow(entityId: string, event: ReactPointerEvent<HTMLButtonElement>) {
    const content = orbitalPanelContent[entityId];
    if (!content) return;
    const stage = event.currentTarget.closest(".orbital-stage");
    const stageRect = stage?.getBoundingClientRect();
    const sourceRect = event.currentTarget.getBoundingClientRect();
    const originX = sourceRect.left + sourceRect.width / 2 - (stageRect?.left ?? 0);
    const originY = sourceRect.top + sourceRect.height / 2 - (stageRect?.top ?? 0);
    const availableWidth = stageRect?.width ?? 1000;
    const availableHeight = stageRect?.height ?? 650;
    const width = Math.min(390, Math.max(240, availableWidth * 0.28), Math.max(240, availableWidth - 24));
    const height = Math.min(300, Math.max(180, availableHeight - 24));
    const maxX = Math.max(18, (stageRect?.width ?? 1000) - width - 18);
    const maxY = Math.max(18, (stageRect?.height ?? 650) - height - 18);
    const sequence = orbitalWindowSequence + 1;
    setOrbitalWindowSequence(sequence);
    setOrbitalWindows((windows) => {
      const existing = windows.find((windowState) => windowState.entityId === entityId && !windowState.closing);
      if (existing) {
        return windows.map((windowState) => windowState.id === existing.id ? { ...windowState, z: sequence } : windowState);
      }
      return [...windows, {
        id: `${entityId}-${Date.now()}`,
        entityId,
        title: content.title,
        status: content.status,
        x: Math.min(maxX, Math.max(18, originX + 34)),
        y: Math.min(maxY, Math.max(18, originY - 54)),
        width,
        height,
        originX,
        originY,
        z: sequence,
      }];
    });
    setSelectedOrbit(entityId);
    void previewDashboardGateway.sendIntent(createDashboardIntent("orbital.component.open", entityId));
  }



  function focusOrbitalWindow(id: string) {
    const sequence = orbitalWindowSequence + 1;
    setOrbitalWindowSequence(sequence);
    setOrbitalWindows((windows) => windows.map((windowState) => windowState.id === id ? { ...windowState, z: sequence } : windowState));
  }

  function closeOrbitalWindow(id: string) {
    const target = orbitalWindows.find((windowState) => windowState.id === id)?.entityId;
    void previewDashboardGateway.sendIntent(createDashboardIntent("orbital.component.close", target));
    setOrbitalWindows((windows) => windows.map((windowState) => windowState.id === id ? { ...windowState, closing: true } : windowState));
    window.setTimeout(() => setOrbitalWindows((windows) => windows.filter((windowState) => windowState.id !== id)), 260);
  }

  function beginOrbitalWindowAction(event: ReactPointerEvent<HTMLElement>, windowState: OrbitalWindowState, mode: "move" | "resize-n" | "resize-e" | "resize-s" | "resize-w" | "resize-ne" | "resize-se" | "resize-sw" | "resize-nw") {
    focusOrbitalWindow(windowState.id);
    orbitalWindowAction.current = {
      id: windowState.id,
      mode,
      startX: event.clientX,
      startY: event.clientY,
      x: windowState.x,
      y: windowState.y,
      width: windowState.width,
      height: windowState.height,
    };
    event.currentTarget.setPointerCapture(event.pointerId);
  }

  function updateOrbitalWindowAction(event: ReactPointerEvent<HTMLElement>) {
    const action = orbitalWindowAction.current;
    if (!action || !event.currentTarget.hasPointerCapture(event.pointerId)) return;
    const deltaX = event.clientX - action.startX;
    const deltaY = event.clientY - action.startY;
    setOrbitalWindows((windows) => windows.map((windowState) => {
      if (windowState.id !== action.id) return windowState;
      if (action.mode === "move") {
        return { ...windowState, x: Math.max(0, action.x + deltaX), y: Math.max(0, action.y + deltaY) };
      }
      const north = action.mode.includes("n");
      const east = action.mode.includes("e");
      const south = action.mode.includes("s");
      const west = action.mode.includes("w");
      const width = Math.max(280, action.width + (east ? deltaX : west ? -deltaX : 0));
      const height = Math.max(220, action.height + (south ? deltaY : north ? -deltaY : 0));
      return {
        ...windowState,
        x: west ? action.x + (action.width - width) : windowState.x,
        y: north ? action.y + (action.height - height) : windowState.y,
        width,
        height,
      };
    }));
  }

  function endOrbitalWindowAction(event: ReactPointerEvent<HTMLElement>) {
    orbitalWindowAction.current = null;
    if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId);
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
                ? "Kattints a Földre a vezérlőpult megnyitásához"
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
                aria-label="ALL-is-One widget visszahozása"
                onClick={() => setWidgetHidden(false)}
                title="Minialkalmazás visszahozása"
                type="button"
              >
                ‹
              </button>
            )}
            <div
              className={`${widgetDocked ? "floating-widget widget-docked" : "floating-widget"}${widgetHidden ? " widget-hidden" : ""}${widgetAlwaysOnTop ? " widget-always-on-top" : ""}`}
              data-window-level={widgetAlwaysOnTop ? "always-on-top" : "normal"}
              style={widgetPosition && !widgetDocked ? { left: widgetPosition.x, top: widgetPosition.y, right: "auto", transform: "none" } : undefined}
            >
              <button
                className="widget-drag-handle"
                aria-label="Minialkalmazás áthelyezése"
                onPointerDown={startWidgetDrag}
                onPointerMove={moveWidget}
                onPointerUp={(event) => event.currentTarget.releasePointerCapture(event.pointerId)}
                type="button"
              >
                <span aria-hidden="true">✥</span>
              </button>
              <button
                className="widget-menu-toggle"
                aria-label={widgetMenuOpen ? "Minialkalmazás menüjének bezárása" : "Minialkalmazás menüjének megnyitása"}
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
                aria-label="Vezérlőpult megnyitása"
                onClick={() => {
                  if (!widgetWasDragged.current) setLaunchPhase("complete");
                  widgetWasDragged.current = false;
                }}
                type="button"
              >
                <span className="widget-live-visual" aria-hidden="true">
                  <CinematicEarthVisual state={coreState} securityLocked={securityLocked} widgetScale />
                </span>
              </button>
              <button
                className="widget-side-hide"
                aria-label="Minialkalmazás elrejtése a jobb képernyőszélre"
                onClick={() => {
                  setWidgetHidden(true);
                  setWidgetMenuOpen(false);
                }}
                title="Minialkalmazás elrejtése"
                type="button"
              >
                ›
              </button>
              <section className={`widget-chat${widgetChatExpanded ? " expanded" : ""}`} aria-label="Minialkalmazás csevegése">
                <div className="widget-chat-row">
                  <button aria-label="Írás" className={orbitalChatMode === "write" ? "active" : ""} onClick={() => selectOrbitalChatMode("write")} title="Írás" type="button">⌨</button>
                  <button aria-label="Diktálás" className={orbitalChatMode === "dictate" ? "active" : ""} onClick={() => { selectOrbitalChatMode("dictate"); setWidgetChatExpanded(true); }} title="Diktálás" type="button">⌁</button>
                  <button aria-label="Beszélgetés" className={orbitalChatMode === "conversation" ? "active" : ""} onClick={() => { selectOrbitalChatMode("conversation"); setWidgetChatExpanded(true); }} title="Beszélgetés" type="button">◉</button>
                  <input
                    aria-label="Üzenet az ALL-is-One rendszernek"
                    onFocus={() => setWidgetChatExpanded(true)}
                    onChange={(event) => setMessage(event.target.value)}
                    onKeyDown={(event) => { if (event.key === "Enter") submitMessage(); }}
                    placeholder={orbitalChatMode === "write" ? "Kérdezz vagy adj utasítást…" : orbitalChatMode === "dictate" ? "Diktálásra kész…" : "Beszélgetési mód aktív…"}
                    value={message}
                  />
                  <button aria-label="Üzenet küldése" onClick={submitMessage} type="button">↑</button>
                  <button aria-label={widgetChatExpanded ? "Csevegés összecsukása" : "Csevegés kibontása"} onClick={() => setWidgetChatExpanded((value) => !value)} type="button">{widgetChatExpanded ? "⌃" : "⌄"}</button>
                </div>
                <div className="widget-chat-expansion">
                  <div className="widget-chat-history">
                    {sentMessages.length === 0
                      ? <p><strong>ALL-is-One</strong> A rendszer készen áll.</p>
                      : sentMessages.slice(-4).map((item, index) => <p key={`${item}-${index}`}>{item}</p>)}
                  </div>
                  {orbitalChatMode === "dictate" && <p className="widget-voice-state">Diktálás · az átirat elküldés előtt szerkeszthető</p>}
                  {orbitalChatMode === "conversation" && (
                    <div className="widget-voice-session">
                      <span><i /> {voiceSessionState === "paused" ? "Beszélgetés szüneteltetve" : "Beszélgetési munkamenet"}</span>
                      <button disabled={voiceSessionState === "off"} onClick={() => setVoiceSessionState((state) => state === "paused" ? "active" : "paused")} type="button">{voiceSessionState === "paused" ? "Folytatás" : "Szünet"}</button>
                      <button onClick={() => { setVoiceSessionState("off"); setCoreState("working"); }} type="button">Leállítás</button>
                    </div>
                  )}
                </div>
              </section>
              <div className={widgetMenuOpen ? "widget-menu menu-open" : "widget-menu"} aria-label="Minialkalmazás gyorsmenüje">
                <button
                  aria-pressed={widgetAlwaysOnTop}
                  onClick={() => setWidgetAlwaysOnTop((value) => !value)}
                  type="button"
                >
                  <span>{widgetAlwaysOnTop ? "●" : "○"}</span>
                  Mindig látható
                </button>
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
        className={`dashboard density-${density.toLowerCase()} state-${coreState} ${sidebarCollapsed ? "sidebar-collapsed" : ""} ${launchPhase === "complete" || launchPhase === "widget" ? "dashboard-visible" : ""}`}
        style={{ "--ui-accent": accent, "--ui-font-scale": fontScale } as CSSProperties}
      >
      <div className="ambient-grid" aria-hidden="true" />
      <aside className="sidebar">
        <button
          className="sidebar-collapse"
          aria-label={sidebarCollapsed ? "Oldalsáv kinyitása" : "Oldalsáv becsukása"}
          onClick={() => {
            setSidebarCollapsed((value) => !value);
            setSidebarPinned(false);
          }}
          title={sidebarCollapsed ? "Oldalsáv kinyitása" : "Oldalsáv becsukása"}
          type="button"
        >
          {sidebarCollapsed ? "›" : "‹"}
        </button>
        <button
          className={`sidebar-pin ${sidebarPinned ? "active" : ""}`}
          aria-label={sidebarPinned ? "Oldalsáv rögzítésének feloldása" : "Oldalsáv rögzítése"}
          onClick={() => {
            setSidebarPinned((value) => !value);
            setSidebarCollapsed(false);
          }}
          title={sidebarPinned ? "Rögzítés feloldása" : "Oldalsáv rögzítése"}
          type="button"
        >
          ⌖
        </button>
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
          Vizuális előnézet
        </div>
        <nav aria-label="Fő navigáció">
          {navItems.map(([label, icon, status]) => (
            <button
              className={activeNav === label ? "nav-item active" : "nav-item"}
              key={label}
              onClick={() => setActiveNav(label)}
              title={`${label} · ${status === "LOCAL" ? "helyi felületi beállítás" : status === "PREVIEW" ? "szimulált előnézet" : "tervezett képesség"}`}
              type="button"
            >
              <span className="nav-icon">{icon}</span>
              <span>{label}</span>
              <span aria-label={statusLabel[status]} className={`nav-origin nav-origin-${status.toLowerCase()}`}>{status === "PREVIEW" ? "E" : status === "VISION" ? "T" : "H"}</span>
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
                {activeNav === "Tulajdonos" ? "ELŐNÉZET · személyes tér" : surfaceStatus[activeNav] === "VISION" ? "TERV · tervezett felület" : surfaceStatus[activeNav] === "LOCAL" ? "HELYI · helyi beállítás" : "ELŐNÉZET · szimulált adatok"}
              </span>
            </p>
            <h1>{activeNav === "Áttekintés" ? "Vezérlőpult" : activeNav}</h1>
          </div>
          <div className="topbar-status">
            <div className="dashboard-view-switch" role="group" aria-label="Vezérlőpult nézete">
              <button className={activeNav === "Áttekintés" && dashboardView === "classic" ? "active" : ""} onClick={() => { setActiveNav("Áttekintés"); setDashboardView("classic"); }} type="button">Klasszikus</button>
              <button className={activeNav === "Áttekintés" && dashboardView === "orbital" ? "active" : ""} onClick={() => { setActiveNav("Áttekintés"); setDashboardView("orbital"); }} type="button">Orbitális</button>
            </div>
            <button
              className="collapse-to-widget"
              aria-label="Vezérlőpult visszazárása minialkalmazás nézetbe"
              onClick={() => {
                setWidgetDocked(false);
                setWidgetHidden(false);
                setWidgetMenuOpen(false);
                setLaunchPhase("widget");
              }}
              type="button"
            >
              <span className="collapse-orbit" aria-hidden="true"><i /></span>
              Minialkalmazás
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
            <span className="online"><i /> Kapcsolódva</span>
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
                    <div><strong>{ownerName}</strong><small>Helyi tulajdonos · Előnézet</small></div>
                  </header>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◎</i><span><strong>Tulajdonosi központ</strong><small>Identitás, munkamenet és bizalom</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>G</i><span><strong>Személyes profil</strong><small>Opcionális adatok és helyreállítás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◇</i><span><strong>Eszközök és belépés</strong><small>Mobilprofil, QR és gépváltás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>⌘</i><span><strong>Biztonság és munkamenet</strong><small>OS-bizalom és megerősítések</small></span></button>
                  <footer><span><i /> Aktív · ezen a gépen</span><span className="origin-badge origin-preview">ELŐNÉZET</span></footer>
                </div>
              )}
            </div>
          </div>
        </header>

        {activeNav === "Áttekintés" && dashboardView === "orbital" ? (
        <div className="overview-orbital-space">
          <section className="core-panel core-panel-orbital" aria-label="ALL-is-One rendszertér">
            <div className="orbital-stage" aria-label={`${currentState.label} vizualizáció`}>
              <CinematicEarthVisual
                state={coreState}
                orbitalScale
                securityLocked={securityLocked}
              />
              <div className={`system-orbits system-orbits-${coreState}`}>
                <svg className="satellite-orbit-map" viewBox="0 0 1000 600" preserveAspectRatio="none" aria-hidden="true">
                  <defs>
                    <linearGradient id="orbit-fade-a" x1="0" y1="0" x2="1" y2="0">
                      <stop offset="0" stopColor="white" stopOpacity="0" />
                      <stop offset=".22" stopColor="#e9f9ff" stopOpacity=".42" />
                      <stop offset=".58" stopColor="#ffffff" stopOpacity=".16" />
                      <stop offset="1" stopColor="white" stopOpacity="0" />
                    </linearGradient>
                    <linearGradient id="orbit-fade-b" x1="1" y1="0" x2="0" y2="1">
                      <stop offset="0" stopColor="white" stopOpacity="0" />
                      <stop offset=".34" stopColor="#dff6ff" stopOpacity=".34" />
                      <stop offset=".76" stopColor="#ffffff" stopOpacity=".1" />
                      <stop offset="1" stopColor="white" stopOpacity="0" />
                    </linearGradient>
                  </defs>
                  {showOrbitalFleet && (
                    <>
                      <ellipse className="satellite-orbit-line orbit-line-1" cx="500" cy="300" rx="438" ry="154" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-2" cx="486" cy="292" rx="286" ry="272" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-3" cx="510" cy="306" rx="452" ry="112" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-4" cx="494" cy="298" rx="332" ry="258" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-5" cx="518" cy="288" rx="444" ry="188" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-6" cx="478" cy="312" rx="248" ry="282" pathLength="100" />
                      <ellipse className="satellite-orbit-line orbit-line-7" cx="506" cy="302" rx="416" ry="226" pathLength="100" />
                    </>
                  )}
                  <ellipse className="satellite-orbit-line orbit-line-moon" cx="500" cy="300" rx="468" ry="264" pathLength="100" />
                  <path className="shuttle-data-route shuttle-data-route-inbound" d="M 180 120 Q 320 170 438 260" pathLength="100" />
                  <path className="shuttle-data-route shuttle-data-route-outbound" d="M 572 342 Q 720 390 858 474" pathLength="100" />
                </svg>
                <button
                  className={`earth-system-hitbox ${selectedOrbit === "core" ? "active" : ""}`}
                  aria-label="A teljes ALL-is-One rendszer állapota"
                  onClick={(event) => openOrbitalWindow("core", event)}
                  type="button"
                >
                  <span className="orbit-label" {...orbitalLabelProps("core")}><strong>ALL-is-One</strong><small>KÖZPONTI MAG · ELŐNÉZET</small></span>
                </button>
                <button
                  className={`moon-node ${selectedOrbit === "storage" ? "active" : ""}`}
                  aria-label="Memória, tudás és tárhely"
                  onClick={(event) => openOrbitalWindow("storage", event)}
                  type="button"
                >
                  <span className="orbit-label" {...orbitalLabelProps("storage")}><strong>Tárhely</strong><small>MEMÓRIA · TUDÁS · TÁRHELY</small></span>
                </button>
                {showOrbitalFleet && orbitalEntities.map((entity) => (
                  <button
                    className={`satellite-node satellite-${entity.position} orbit-${entity.orbit} entity-${entity.kind} axis-${entity.axis} ${selectedOrbit === entity.id ? "active" : ""}`}
                    key={entity.id}
                    onClick={(event) => openOrbitalWindow(entity.id, event)}
                    type="button"
                  >
                    <span className="satellite-hit-anchor" aria-hidden="true" />
                    <span className="orbit-label" {...orbitalLabelProps(entity.id)}>
                      <strong>{entity.label}</strong>
                      <small className={`orbit-status status-${entity.status.toLowerCase()}`}>{statusLabel[entity.status]}</small>
                    </span>
                  </button>
                ))}
                <button
                  className={`security-ring-control ${securityLocked ? "locked" : ""}`}
                  aria-expanded={orbitalWindows.some((windowState) => windowState.entityId === "security" && !windowState.closing)}
                  onClick={(event) => openOrbitalWindow("security", event)}
                  type="button"
                >
                  <span>◇</span>
                  <span className="orbit-label" {...orbitalLabelProps("security")}><strong>Biztonság</strong><small>{securityLocked ? "ZÁROLVA" : "VÉDETT · ELŐNÉZET"}</small></span>
                </button>
                {securityLocked && (
                  <button
                    className="locked-exit-control"
                    onClick={() => { setSecurityLocked(false); setSecurityMenuOpen(false); setCoreState("working"); }}
                    type="button"
                  >
                    <span>◇</span> Zárolás feloldása
                  </button>
                )}
                <button
                  className={`orbital-chat-collapse${orbitalChatCollapsed ? " collapsed" : ""}`}
                  aria-label={orbitalChatCollapsed ? "Orbitális beszélgetés kinyitása" : "Orbitális beszélgetés becsukása"}
                  onClick={() => setOrbitalChatCollapsed((value) => !value)}
                  type="button"
                >
                  {orbitalChatCollapsed ? "›" : "‹"}
                </button>
                <section
                  className={`orbital-chat-stream${orbitalChatCollapsed ? " collapsed" : ""}`}
                  aria-label="Orbitális beszélgetés"
                >
                  <div className="orbital-chat-lines" aria-live="polite">
                    <p><span>ALL-is-One</span> A rendszer készen áll. <button onClick={() => submitSuggestedMessage("Mutasd a rendszer állapotát")} type="button">Mutasd a rendszer állapotát</button></p>
                    {sentMessages.slice(-4).map((item, index) => <p className="chat-line-user" key={`${item}-${index}`}>{item}</p>)}
                  </div>
                  {orbitalChatMode !== "write" && (
                    <div className={`orbital-voice-session voice-${voiceSessionState}`}>
                      <span><i />{orbitalChatMode === "dictate"
                        ? voiceSessionState === "listening" ? "Diktálás · átirat készül" : "Diktálásra kész"
                        : voiceSessionState === "paused" ? "Beszélgetés szüneteltetve" : voiceSessionState === "active" ? "Beszélgetés aktív · Előnézet" : "Beszélgetés leállítva"}</span>
                      {orbitalChatMode === "dictate" ? (
                        <button onClick={() => setVoiceSessionState((current) => current === "listening" ? "off" : "listening")} type="button">{voiceSessionState === "listening" ? "Átirat lezárása" : "Diktálás indítása"}</button>
                      ) : (
                        <div>
                          <button disabled={voiceSessionState === "off"} onClick={() => { const next = voiceSessionState === "paused" ? "active" : "paused"; setVoiceSessionState(next); void previewDashboardGateway.sendIntent(createDashboardIntent(next === "active" ? "communication.voice.resume" : "communication.voice.pause", "chat")); }} type="button">{voiceSessionState === "paused" ? "Folytatás" : "Szünet"}</button>
                          <button onClick={() => { setVoiceSessionState("off"); setCoreState("working"); void previewDashboardGateway.sendIntent(createDashboardIntent("communication.voice.stop", "chat")); }} type="button">Leállítás</button>
                        </div>
                      )}
                    </div>
                  )}
                  <div className="orbital-chat-composer">
                    <div className="orbital-chat-modes" role="group" aria-label="Kommunikációs mód">
                      <button aria-label="Írás" aria-pressed={orbitalChatMode === "write"} className={orbitalChatMode === "write" ? "active" : ""} data-intent="communication.mode.write" onClick={() => selectOrbitalChatMode("write")} title="Írás" type="button">⌨</button>
                      <button aria-label="Diktálás" aria-pressed={orbitalChatMode === "dictate"} className={orbitalChatMode === "dictate" ? "active" : ""} data-intent="communication.mode.dictate" onClick={() => selectOrbitalChatMode("dictate")} title="Diktálás · Előnézet" type="button">⌁</button>
                      <button aria-label="Beszélgetés" aria-pressed={orbitalChatMode === "conversation"} className={orbitalChatMode === "conversation" ? "active" : ""} data-intent="communication.mode.conversation" onClick={() => selectOrbitalChatMode("conversation")} title="Folyamatos beszélgetés · Előnézet" type="button">◉</button>
                    </div>
                    <input
                      aria-label="Üzenet az ALL-is-One rendszernek"
                      onChange={(event) => setMessage(event.target.value)}
                      onKeyDown={(event) => { if (event.key === "Enter") submitMessage(); }}
                      placeholder={orbitalChatMode === "write" ? "Kérdezz vagy adj utasítást…" : orbitalChatMode === "dictate" ? "Diktálásra kész…" : "Beszélgetési mód aktív…"}
                      value={message}
                    />
                    <button aria-label="Üzenet küldése" onClick={submitMessage} type="button">↑</button>
                  </div>
                </section>
                <div className="orbital-window-layer">
                  {orbitalWindows.map((windowState) => {
                    const content = orbitalPanelContent[windowState.entityId];
                    return (
                      <section
                        aria-label={`${windowState.title} lebegő ablak`}
                        className={`orbital-work-window${windowState.closing ? " closing" : ""}`}
                        key={windowState.id}
                        onPointerDown={() => focusOrbitalWindow(windowState.id)}
                        style={{
                          left: windowState.x,
                          top: windowState.y,
                          width: windowState.width,
                          height: windowState.height,
                          zIndex: windowState.z,
                          "--origin-x": `${windowState.originX - windowState.x}px`,
                          "--origin-y": `${windowState.originY - windowState.y}px`,
                        } as CSSProperties}
                      >
                        <header
                          className="orbital-window-header"
                          onPointerDown={(event) => beginOrbitalWindowAction(event, windowState, "move")}
                          onPointerMove={updateOrbitalWindowAction}
                          onPointerUp={endOrbitalWindowAction}
                        >
                          <div><small>{statusLabel[windowState.status]}</small><strong>{windowState.title}</strong></div>
                          <button aria-label={`${windowState.title} bezárása`} onClick={() => closeOrbitalWindow(windowState.id)} type="button">×</button>
                        </header>
                        <div className="orbital-window-content">
                          <p>{content?.summary}</p>
                          <ul>{content?.items.map((item) => <li key={item}><i />{item}<span>ELŐNÉZET</span></li>)}</ul>
                          {windowState.entityId === "security" && (
                            <div className="orbital-window-actions">
                              <button onClick={() => { setSecurityLocked((value) => !value); setCoreState("working"); }} type="button">{securityLocked ? "Zárolás feloldása" : "Rendszer zárolása"}</button>
                              <button onClick={() => setActiveNav("Engedélyek")} type="button">Engedélyek</button>
                            </div>
                          )}
                        </div>
                        {(["n", "e", "s", "w", "ne", "se", "sw", "nw"] as const).map((edge) => (
                          <button
                            aria-label={`${windowState.title} ablak átméretezése · ${edge}`}
                            className={`orbital-window-resize resize-${edge}`}
                            key={edge}
                            onPointerDown={(event) => beginOrbitalWindowAction(event, windowState, `resize-${edge}`)}
                            onPointerMove={updateOrbitalWindowAction}
                            onPointerUp={endOrbitalWindowAction}
                            type="button"
                          />
                        ))}
                      </section>
                    );
                  })}
                </div>
              </div>
              <div className="core-readout">
                <span className="readout-dot" />
                {selectedOrbit === "core"
                  ? "KÖZPONTI MAG · TELJES RENDSZER"
                  : selectedOrbit === "storage"
                    ? "TÁRHELY · MEMÓRIA ÉS TUDÁS"
                    : `${orbitalEntities.find((entity) => entity.id === selectedOrbit)?.label.toLocaleUpperCase("hu-HU") ?? "KÖZPONTI MAG"} · ÁLLAPOT`}
              </div>
            </div>
          </section>
        </div>
        ) : activeNav === "Áttekintés" ? (
        <div className={features.includes("Gyors csevegés") ? "content-grid" : "content-grid content-grid-no-chat"}>
          <section className="core-panel glass-panel" aria-labelledby="core-title">
            <div className="core-panel-heading">
              <div>
                <p className="eyebrow">KÖZPONTI ÁLLAPOTMAG</p>
                <h2 id="core-title">{currentState.label}</h2>
                <p>{currentState.detail}</p>
              </div>
              <div className="verified-state"><span>✓</span>Szimulált állapot</div>
            </div>
            <div className="orbital-stage" aria-label={`${currentState.label} vizualizáció`}>
              <CinematicEarthVisual state={coreState} />
              <div className="core-readout"><span className="readout-dot" />CORE</div>
            </div>
            <div className="state-switcher" role="group" aria-label="Előnézeti állapot">
              {(["idle", "working", "speaking"] as CoreState[]).map((state) => (
                <button className={coreState === state ? "state-button active" : "state-button"} key={state} onClick={() => setCoreState(state)} type="button">
                  <span className={`state-symbol symbol-${state}`} />{stateCopy[state].label}
                </button>
              ))}
            </div>
          </section>
          {features.includes("Gyors csevegés") && (
          <aside className="chat-panel glass-panel" aria-labelledby="chat-title">
            <div className="section-heading chat-heading">
              <div><p className="eyebrow">HELYI MUNKAMENET</p><h2 id="chat-title">Beszélgetés</h2></div>
              <span className="model-pill">Helyi · Előnézet</span>
            </div>
            <div className="conversation" aria-live="polite">
              <div className="message user-message"><p>Mi történik most?</p><small>14:31</small></div>
              <div className="message assistant-message"><span className="assistant-mark">◉</span><div><p>A rendszer stabil. Figyelem a folyamatokat és készen állok.</p><small>ALL-is-One · szimulált válasz</small></div></div>
              {sentMessages.map((item, index) => <div className="message user-message" key={`${item}-${index}`}><p>{item}</p><small>most · Előnézet</small></div>)}
            </div>
            <div className="composer">
              <button aria-label="Mikrofon" type="button">⌁</button>
              <input aria-label="Üzenet" onChange={(event) => setMessage(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter") submitMessage(); }} placeholder="Kérdezz vagy adj utasítást…" value={message} />
              <button className="send-button" aria-label="Küldés" onClick={submitMessage} type="button">↑</button>
            </div>
          </aside>
          )}
          <section className="status-strip">
            <article className="metric-card glass-panel"><p className="eyebrow">AUTONÓMIA</p><div className="ring-meter"><strong>62%</strong></div><p>Közepes szint</p><small>Biztonságos működés</small></article>
            <article className="metric-card glass-panel"><p className="eyebrow">JÓVÁHAGYÁSRA VÁR</p><strong className="large-number">2</strong><p>műveleti javaslat</p><button type="button">Megtekintés</button></article>
            {features.includes("Ügynökközpont") && <article className="metric-card glass-panel integration-card"><p className="eyebrow">ÜGYNÖKKÖZPONT</p><div className="connection-row"><span><i /> Központ</span><span><i /> Vizuális</span><span><i /> Rendszer</span></div><small>3 szimulált ügynök elérhető</small></article>}
            {features.includes("Fejlesztői napló") && <article className="activity-card glass-panel"><div className="section-heading"><div><p className="eyebrow">FEJLESZTŐI NAPLÓ</p><h2>Átjáróesemények</h2></div><button type="button">Összes</button></div><ul><li><i className="event-blue" /><span><strong>nézet.állapot.változott</strong><small>folyamatban → előnézet</small></span><time>14:31</time></li><li><i className="event-gold" /><span><strong>átjáró.szándék.kész</strong><small>Szimulált kérés előkészítve</small></span><time>14:30</time></li><li><i className="event-green" /><span><strong>illesztő.állapot.rendben</strong><small>Előnézeti illesztő elérhető</small></span><time>14:29</time></li></ul></article>}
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
