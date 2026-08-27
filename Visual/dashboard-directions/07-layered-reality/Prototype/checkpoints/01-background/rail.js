const layers = [
  "Surface",
  "Systems",
  "Knowledge",
  "Cognition",
  "Skills",
  "Agents",
  "AI Providers",
  "Core",
];

const layerIcons = {
  "Surface": `<svg aria-hidden="true" viewBox="0 0 48 48"><path d="m9 18 15-9 15 9-15 9-15-9Zm0 8 15 9 15-9M9 34l15 9 15-9" /></svg>`,
  "Systems": `<svg aria-hidden="true" viewBox="0 0 48 48"><circle cx="24" cy="11" r="4"/><circle cx="11" cy="35" r="4"/><circle cx="37" cy="35" r="4"/><path d="M24 15v9M11 31v-5h26v5M24 24 11 26m13-2 13 2" /></svg>`,
  "Knowledge": `<svg aria-hidden="true" viewBox="0 0 48 48"><circle cx="24" cy="24" r="3.5"/><circle cx="24" cy="8" r="3"/><circle cx="38" cy="16" r="3"/><circle cx="38" cy="32" r="3"/><circle cx="24" cy="40" r="3"/><circle cx="10" cy="32" r="3"/><circle cx="10" cy="16" r="3"/><path d="m24 20V11m3 11 8-5m-8 9 8 5m-11-3v9m-3-11-8 5m8-9-8-5" /></svg>`,
  "Cognition": `<svg aria-hidden="true" viewBox="0 0 48 48"><path d="M23 13c-3-5-10-3-10 2-5 1-6 8-2 11-3 5 1 11 6 10 1 5 6 5 8 2V13Zm2 0c3-5 10-3 10 2 5 1 6 8 2 11 3 5-1 11-6 10-1 5-6 5-8 2M17 16c3 0 5 2 5 5m-8 7c4-1 7 1 8 4m9-16c-3 0-5 2-5 5m8 7c-4-1-7 1-8 4" /></svg>`,
  "Skills": `<svg aria-hidden="true" viewBox="0 0 48 48"><path d="m24 7 3.4 10.6L38 21l-10.6 3.4L24 35l-3.4-10.6L10 21l10.6-3.4L24 7Z"/><path d="m34 32 1.5 4.5L40 38l-4.5 1.5L34 44l-1.5-4.5L28 38l4.5-1.5L34 32Z"/></svg>`,
  "Agents": `<svg aria-hidden="true" viewBox="0 0 48 48"><circle cx="24" cy="13" r="5"/><circle cx="11" cy="29" r="4"/><circle cx="37" cy="29" r="4"/><path d="M17 39c1-6 4-10 7-10s6 4 7 10M5 40c1-5 3-8 6-8 2 0 4 2 5 5m27 3c-1-5-3-8-6-8-2 0-4 2-5 5"/></svg>`,
  "AI Providers": `<svg aria-hidden="true" viewBox="0 0 48 48"><rect x="11" y="11" width="26" height="26" rx="6"/><path d="M18 24h12M24 18v12M16 6v5m8-5v5m8-5v5M16 37v5m8-5v5m8-5v5M6 16h5m-5 8h5m-5 8h5m26-16h5m-5 8h5m-5 8h5"/></svg>`,
  "Core": `<svg aria-hidden="true" viewBox="0 0 48 48"><path d="m24 7 15 9v17l-15 9-15-9V16l15-9Zm0 8 8 5v9l-8 5-8-5v-9l8-5Z"/><circle cx="24" cy="24" r="2.5" /></svg>`,
};

const layerLabels = {
  "Surface": "Felület",
  "Systems": "Rendszerek",
  "Knowledge": "Tudás",
  "Cognition": "Kogníció",
  "Skills": "Skillek",
  "Agents": "Ügynökök",
  "AI Providers": "AI-szolgáltatók",
  "Core": "Központi mag",
};

const submenuCatalog = {
  Surface: [
    ["overview", "Áttekintés"],
    ["conversation", "Beszélgetés"],
    ["workspaces", "Munkafelületek"],
    ["projects-tasks", "Projektek és feladatok"],
    ["approvals-notifications", "Jóváhagyások és értesítések"],
  ],
  Systems: [
    ["platform-devices", "Platformok és eszközök"],
    ["monitors-system", "Monitorok és rendszerállapot"],
    ["integrated-apps", "Integrált programok"],
    ["automations", "Automatizálások"],
    ["activity-logs", "Aktivitás és naplók"],
  ],
  Knowledge: [
    ["context-storage", "Kontextus és tárhely"],
    ["memory", "Memória"],
    ["foundation-knowledge", "Tudástár és alaptudás"],
    ["knowledge-graph", "Tudásgráf"],
    ["sources-evidence", "Források és bizonyítékok"],
    ["knowledge-ingestion", "Tudásbevitel és tanítási napló"],
  ],
  Cognition: [
    ["interpreted-responses", "Értelmezett válaszok"],
    ["provenance-confidence-conflicts", "Eredet, bizonyosság és konfliktusok"],
    ["language-communication", "Nyelv és kommunikáció"],
    ["learning-training", "Tanulás és képzés"],
    ["human-reviews", "Emberi felülvizsgálatok"],
    ["remote-ai-handoff", "Távoli AI-átadás"],
  ],
  Skills: [
    ["installed-capabilities", "Telepített skillek és képességek"],
    ["readiness", "Készenléti állapot"],
    ["permissions", "Jogosultságok"],
    ["resources-dependencies", "Erőforrások és függőségek"],
    ["licenses-compatibility", "Licencek és kompatibilitás"],
    ["capabilities-updates", "Új képességek és frissítések"],
  ],
  Agents: [
    ["agent-catalog", "Ügynökkatalógus"],
    ["active-agent-sessions", "Aktív ügynökök és munkamenetek"],
    ["agent-task-assignments", "Feladatok és hozzárendelések"],
    ["agent-runtimes", "Futási környezetek"],
    ["agent-authority-evidence", "Jogosultságok, naplók és bizonyítékok"],
  ],
  "AI Providers": [
    ["providers", "Szolgáltatók"],
    ["models", "Modellek és helyi modellek"],
    ["data-route-privacy", "Adatút és adatvédelem"],
    ["availability-health", "Elérhetőség és rendszerállapot"],
    ["consent-history", "Használati engedélyek és előzmények"],
  ],
  Core: [
    ["core-runtime", "Core és futtatókörnyezet"],
    ["constitution-policy", "Alkotmány és Policy"],
    ["identity-owner-session", "Identitás, tulajdonos és munkamenet"],
    ["security-integrity", "Biztonság és integritás"],
    ["decisions-operations-audit", "Döntések, műveletek és audit"],
    ["legal-compliance", "Jogi és megfelelőségi állapot"],
    ["version-release-readiness", "Rendszerverzió és kiadási készenlét"],
  ],
};

const rail = document.querySelector(".layer-rail");
const track = document.querySelector(".rail-track");
const points = [...document.querySelectorAll(".rail-point")];
const up = document.querySelector(".rail-arrow--up");
const down = document.querySelector(".rail-arrow--down");
const localTime = document.querySelector("#local-time");
const localDate = document.querySelector("#local-date");
const settingsWindow = document.querySelector(".settings-window");
const settingsTitle = document.querySelector("#settings-title");
const settingsClose = document.querySelector(".settings-close");
const settingsPages = [...document.querySelectorAll("[data-settings-page]")];
const settingsNav = [...document.querySelectorAll(".settings-nav [data-page]")];
const inspectorSource = document.querySelector("[data-core-connection]");
const inspector = document.querySelector(".inspector");
const inspectorCollapse = document.querySelector(".inspector-collapse");
const inspectorTab = document.querySelector(".inspector-tab");
const submenuCassettes = document.querySelector(".submenu-cassettes");
const submenuWindowStage = document.querySelector(".submenu-window-stage");
const surfaceGrid = document.querySelector(".surface-grid");
const gridCenterGlow = document.querySelector(".grid-center-glow");
const gridLightBeam = document.querySelector(".grid-light-beam");
const gridLightBeamShapes = [...gridLightBeam.querySelectorAll(".grid-light-beam-shape")];
const energyAxisRay = document.querySelector(".energy-axis-ray");
const energyOrb = document.querySelector(".energy-orb");
const energyAxisMarker = document.querySelector(".energy-axis-marker");
const compactChat = document.querySelector(".compact-chat");
const compactChatExpand = document.querySelector(".compact-chat-expand");
const compactChatComposer = document.querySelector(".compact-chat-composer");
const compactChatInput = compactChatComposer.querySelector("textarea");
const compactChatModes = [...document.querySelectorAll(".compact-chat-mode")];
const compactChatHomePoint = {
  x: compactChat.offsetLeft + compactChat.offsetWidth / 2,
  y: compactChat.offsetTop + Number.parseFloat(getComputedStyle(compactChat).minHeight) / 2,
};
let submenuCassetteItems = [];
let openSubmenuWindows = [];
let submenuWindowScrollLocked = false;
let activeGlowCellKey = "";
let glowAnimationTimer = 0;
let layoutTransitionPending = false;
let latestDashboardSnapshot = null;
let latestDashboardLoadState = "loading";
let dashboardSnapshotRequestPending = false;

const dashboardSnapshotEndpoint = "/api/core/api/dashboard/snapshot";

const dashboardWindowStates = Object.freeze({
  loading: { label: "Betöltés", message: "A Core állapotának beolvasása folyamatban van." },
  empty: { label: "Üres", message: "A Core elérhető, de még nincs megjeleníthető adat." },
  live: { label: "Élő", message: "A megjelenítés a Core aktuális read modeljét követi." },
  restricted: { label: "Korlátozott", message: "A munkamenet biztonsági állapota korlátozza a részleteket." },
  planned: { label: "Tervezett", message: "A funkció szerződése rögzített, az adatkapcsolat még nem készült el." },
  error: { label: "Hiba", message: "A Core állapota jelenleg nem olvasható be." },
});

const orbContext = energyOrb.getContext("2d");
const orbReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const orbGoldenAngle = Math.PI * (3 - Math.sqrt(5));
const normalizeOrbVector = ([x, y, z]) => {
  const length = Math.hypot(x, y, z) || 1;
  return [x / length, y / length, z / length];
};
const crossOrbVectors = ([ax, ay, az], [bx, by, bz]) => [
  ay * bz - az * by,
  az * bx - ax * bz,
  ax * by - ay * bx,
];
const orbPentagons = Array.from({ length: 48 }, (_, index) => {
  const y = 1 - 2 * (index + 0.5) / 48;
  const radial = Math.sqrt(Math.max(0, 1 - y * y));
  const longitude = index * orbGoldenAngle;
  const normal = [Math.cos(longitude) * radial, y, Math.sin(longitude) * radial];
  const reference = Math.abs(normal[1]) > 0.82 ? [1, 0, 0] : [0, 1, 0];
  const tangent = normalizeOrbVector(crossOrbVectors(reference, normal));
  const bitangent = normalizeOrbVector(crossOrbVectors(normal, tangent));
  const angularRadius = 0.29;
  const vertices = Array.from({ length: 5 }, (_, pointIndex) => {
    const angle = -Math.PI / 2 + pointIndex * Math.PI * 2 / 5;
    return normalizeOrbVector([
      normal[0] * Math.cos(angularRadius)
        + (tangent[0] * Math.cos(angle) + bitangent[0] * Math.sin(angle)) * Math.sin(angularRadius),
      normal[1] * Math.cos(angularRadius)
        + (tangent[1] * Math.cos(angle) + bitangent[1] * Math.sin(angle)) * Math.sin(angularRadius),
      normal[2] * Math.cos(angularRadius)
        + (tangent[2] * Math.cos(angle) + bitangent[2] * Math.sin(angle)) * Math.sin(angularRadius),
    ]);
  });
  return vertices.flatMap((start, edgeIndex) => {
    const end = vertices[(edgeIndex + 1) % vertices.length];
    return Array.from({ length: 8 }, (_, pointIndex) => {
      const progress = pointIndex / 8;
      return normalizeOrbVector([
        start[0] + (end[0] - start[0]) * progress,
        start[1] + (end[1] - start[1]) * progress,
        start[2] + (end[2] - start[2]) * progress,
      ]);
    });
  });
});

function rotateOrbPoint([x, y, z], yaw, pitch) {
  const yawX = x * Math.cos(yaw) + z * Math.sin(yaw);
  const yawZ = -x * Math.sin(yaw) + z * Math.cos(yaw);
  return [
    yawX,
    y * Math.cos(pitch) - yawZ * Math.sin(pitch),
    y * Math.sin(pitch) + yawZ * Math.cos(pitch),
  ];
}

function orbSelectionHash(index, cycle, shellSeed) {
  let value = Math.imul(index + 1, 2654435761) ^ Math.imul(cycle + shellSeed, 1597334677);
  value ^= value >>> 16;
  value = Math.imul(value, 2246822519);
  return (value ^ (value >>> 13)) >>> 0;
}

function orbWaveDirection(cycle, shellSeed) {
  const x = orbSelectionHash(3, cycle, shellSeed) / 0xffffffff * 2 - 1;
  const y = orbSelectionHash(7, cycle, shellSeed + 17) / 0xffffffff * 2 - 1;
  const z = orbSelectionHash(13, cycle, shellSeed + 31) / 0xffffffff * 2 - 1;
  return normalizeOrbVector([x, y, z]);
}

function drawOrbShell(radius, yaw, pitch, color, glow, timestamp, shellSeed, masterPulse, waveAmplitude) {
  const waveCycleLength = 6400;
  const waveCycle = Math.floor(timestamp / waveCycleLength);
  const waveProgress = (timestamp % waveCycleLength) / waveCycleLength;
  const waveBlend = waveProgress * waveProgress * (3 - 2 * waveProgress);
  const waveFrom = orbWaveDirection(waveCycle, shellSeed);
  const waveTo = orbWaveDirection(waveCycle + 1, shellSeed);
  const waveDirection = normalizeOrbVector(waveFrom.map((value, axis) => (
    value + (waveTo[axis] - value) * waveBlend
  )));
  const projected = orbPentagons.flat().map((point, pointIndex) => {
    const [x, y, z] = rotateOrbPoint(point, yaw, pitch);
    const surfacePosition = point[0] * waveDirection[0]
      + point[1] * waveDirection[1]
      + point[2] * waveDirection[2];
    const tidalWave = Math.sin(surfacePosition * Math.PI * 3 - timestamp * 0.00135 + shellSeed);
    const wavedRadius = radius + tidalWave * waveAmplitude;
    const perspective = 3 / (3 - z * 0.34);
    return { x: 90 + x * wavedRadius * perspective, y: 90 + y * wavedRadius * perspective, z, pointIndex };
  }).sort((a, b) => a.z - b.z);

  const beamCycle = Math.floor(timestamp / 1800);
  const beamProgress = (timestamp % 1800) / 1800;
  const beamEnvelope = Math.sin(beamProgress * Math.PI);
  const selectedPointCount = Math.floor(projected.length * 0.2);
  const selectedPoints = [...projected]
    .sort((a, b) => (
      orbSelectionHash(a.pointIndex, beamCycle, shellSeed)
      - orbSelectionHash(b.pointIndex, beamCycle, shellSeed)
    ))
    .slice(0, selectedPointCount);
  const selectedPointIndexes = new Set(selectedPoints.map(({ pointIndex }) => pointIndex));
  orbContext.save();
  orbContext.lineWidth = 1;
  const synchronizedBeamPulse = beamEnvelope * masterPulse;
  orbContext.strokeStyle = color.replace("ALPHA", (0.05 + synchronizedBeamPulse * 0.16).toFixed(3));
  orbContext.shadowColor = glow;
  orbContext.shadowBlur = 3 + synchronizedBeamPulse;
  orbContext.beginPath();
  selectedPoints.forEach(({ x, y }) => {
    orbContext.moveTo(90, 90);
    orbContext.lineTo(x, y);
  });
  orbContext.stroke();
  orbContext.restore();

  projected.forEach(({ x, y, z, pointIndex }) => {
    const isBeamTarget = selectedPointIndexes.has(pointIndex);
    const pulseIntensity = isBeamTarget ? 0.62 + masterPulse * 0.38 : 0.72;
    const alpha = (0.24 + (z + 1) * 0.32) * pulseIntensity;
    orbContext.fillStyle = color.replace("ALPHA", alpha.toFixed(3));
    orbContext.shadowColor = glow;
    orbContext.shadowBlur = isBeamTarget ? 3 + masterPulse : (z > 0 ? 1.4 : 0.6);
    orbContext.fillRect(x - 0.5, y - 0.5, 1, 1);
  });
}

function drawEnergyOrb(timestamp = 0) {
  const pixelRatio = Math.min(window.devicePixelRatio || 1, 2);
  const targetSize = Math.round(180 * pixelRatio);
  if (energyOrb.width !== targetSize || energyOrb.height !== targetSize) {
    energyOrb.width = targetSize;
    energyOrb.height = targetSize;
  }
  orbContext.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
  orbContext.clearRect(0, 0, 180, 180);
  const time = orbReducedMotion.matches ? 0 : timestamp;
  const pulsePeriod = 2600;
  const pulseProgress = ((time - 2400) % pulsePeriod + pulsePeriod) % pulsePeriod / pulsePeriod;
  const masterPulse = orbReducedMotion.matches ? 0.5 : 0.5 - 0.5 * Math.cos(pulseProgress * Math.PI * 2);
  drawOrbShell(68, -time * 0.000035, -0.18, "rgba(112, 224, 241, ALPHA)", "rgba(91, 211, 232, 0.5)", time, 11, masterPulse, 3.2);
  drawOrbShell(40, time * 0.000052, 0.24, "rgba(255, 199, 74, ALPHA)", "rgba(255, 185, 50, 0.55)", time, 29, masterPulse, 2.2);
  window.requestAnimationFrame(drawEnergyOrb);
}

window.requestAnimationFrame(drawEnergyOrb);
let localChatDrafts = [];
let centerIndex = 2;
let moving = false;
let queuedDirection = 0;
let railCollapsed = false;
let compactLayoutActive = false;
let communicationMode = "write";
let menuNotificationCounts = Object.fromEntries(layers.map((layer) => [layer, 0]));
let submenuNotifications = new Map();

function wrap(index) {
  return (index + layers.length) % layers.length;
}

function updateLocalStatus() {
  const now = new Date();
  localTime.dateTime = now.toISOString();
  localTime.textContent = new Intl.DateTimeFormat("hu-HU", {
    hour: "2-digit",
    minute: "2-digit",
  }).format(now);
  localDate.dateTime = now.toISOString().slice(0, 10);
  localDate.textContent = new Intl.DateTimeFormat("hu-HU", {
    month: "short",
    day: "numeric",
  }).format(now).replace(".", "");
}

const settingsPageLabels = {
  personal: "Személyes",
  security: "Biztonság",
  permissions: "Jogosultságok",
  appearance: "Vizuális téma",
};

function openSettings(page) {
  settingsTitle.textContent = settingsPageLabels[page];
  settingsNav.forEach((item) => item.classList.toggle("is-active", item.dataset.page === page));
  settingsWindow.hidden = false;
  settingsClose.focus();
}

function closeSettings() {
  settingsWindow.hidden = true;
}

function applyCassetteShape(element) {
  const width = element.offsetWidth;
  const height = element.offsetHeight;
  const slope = 35;
  const radius = 6;
  const edgeOffset = 0.85;
  const path = [
    `M 0 ${slope + radius}`,
    `Q 0 ${slope} ${radius} ${slope - edgeOffset}`,
    `L ${width - radius} ${edgeOffset}`,
    `Q ${width} 0 ${width} ${radius}`,
    `L ${width} ${height - slope - radius}`,
    `Q ${width} ${height - slope} ${width - radius} ${height - slope + edgeOffset}`,
    `L ${radius} ${height - edgeOffset}`,
    `Q 0 ${height} 0 ${height - radius}`,
    "Z",
  ].join(" ");

  element.style.clipPath = `path("${path}")`;
}

function updateInspectorCassetteShape() {
  if (!inspector.classList.contains("is-collapsed")) inspector.style.removeProperty("clip-path");
  else applyCassetteShape(inspector);
  submenuCassetteItems.forEach(applyCassetteShape);
}

function setInspectorCollapsed(collapsed) {
  inspector.classList.toggle("is-collapsed", collapsed);
  submenuCassettes.classList.toggle("is-inspector-collapsed", collapsed);
  submenuWindowStage.classList.toggle("is-inspector-collapsed", collapsed);
  updateInspectorCassetteShape();
  updateGridCenterGlowGeometry();
  inspectorCollapse.setAttribute("aria-expanded", String(!collapsed));
  inspectorTab.setAttribute("aria-expanded", String(!collapsed));
  inspector.setAttribute("aria-label", collapsed ? "Összecsukott állapotsáv" : "Állapot és felhasználói beállítások");
  window.setTimeout(() => {
    updateInspectorCassetteShape();
    updateGridCenterGlowGeometry();
    (collapsed ? inspectorTab : inspectorCollapse).focus();
  }, 790);
}

function deferLayoutUntilEnergyReturn(commitLayoutChange) {
  if (layoutTransitionPending) return;
  const energySequenceVisible = !gridCenterGlow.hidden
    || gridLightBeam.classList.contains("is-visible")
    || energyAxisRay.classList.contains("is-visible")
    || energyAxisMarker.classList.contains("is-visible")
    || energyOrb.classList.contains("is-visible");
  if (!energySequenceVisible) {
    commitLayoutChange();
    return;
  }

  layoutTransitionPending = true;
  activeGlowCellKey = "";
  window.clearTimeout(glowAnimationTimer);
  gridCenterGlow.classList.remove("is-appearing", "is-disappearing");
  gridCenterGlow.classList.add("is-sequence-disappearing");
  gridLightBeam.classList.remove("is-appearing");
  gridLightBeam.classList.add("is-disappearing");
  energyOrb.classList.remove("is-birthing");
  energyOrb.classList.add("is-departing");
  energyAxisMarker.classList.remove("is-arriving");
  energyAxisMarker.classList.add("is-departing");
  energyAxisRay.classList.remove("is-appearing");
  energyAxisRay.classList.add("is-disappearing");

  glowAnimationTimer = window.setTimeout(() => {
    gridCenterGlow.classList.remove("is-sequence-disappearing");
    gridLightBeam.classList.remove("is-visible", "is-disappearing");
    energyOrb.classList.remove("is-visible", "is-departing");
    energyAxisMarker.classList.remove("is-visible", "is-departing");
    energyAxisRay.classList.remove("is-visible", "is-disappearing");
    commitLayoutChange();
    layoutTransitionPending = false;
    window.requestAnimationFrame(updateGridCenterGlowGeometry);
  }, 2920);
}

const hungarianStates = {
  active: "Aktív",
  authorized_adult: "Engedélyezett felnőtt",
  available: "Elérhető",
  blocked: "Blokkolt",
  configured: "Beállítva",
  degraded: "Korlátozott",
  error: "Hiba",
  live: "Élő",
  low: "Alacsony",
  high: "Magas",
  minor: "Kiskorú",
  none: "Nincs",
  not_configured: "Nincs beállítva",
  not_implemented: "Nincs megvalósítva",
  observed: "Megfigyelve",
  planned: "Tervezett",
  preview: "Előnézet",
  ready: "Készen áll",
  restricted: "Korlátozott",
  owner: "Tulajdonos",
  owner_unconfigured: "Nincs tulajdonos beállítva",
  unbound: "Nincs összekapcsolva",
  unverified: "Nem ellenőrzött",
  session_unverified: "A munkamenet nem ellenőrzött",
  principal_mismatch: "A helyi felhasználó nem egyezik",
  platform_unavailable: "A platform nem érhető el",
  invalid: "Érvénytelen",
  unavailable: "Nem érhető el",
  unknown: "Ismeretlen",
  vision: "Vízió",
};

function stateLabel(value, fallback = "Nincs adat") {
  if (typeof value !== "string" || !value.trim()) return fallback;
  return hungarianStates[value] || "Ismeretlen";
}

function setText(selector, value, fallback = "—") {
  const element = document.querySelector(selector);
  if (element) element.textContent = value ?? fallback;
}

function setDot(name, state) {
  const dot = document.querySelector(`[data-status-dot="${name}"]`);
  if (!dot) return;
  const normalized = String(state || "unknown");
  const className = ["live", "ready", "active", "available", "configured", "observed"].includes(normalized)
    ? "is-live"
    : ["restricted", "planned", "preview", "vision", "degraded"].includes(normalized)
      ? "is-warning"
      : normalized === "error" || normalized === "blocked"
        ? "is-error"
        : "is-unknown";
  dot.className = `status-dot ${className}`;
}

function domainMap(snapshot) {
  return Object.fromEntries((snapshot.domains || []).map((domain) => [domain.id, domain]));
}

function formatObservedAt(value) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "—";
  return new Intl.DateTimeFormat("hu-HU", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  }).format(date);
}

function formatMetric(metric) {
  if (!metric || metric.status !== "observed" || metric.value === null || metric.value === undefined) return "Nincs adat";
  const value = new Intl.NumberFormat("hu-HU", { maximumFractionDigits: 1 }).format(metric.value);
  const units = { percent: "%", celsius: "°C", count: "" };
  return `${value}${units[metric.unit] ?? ` ${metric.unit}`}`;
}

function escapeDashboardText(value) {
  return String(value ?? "—").replace(/[&<>"']/g, (character) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[character]);
}

function overviewWindowState(snapshot) {
  if (latestDashboardLoadState === "error") return "error";
  if (!snapshot) return "loading";
  if (!Array.isArray(snapshot.domains) || snapshot.domains.length === 0) return "empty";
  const domains = domainMap(snapshot);
  const security = domains.security || {};
  const sessionState = security.details?.session_state || snapshot.overview?.session_state;
  if (security.origin === "restricted" || sessionState === "restricted") return "restricted";
  return snapshot.overview?.origin === "live" ? "live" : "planned";
}

function overviewCount(domain, key, fallback = 0) {
  const value = Number(domain?.details?.[key]);
  return Number.isFinite(value) ? value : fallback;
}

function renderOverviewWindowBody() {
  const snapshot = latestDashboardSnapshot;
  const state = overviewWindowState(snapshot);
  const stateContract = dashboardWindowStates[state];
  const domains = snapshot ? domainMap(snapshot) : {};
  const system = domains.system || {};
  const security = domains.security || {};
  const tasks = domains.tasks || {};
  const proposals = domains.proposals || {};
  const foundation = domains.foundation_knowledge || {};
  const activity = domains.activity || {};
  const taskCount = overviewCount(tasks, "total");
  const approvalCount = overviewCount(proposals, "pending_count", Number(snapshot?.overview?.pending_decision_count || 0));
  const source = snapshot ? "Core · dashboard_snapshot.v1" : "Core read model";
  const updated = snapshot ? formatObservedAt(snapshot.generated_at) : "—";
  const lastEvidence = activity.details?.last_decision || activity.details?.last_execution || activity.details?.last_platform_event;
  const evidenceLabel = lastEvidence
    ? (lastEvidence.label || lastEvidence.summary || lastEvidence.id || "Legutóbbi auditbejegyzés")
    : "Nincs elérhető auditbizonyíték";
  const technicalState = state === "live" ? stateLabel(system.status) : stateContract.label;
  const personalAcceptance = "Nincs rögzített személyes elfogadás";

  return `<div class="submenu-window-body overview-window-body" data-dashboard-window-state="${state}">
    <section class="overview-status-strip" aria-label="Ablakállapot">
      <span class="overview-state-badge" data-window-state="${state}">${stateContract.label}</span>
      <p>${stateContract.message}</p>
      <dl><div><dt>Forrás</dt><dd>${source}</dd></div><div><dt>Frissítve</dt><dd>${updated}</dd></div></dl>
    </section>
    <section class="overview-summary" aria-label="Összefoglaló">
      <article><span>Központi mag</span><strong>${escapeDashboardText(stateLabel(system.status, stateContract.label))}</strong></article>
      <article><span>Biztonság</span><strong>${escapeDashboardText(stateLabel(security.status, "Nincs adat"))}</strong></article>
      <article><span>Aktív feladatok</span><strong>${taskCount}</strong></article>
      <article><span>Függő jóváhagyások</span><strong>${approvalCount}</strong></article>
    </section>
    <div class="overview-contract-grid">
      <section class="overview-contract-panel overview-list-panel">
        <header><span>01</span><h3>Lista</h3></header>
        <button type="button" class="is-selected"><span>Központi mag</span><strong>${escapeDashboardText(stateLabel(system.status, stateContract.label))}</strong></button>
        <button type="button"><span>Alaptudás</span><strong>${escapeDashboardText(stateLabel(foundation.status))}</strong></button>
        <button type="button"><span>Feladatok</span><strong>${taskCount}</strong></button>
        <button type="button"><span>Jóváhagyások</span><strong>${approvalCount}</strong></button>
      </section>
      <section class="overview-contract-panel overview-detail-panel">
        <header><span>02</span><h3>Részlet</h3></header>
        <dl>
          <div><dt>Technikai készültség</dt><dd>${escapeDashboardText(technicalState)}</dd></div>
          <div><dt>Személyes elfogadás</dt><dd>${personalAcceptance}</dd></div>
          <div><dt>Adateredet</dt><dd>${escapeDashboardText(system.source || "Nincs adat")}</dd></div>
          <div><dt>Megvalósítás</dt><dd>${state === "live" ? "Bekötve" : stateContract.label}</dd></div>
        </dl>
      </section>
      <section class="overview-contract-panel overview-evidence-panel">
        <header><span>03</span><h3>Bizonyíték</h3></header>
        <p>${escapeDashboardText(evidenceLabel)}</p>
        <small>Az audit- és evidence-részletek csak a Core által közölt adatokból jelennek meg.</small>
      </section>
      <section class="overview-contract-panel overview-action-panel">
        <header><span>04</span><h3>Művelet</h3></header>
        <p>Módosító művelet kizárólag külön Core-intenten és szükség esetén jóváhagyáson keresztül indulhat.</p>
        <button type="button" disabled aria-disabled="true">Intent még nincs bekötve</button>
      </section>
    </div>
  </div>`;
}

function applyDashboardSnapshot(snapshot) {
  if (!snapshot || snapshot.schema !== "dashboard_snapshot.v1") {
    latestDashboardLoadState = "error";
    if (openSubmenuWindows.includes("overview")) renderSubmenuWindows();
    return false;
  }
  latestDashboardSnapshot = snapshot;
  latestDashboardLoadState = "ready";
  const domains = domainMap(snapshot);
  const overview = snapshot.overview || {};
  const system = domains.system || {};
  const security = domains.security || {};
  const owner = domains.owner_session || {};
  const monitors = domains.monitors || {};
  const ownerDetails = owner.details || {};
  const securityDetails = security.details || {};
  const monitorDetails = monitors.details || {};
  const metrics = Object.fromEntries((monitorDetails.metrics || []).map((metric) => [metric.metric_id, metric]));

  setText("[data-core-state]", stateLabel(overview.core_state || system.status));
  setText("[data-security-state]", stateLabel(security.status));
  setText("[data-session-state]", stateLabel(securityDetails.session_state || overview.session_state));
  setText("[data-local-authentication]", stateLabel(securityDetails.local_authentication));
  setText("[data-authentication-assurance]", stateLabel(securityDetails.assurance));
  setText("[data-pending-decisions]", Number.isFinite(overview.pending_decision_count) ? String(overview.pending_decision_count) : "—");
  setText("[data-platform-id]", monitorDetails.platform_id ? String(monitorDetails.platform_id) : "—");
  setText("[data-snapshot-origin]", stateLabel(overview.origin));
  setText("[data-snapshot-time]", formatObservedAt(snapshot.generated_at));

  const displayName = ownerDetails.configured === true ? ownerDetails.display_name : null;
  setText("[data-owner-name]", displayName || "Nincs beállítva");
  setText("[data-owner-initial]", displayName ? displayName.trim().charAt(0).toLocaleUpperCase("hu-HU") : "—");
  setText("[data-owner-role]", ownerDetails.configured === true ? stateLabel(ownerDetails.role) : "Személyes beállítások");
  setText("[data-recovery-plan]", stateLabel(ownerDetails.recovery_plan));

  document.querySelectorAll("[data-monitor]").forEach((element) => {
    element.textContent = formatMetric(metrics[element.dataset.monitor]);
  });

  setDot("core", overview.core_state || system.status);
  setDot("security", security.origin === "restricted" ? "restricted" : security.status);
  inspectorSource.textContent = `Központi mag · ${stateLabel(overview.origin)}`;
  if (openSubmenuWindows.includes("overview")) renderSubmenuWindows();
  return true;
}

async function refreshDashboardSnapshot() {
  if (dashboardSnapshotRequestPending) return false;
  dashboardSnapshotRequestPending = true;
  if (!latestDashboardSnapshot) {
    latestDashboardLoadState = "loading";
    if (openSubmenuWindows.includes("overview")) renderSubmenuWindows();
  }
  try {
    const response = await fetch(dashboardSnapshotEndpoint, {
      method: "GET",
      headers: { Accept: "application/json" },
      cache: "no-store",
      credentials: "same-origin",
    });
    const payload = await response.json();
    if (!response.ok || !payload?.dashboard) throw new Error(payload?.reason || "A Dashboard állapota nem érhető el.");
    const applied = applyDashboardSnapshot(payload.dashboard);
    if (!applied) throw new Error("A Core ismeretlen Dashboard-sémát adott vissza.");
    window.dispatchEvent(new CustomEvent("all-is-one:dashboard-snapshot-ready", {
      detail: { generatedAt: payload.dashboard.generated_at },
    }));
    return true;
  } catch (error) {
    latestDashboardLoadState = "error";
    if (openSubmenuWindows.includes("overview")) renderSubmenuWindows();
    window.dispatchEvent(new CustomEvent("all-is-one:dashboard-snapshot-error", {
      detail: { message: error instanceof Error ? error.message : "A Dashboard állapota nem érhető el." },
    }));
    return false;
  } finally {
    dashboardSnapshotRequestPending = false;
  }
}

function applyCapabilityReadiness(readiness) {
  if (!readiness || readiness.schema !== "operational_capability_readiness.v1") return false;
  const available = Number(readiness.counts?.available || 0);
  const attention = (readiness.items || []).length - available;
  setText("[data-readiness-summary]", attention > 0 ? `${available} elérhető · ${attention} figyelmet kér` : `${available} elérhető`);
  setDot("permissions", attention > 0 ? "restricted" : "available");
  return true;
}

function applyInstallationSettings(settings) {
  const theme = settings?.appearance?.theme_label;
  if (typeof theme === "string" && theme.trim()) setText("[data-installation-theme]", theme);
}

function applyMenuNotifications(payload) {
  if (!payload || payload.schema !== "dashboard_menu_notifications.v1" || !Array.isArray(payload.items)) return false;

  const nextCounts = Object.fromEntries(layers.map((layer) => [layer, 0]));
  const nextSubmenuNotifications = new Map();
  payload.items.forEach((item) => {
    if (!item || !layers.includes(item.layer) || typeof item.submenu !== "string") return;
    const count = Math.max(0, Math.floor(Number(item.count) || 0));
    if (count === 0) return;
    nextCounts[item.layer] += count;
    nextSubmenuNotifications.set(item.submenu, {
      count,
      reasons: Array.isArray(item.reasons) ? item.reasons.filter((reason) => typeof reason === "string") : [],
    });
  });

  menuNotificationCounts = nextCounts;
  submenuNotifications = nextSubmenuNotifications;
  render();
  return true;
}

function getSubmenuNotifications(submenu) {
  return submenuNotifications.get(submenu) || { count: 0, reasons: [] };
}

window.allIsOneDashboard = Object.freeze({
  applySnapshot: applyDashboardSnapshot,
  refreshSnapshot: refreshDashboardSnapshot,
  applyReadiness: applyCapabilityReadiness,
  applyInstallationSettings,
  applyMenuNotifications,
  getSubmenuNotifications,
});

window.addEventListener("all-is-one:dashboard-snapshot", (event) => applyDashboardSnapshot(event.detail));
window.addEventListener("all-is-one:capability-readiness", (event) => applyCapabilityReadiness(event.detail));
window.addEventListener("all-is-one:installation-settings", (event) => applyInstallationSettings(event.detail));
window.addEventListener("all-is-one:menu-notifications", (event) => applyMenuNotifications(event.detail));

function createCassetteLabel(text) {
  const label = document.createElement("span");
  label.className = "submenu-cassette-label";
  label.setAttribute("aria-hidden", "true");
  label.replaceChildren(...Array.from(text, (character) => {
    const letter = document.createElement("span");
    if (character === " ") letter.className = "is-space";
    else letter.textContent = character;
    return letter;
  }));
  return label;
}

function renderSubmenuCassettes(layer) {
  const entries = [...(submenuCatalog[layer] || [])]
    .sort((left, right) => Array.from(left[1]).length - Array.from(right[1]).length);
  const fragment = document.createDocumentFragment();

  entries.forEach(([id, text], index) => {
    const cassette = document.createElement("button");
    cassette.className = "submenu-cassette";
    cassette.type = "button";
    cassette.dataset.submenu = id;
    cassette.style.setProperty("--cassette-index", String(index + 1));
    cassette.setAttribute("aria-label", text);
    cassette.append(createCassetteLabel(text));
    fragment.append(cassette);
  });

  submenuCassettes.setAttribute("aria-label", `${layerLabels[layer]} almenüi`);
  const cassetteStep = Number.parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--cassette-step")) || 38;
  submenuWindowStage.style.setProperty("--submenu-cassette-span", `${entries.length * cassetteStep}px`);
  submenuCassettes.replaceChildren(fragment);
  submenuCassetteItems = [...submenuCassettes.querySelectorAll(".submenu-cassette")];
  requestAnimationFrame(updateInspectorCassetteShape);
}

function findSubmenu(submenuId) {
  for (const layer of layers) {
    const entry = (submenuCatalog[layer] || []).find(([id]) => id === submenuId);
    if (entry) return { layer, id: entry[0], label: entry[1] };
  }
  return null;
}

function renderSubmenuWindows() {
  compactChat.hidden = openSubmenuWindows.includes("conversation");
  const fragment = document.createDocumentFragment();
  const visibleWindows = openSubmenuWindows.slice(-5);
  gridCenterGlow.hidden = visibleWindows.length > 0 && !openSubmenuWindows.includes("conversation");
  visibleWindows.forEach((submenuId, index) => {
    const submenu = findSubmenu(submenuId);
    if (!submenu) return;
    const depth = visibleWindows.length - 1 - index;
    const windowElement = document.createElement("article");
    windowElement.className = `submenu-window${depth === 0 ? " is-active" : ""}`;
    windowElement.dataset.submenuWindow = submenu.id;
    windowElement.style.setProperty("--stack-depth", String(depth));
    windowElement.style.zIndex = String(index + 1);
    windowElement.setAttribute("aria-label", `${submenu.label} ablak`);
    const heading = submenu.id === "conversation"
      ? `<div class="compact-chat-modes expanded-chat-modes" role="group" aria-label="Kommunikációs mód">
          <button class="compact-chat-mode${communicationMode === "write" ? " is-active" : ""}" type="button" data-communication-mode="write" aria-label="Írás" aria-pressed="${communicationMode === "write"}" title="Írás">
            <svg aria-hidden="true" viewBox="0 0 24 24"><path d="m5 19 3.7-.8L19 7.9 16.1 5 5.8 15.3 5 19Zm9.9-12.8 2.9 2.9M5.8 15.3l2.9 2.9" /></svg>
          </button>
          <button class="compact-chat-mode${communicationMode === "dictate" ? " is-active" : ""}" type="button" data-communication-mode="dictate" aria-label="Diktálás" aria-pressed="${communicationMode === "dictate"}" title="Diktálás">
            <svg aria-hidden="true" viewBox="0 0 24 24"><rect x="8.5" y="3" width="7" height="12" rx="3.5"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3m-3 0h6" /></svg>
          </button>
          <button class="compact-chat-mode${communicationMode === "conversation" ? " is-active" : ""}" type="button" data-communication-mode="conversation" aria-label="Beszéd" aria-pressed="${communicationMode === "conversation"}" title="Beszéd">
            <svg aria-hidden="true" viewBox="0 0 30 24"><circle cx="7" cy="8" r="3"/><path d="M2.5 20c.5-4 2-6 4.5-6s4 2 4.5 6M23 5a3 3 0 1 1 0 6m4.5 9c-.5-4-2-6-4.5-6s-4 2-4.5 6M13.5 8.5c1 1 1 2 0 3m3-5c2.2 2.2 2.2 5.8 0 8" /></svg>
          </button>
        </div>`
      : `<div class="submenu-window-heading">
          <small>${layerLabels[submenu.layer]} /</small>
          <h2>${submenu.label}</h2>
        </div>`;
    const body = submenu.id === "conversation"
      ? `<div class="submenu-window-body expanded-chat-body">
          <div class="expanded-chat-transcript" aria-live="polite">
            <p>Nincs aktív beszélgetés.</p>
          </div>
          <form class="expanded-chat-composer">
            <textarea rows="3" aria-label="Üzenet Alíznak" placeholder="Írj…"></textarea>
            <button type="submit" aria-label="Üzenet előkészítése">›</button>
          </form>
        </div>`
      : submenu.id === "overview"
        ? renderOverviewWindowBody()
        : `<div class="submenu-window-body">
          <div class="submenu-window-empty">
            <strong>Bekötés előkészítve</strong>
            <p>A tartalom a megfelelő Core-szerződés csatlakoztatása után jelenik meg.</p>
          </div>
        </div>`;
    windowElement.innerHTML = `
      <header class="submenu-window-header">
        ${heading}
        <button class="submenu-window-close" type="button" data-close-submenu="${submenu.id}" aria-label="${submenu.label} bezárása">×</button>
      </header>
      ${body}`;
    fragment.append(windowElement);
  });
  submenuWindowStage.replaceChildren(fragment);
  const expandedInput = submenuWindowStage.querySelector(".expanded-chat-composer textarea");
  if (expandedInput) {
    expandedInput.value = compactChatInput.value;
    resizeChatInput(expandedInput, 150);
  }
  renderLocalChatDrafts();
  updateGridCenterGlowGeometry();
}

function rotateSubmenuWindows(direction) {
  if (openSubmenuWindows.length < 2 || submenuWindowScrollLocked) return;
  submenuWindowScrollLocked = true;
  if (direction > 0) openSubmenuWindows.unshift(openSubmenuWindows.pop());
  else openSubmenuWindows.push(openSubmenuWindows.shift());
  renderSubmenuWindows();
  window.setTimeout(() => { submenuWindowScrollLocked = false; }, 420);
}

function openSubmenuWindow(submenuId) {
  if (!findSubmenu(submenuId)) return;
  openSubmenuWindows = openSubmenuWindows.filter((id) => id !== submenuId);
  openSubmenuWindows.push(submenuId);
  renderSubmenuWindows();
}

function closeSubmenuWindow(submenuId) {
  openSubmenuWindows = openSubmenuWindows.filter((id) => id !== submenuId);
  renderSubmenuWindows();
}

function bringSubmenuWindowToFront(submenuId) {
  if (openSubmenuWindows.at(-1) === submenuId) return;
  openSubmenuWindow(submenuId);
}

function setCommunicationMode(mode) {
  if (!['write', 'dictate', 'conversation'].includes(mode)) return;
  communicationMode = mode;
  document.querySelectorAll("[data-communication-mode]").forEach((button) => {
    const active = button.dataset.communicationMode === mode;
    button.classList.toggle("is-active", active);
    button.setAttribute("aria-pressed", String(active));
  });
  window.dispatchEvent(new CustomEvent("all-is-one:communication-mode-preview", { detail: { mode } }));
}

function resizeChatInput(input, maxHeight) {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, maxHeight)}px`;
}

function updateGridCenterGlowGeometry() {
  const width = surfaceGrid.offsetWidth;
  const height = surfaceGrid.offsetHeight;
  const rootStyle = window.getComputedStyle(document.documentElement);
  const rowGap = Number.parseFloat(rootStyle.getPropertyValue("--grid-row-gap"));
  const diagonalGap = Number.parseFloat(rootStyle.getPropertyValue("--grid-diagonal-gap"));
  const angle = 35 * Math.PI / 180;
  const sin = Math.sin(angle);
  const cos = Math.cos(angle);
  const gridStyle = window.getComputedStyle(surfaceGrid);
  const [originX, originY] = gridStyle.transformOrigin.split(" ").map(Number.parseFloat);
  const inverseTransform = new DOMMatrix(gridStyle.transform).inverse();
  const gridTransform = new DOMMatrix(gridStyle.transform);
  const toGridPoint = (screenX, screenY) => {
    const localPoint = new DOMPoint(
      screenX - surfaceGrid.offsetLeft - originX,
      screenY - surfaceGrid.offsetTop - originY,
    ).matrixTransform(inverseTransform);
    return [localPoint.x + originX, localPoint.y + originY];
  };
  const toScreen = ([x, y]) => {
    const point = new DOMPoint(x - originX, y - originY).matrixTransform(gridTransform);
    return [point.x + surfaceGrid.offsetLeft + originX, point.y + surfaceGrid.offsetTop + originY];
  };
  const workspaceRect = submenuWindowStage.getBoundingClientRect();
  const visibleGridBandCenterY = window.innerHeight * 5 / 6;
  const conversationOpen = openSubmenuWindows.includes("conversation");
  const collapsedState = !conversationOpen && inspector.classList.contains("is-collapsed");
  const collapsedPackLeft = submenuCassetteItems.length
    ? Math.min(...submenuCassetteItems.map((item) => item.getBoundingClientRect().left))
    : workspaceRect.right;
  const workspaceRight = collapsedState ? collapsedPackLeft : workspaceRect.right;
  const workspaceCenterX = (workspaceRect.left + workspaceRight) / 2;
  let [targetX, targetY] = toGridPoint(workspaceCenterX, visibleGridBandCenterY);
  if (conversationOpen) {
    [targetX, targetY] = toGridPoint(
      196,
      window.innerHeight - 50,
    );
  }

  let rowNumber = conversationOpen
    ? Math.floor((height - targetY) / rowGap)
    : Math.round((height - targetY) / rowGap - 0.5);

  const gradientLength = width * sin + height * cos;
  const targetProjection = (targetX - width / 2) * sin - (targetY - height / 2) * cos;
  let diagonalNumber = conversationOpen
    ? Math.floor((targetProjection + gradientLength / 2) / diagonalGap) - 1
    : Math.round((targetProjection + gradientLength / 2) / diagonalGap - 0.5);
  const intersectionX = (projection, y) => width / 2 + (projection + (y - height / 2) * cos) / sin;
  const getCellVertices = (row, diagonal) => {
    const bottom = height - row * rowGap;
    const top = bottom - rowGap;
    const leftProjection = -gradientLength / 2 + diagonal * diagonalGap;
    const rightProjection = leftProjection + diagonalGap;
    return [
      [intersectionX(leftProjection, top), top],
      [intersectionX(rightProjection, top), top],
      [intersectionX(rightProjection, bottom), bottom],
      [intersectionX(leftProjection, bottom), bottom],
    ];
  };

  if (!conversationOpen) {
    let closestDistance = Number.POSITIVE_INFINITY;
    for (let row = rowNumber - 3; row <= rowNumber + 3; row += 1) {
      for (let diagonal = diagonalNumber - 3; diagonal <= diagonalNumber + 3; diagonal += 1) {
        const screenVertices = getCellVertices(row, diagonal).map(toScreen);
        const centerX = screenVertices.reduce((sum, [x]) => sum + x, 0) / 4;
        const centerY = screenVertices.reduce((sum, [, y]) => sum + y, 0) / 4;
        const distance = (centerX - workspaceCenterX) ** 2 + (centerY - visibleGridBandCenterY) ** 2;
        if (distance < closestDistance) {
          closestDistance = distance;
          rowNumber = row;
          diagonalNumber = diagonal;
        }
      }
    }
  }

  const vertices = getCellVertices(rowNumber, diagonalNumber);
  const minX = Math.min(...vertices.map(([x]) => x));
  const maxX = Math.max(...vertices.map(([x]) => x));
  const minY = Math.min(...vertices.map(([, y]) => y));
  const maxY = Math.max(...vertices.map(([, y]) => y));
  const cellWidth = maxX - minX;
  const cellHeight = maxY - minY;
  const polygon = vertices
    .map(([x, y]) => `${(x - minX) / cellWidth * 100}% ${(y - minY) / cellHeight * 100}%`)
    .join(", ");

  gridCenterGlow.style.left = `${minX}px`;
  gridCenterGlow.style.top = `${minY}px`;
  gridCenterGlow.style.width = `${cellWidth}px`;
  gridCenterGlow.style.height = `${cellHeight}px`;
  gridCenterGlow.style.clipPath = `polygon(${polygon})`;
  gridCenterGlow.style.transform = "none";
  const glowState = collapsedState ? "collapsed" : conversationOpen ? "conversation" : "open";
  gridCenterGlow.dataset.glowState = glowState;

  const beamVisible = !gridCenterGlow.hidden;
  const glowCellKey = `${rowNumber}:${diagonalNumber}:${glowState}`;
  const glowCellChanged = beamVisible && glowCellKey !== activeGlowCellKey;
  if (glowCellChanged) {
    energyAxisRay.classList.remove("is-visible", "is-appearing", "is-disappearing");
    energyOrb.classList.remove("is-visible", "is-birthing", "is-departing");
    energyAxisMarker.classList.remove("is-visible", "is-arriving", "is-departing");
    activeGlowCellKey = glowCellKey;
    window.clearTimeout(glowAnimationTimer);
    gridCenterGlow.classList.remove("is-appearing", "is-disappearing");
    gridLightBeam.classList.remove("is-appearing", "is-disappearing");
    gridLightBeam.classList.add("is-visible");
    void gridCenterGlow.offsetWidth;
    gridCenterGlow.classList.add("is-appearing");
    gridLightBeam.classList.add("is-appearing");
    glowAnimationTimer = window.setTimeout(() => {
      gridCenterGlow.classList.remove("is-appearing");
      gridLightBeam.classList.remove("is-appearing");
    }, 1660);
  } else if (!beamVisible && activeGlowCellKey) {
    activeGlowCellKey = "";
    window.clearTimeout(glowAnimationTimer);
    gridCenterGlow.classList.remove("is-appearing");
    gridLightBeam.classList.remove("is-appearing", "is-visible");
    gridCenterGlow.classList.add("is-disappearing");
    gridLightBeam.classList.add("is-disappearing");
    energyOrb.classList.remove("is-birthing");
    energyOrb.classList.add("is-departing");
    energyAxisMarker.classList.remove("is-arriving");
    energyAxisMarker.classList.add("is-departing");
    energyAxisRay.classList.remove("is-appearing");
    energyAxisRay.classList.add("is-disappearing");
    glowAnimationTimer = window.setTimeout(() => {
      gridCenterGlow.classList.remove("is-disappearing");
      gridLightBeam.classList.remove("is-disappearing");
      energyOrb.classList.remove("is-visible", "is-departing");
      energyAxisMarker.classList.remove("is-visible", "is-departing");
      energyAxisRay.classList.remove("is-visible", "is-disappearing");
    }, 2920);
  } else {
    gridLightBeam.classList.toggle("is-visible", beamVisible);
  }
  if (beamVisible) {
    const screenVertices = vertices.map(toScreen);
    const center = screenVertices
      .reduce(([sumX, sumY], [x, y]) => [sumX + x, sumY + y], [0, 0])
      .map((sum) => sum / 4);
    const workspaceCenterY = conversationOpen
      ? (rail.getBoundingClientRect().bottom + center[1]) / 2
      : workspaceRect.top + workspaceRect.height / 2;
    const cellInteriorY = Math.max(...screenVertices.map(([, y]) => y)) - 5;
    energyAxisRay.style.left = `${center[0]}px`;
    energyAxisRay.style.top = `${workspaceCenterY}px`;
    energyAxisRay.style.height = `${Math.max(0, cellInteriorY - workspaceCenterY)}px`;
    energyAxisRay.classList.add("is-visible");
    energyOrb.style.left = `${center[0]}px`;
    energyOrb.style.top = `${workspaceCenterY}px`;
    energyOrb.classList.remove("is-departing");
    energyOrb.classList.add("is-visible");
    energyAxisMarker.style.left = `${center[0]}px`;
    energyAxisMarker.style.top = `${workspaceCenterY}px`;
    energyAxisMarker.classList.remove("is-departing");
    energyAxisMarker.classList.add("is-visible");
    if (glowCellChanged) {
      energyAxisRay.classList.remove("is-appearing");
      energyAxisMarker.classList.remove("is-arriving");
      energyOrb.classList.remove("is-birthing");
      void energyAxisRay.offsetHeight;
      energyAxisRay.classList.add("is-appearing");
      energyAxisMarker.classList.add("is-arriving");
      energyOrb.classList.add("is-birthing");
    }
    const compactBeam = conversationOpen;
    const beamHeight = compactBeam
      ? Math.min(138, Math.max(108, Math.min(...screenVertices.map(([, y]) => y)) - 520))
      : Math.max(210, Math.min(...screenVertices.map(([, y]) => y)) - 112);
    const horizontalOpening = compactBeam ? 1.3 : 1.72;
    const depthOpening = compactBeam ? 1.1 : 1.28;
    const topVertices = screenVertices.map(([x, y]) => [
      center[0] + (x - center[0]) * horizontalOpening,
      center[1] + (y - center[1]) * depthOpening - beamHeight,
    ]);
    const allPoints = [...screenVertices, ...topVertices];
    const beamLeft = Math.min(...allPoints.map(([x]) => x));
    const beamTop = Math.min(...allPoints.map(([, y]) => y));
    const beamRight = Math.max(...allPoints.map(([x]) => x));
    const beamBottom = Math.max(...allPoints.map(([, y]) => y));
    gridLightBeam.style.left = `${beamLeft}px`;
    gridLightBeam.style.top = `${beamTop}px`;
    gridLightBeam.style.width = `${beamRight - beamLeft}px`;
    gridLightBeam.style.height = `${beamBottom - beamTop}px`;
    gridLightBeam.setAttribute("viewBox", `0 0 ${beamRight - beamLeft} ${beamBottom - beamTop}`);
    gridLightBeamShapes.forEach((shape, index) => {
      const next = (index + 1) % 4;
      const face = [topVertices[index], topVertices[next], screenVertices[next], screenVertices[index]];
      shape.setAttribute("points", face.map(([x, y]) => `${x - beamLeft},${y - beamTop}`).join(" "));
    });
  } else {
    const energyIsDeparting = gridCenterGlow.classList.contains("is-disappearing");
    if (!energyIsDeparting) {
      energyAxisRay.classList.remove("is-visible", "is-appearing", "is-disappearing");
      energyOrb.classList.remove("is-visible", "is-birthing", "is-departing");
      energyAxisMarker.classList.remove("is-visible", "is-arriving", "is-departing");
    }
  }
}

function renderLocalChatDrafts() {
  const transcripts = document.querySelectorAll(".compact-chat-transcript, .expanded-chat-transcript");
  transcripts.forEach((transcript) => {
    if (localChatDrafts.length === 0) {
      const empty = document.createElement("p");
      empty.textContent = "Nincs aktív beszélgetés.";
      transcript.replaceChildren(empty);
      return;
    }
    const entries = localChatDrafts.map((text) => {
      const entry = document.createElement("article");
      entry.className = "chat-local-entry";
      const author = document.createElement("strong");
      author.textContent = "Te";
      const message = document.createElement("p");
      message.textContent = text;
      const state = document.createElement("small");
      state.textContent = "Küldésre vár";
      entry.append(author, message, state);
      return entry;
    });
    transcript.replaceChildren(...entries);
    transcript.scrollTop = transcript.scrollHeight;
  });
}

function prepareLocalChatDraft(text) {
  localChatDrafts = [...localChatDrafts, text].slice(-100);
  compactChatInput.value = "";
  resizeChatInput(compactChatInput, 90);
  const expandedInput = submenuWindowStage.querySelector(".expanded-chat-composer textarea");
  if (expandedInput) {
    expandedInput.value = "";
    resizeChatInput(expandedInput, 150);
  }
  renderLocalChatDrafts();
  window.dispatchEvent(new CustomEvent("all-is-one:compact-chat-draft", { detail: { text } }));
}

function render() {
  renderSubmenuCassettes(layers[centerIndex]);

  points.forEach((point) => {
    const slot = Number(point.dataset.slot);
    const layerIndex = wrap(centerIndex + slot - 2);
    const active = slot === 2;
    const notificationCount = menuNotificationCounts[layers[layerIndex]] || 0;
    const notificationMarkup = notificationCount > 0
      ? `<span class="rail-notification" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 18h10a4 4 0 0 0 .8-7.92A6 6 0 0 0 6.3 8.6 4.7 4.7 0 0 0 7 18Z" /></svg><span>${notificationCount}</span></span>`
      : "";
    point.dataset.layer = layers[layerIndex];
    point.innerHTML = `<span class="rail-icon">${layerIcons[layers[layerIndex]]}</span><span class="rail-label"><strong>${layerLabels[layers[layerIndex]]}</strong>${notificationMarkup}</span><span class="rail-collapse-cue" aria-hidden="true"></span><span class="rail-hit-area" aria-hidden="true"></span>`;
    point.setAttribute("aria-label", active
      ? `Főmenü ${railCollapsed ? "megnyitása" : "becsukása"}; ${layerLabels[layers[layerIndex]]} aktív${notificationCount > 0 ? `; ${notificationCount} értesítés` : ""}`
      : `${layerLabels[layers[layerIndex]]} réteg${notificationCount > 0 ? `; ${notificationCount} értesítés` : ""}`);
    point.setAttribute("title", layerLabels[layers[layerIndex]]);
    point.classList.toggle("is-active", active);
    if (active) {
      point.setAttribute("aria-current", "true");
      point.setAttribute("aria-expanded", String(!railCollapsed));
    } else {
      point.removeAttribute("aria-current");
      point.removeAttribute("aria-expanded");
    }
  });
}

function setRailCollapsed(collapsed) {
  railCollapsed = collapsed;
  rail.classList.toggle("is-collapsed", collapsed);
  render();
  track.querySelector(".rail-point.is-active")?.focus();
}

function applyResponsiveLayout() {
  const nextCompactLayout = window.matchMedia("(max-width: 899px)").matches;
  if (nextCompactLayout && !compactLayoutActive) {
    setRailCollapsed(true);
    setInspectorCollapsed(true);
  }
  compactLayoutActive = nextCompactLayout;
  renderSubmenuCassettes(layers[centerIndex]);
}

function rotate(direction) {
  if (direction === 0) return;
  const normalizedDirection = direction < 0 ? -1 : 1;
  if (moving) {
    queuedDirection = normalizedDirection;
    return;
  }

  moving = true;
  const destinationSlot = normalizedDirection > 0 ? 3 : 1;
  points.forEach((point) => {
    const slot = Number(point.dataset.slot);
    const becomingActive = slot === destinationSlot;
    point.classList.toggle("is-active", becomingActive);
    if (becomingActive) point.setAttribute("aria-current", "true");
    else point.removeAttribute("aria-current");
  });

  const shift = track.clientHeight * 0.18 * (normalizedDirection > 0 ? -1 : 1);
  track.style.setProperty("--rail-shift", `${shift}px`);
  track.classList.add(normalizedDirection > 0 ? "direction-next" : "direction-previous");
  requestAnimationFrame(() => track.classList.add("is-moving"));

  window.setTimeout(() => {
    track.classList.remove("is-moving", "direction-next", "direction-previous");
    points.forEach((point) => { point.style.transition = "none"; });
    centerIndex = wrap(centerIndex + normalizedDirection);
    render();
    track.style.removeProperty("--rail-shift");
    void track.offsetHeight;
    points.forEach((point) => { point.style.removeProperty("transition"); });
    moving = false;
    if (queuedDirection) {
      const next = queuedDirection;
      queuedDirection = 0;
      rotate(next);
    }
  }, 700);
}

up.addEventListener("click", () => rotate(-1));
down.addEventListener("click", () => rotate(1));

points.forEach((point, slot) => {
  if (point.classList.contains("rail-point--buffer")) return;
  point.addEventListener("click", () => {
    const offset = Number(point.dataset.slot) - 2;
    if (offset === 0) setRailCollapsed(!railCollapsed);
    else if (!railCollapsed) rotate(offset);
  });
});

rail.addEventListener("wheel", (event) => {
  if (railCollapsed) return;
  event.preventDefault();
  if (Math.abs(event.deltaY) < 4) return;
  rotate(event.deltaY > 0 ? 1 : -1);
}, { passive: false });

rail.addEventListener("keydown", (event) => {
  if (railCollapsed) return;
  if (event.key === "ArrowUp") {
    event.preventDefault();
    rotate(-1);
  }
  if (event.key === "ArrowDown") {
    event.preventDefault();
    rotate(1);
  }
});

settingsPages.forEach((entry) => entry.addEventListener("click", () => openSettings(entry.dataset.settingsPage)));
settingsNav.forEach((entry) => entry.addEventListener("click", () => openSettings(entry.dataset.page)));
settingsClose.addEventListener("click", closeSettings);
inspectorCollapse.addEventListener("click", () => deferLayoutUntilEnergyReturn(() => setInspectorCollapsed(true)));
inspectorTab.addEventListener("click", () => deferLayoutUntilEnergyReturn(() => setInspectorCollapsed(false)));
compactChatExpand.addEventListener("click", () => deferLayoutUntilEnergyReturn(() => openSubmenuWindow("conversation")));
compactChatModes.forEach((modeButton) => modeButton.addEventListener("click", () => {
  setCommunicationMode(modeButton.dataset.communicationMode);
}));
compactChatComposer.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = compactChatInput.value.trim();
  if (!text) return;
  prepareLocalChatDraft(text);
});
compactChatInput.addEventListener("input", () => resizeChatInput(compactChatInput, 90));
compactChatInput.addEventListener("keydown", (event) => {
  if (event.key !== "Enter" || event.shiftKey || event.isComposing) return;
  event.preventDefault();
  compactChatComposer.requestSubmit();
});
submenuCassettes.addEventListener("click", (event) => {
  const cassette = event.target.closest(".submenu-cassette");
  if (cassette) {
    deferLayoutUntilEnergyReturn(() => openSubmenuWindow(cassette.dataset.submenu));
  }
});
submenuWindowStage.addEventListener("click", (event) => {
  const modeButton = event.target.closest("[data-communication-mode]");
  if (modeButton) {
    event.stopPropagation();
    setCommunicationMode(modeButton.dataset.communicationMode);
    return;
  }
  const closeButton = event.target.closest("[data-close-submenu]");
  if (closeButton) {
    event.stopPropagation();
    const submenuId = closeButton.dataset.closeSubmenu;
    if (submenuId === "conversation") {
      deferLayoutUntilEnergyReturn(() => closeSubmenuWindow(submenuId));
    } else {
      closeSubmenuWindow(submenuId);
    }
    return;
  }
  const windowElement = event.target.closest("[data-submenu-window]");
  if (windowElement) bringSubmenuWindowToFront(windowElement.dataset.submenuWindow);
});
submenuWindowStage.addEventListener("input", (event) => {
  if (event.target.matches(".expanded-chat-composer textarea")) {
    compactChatInput.value = event.target.value;
    resizeChatInput(event.target, 150);
  }
});
submenuWindowStage.addEventListener("keydown", (event) => {
  if (!event.target.matches(".expanded-chat-composer textarea")) return;
  if (event.key !== "Enter" || event.shiftKey || event.isComposing) return;
  event.preventDefault();
  event.target.closest(".expanded-chat-composer").requestSubmit();
});
submenuWindowStage.addEventListener("submit", (event) => {
  if (!event.target.matches(".expanded-chat-composer")) return;
  event.preventDefault();
  const input = event.target.querySelector("textarea");
  const text = input.value.trim();
  if (!text) return;
  compactChatInput.value = input.value;
  prepareLocalChatDraft(text);
});
submenuWindowStage.addEventListener("wheel", (event) => {
  if (!event.target.closest(".submenu-window-header")) return;
  event.preventDefault();
  rotateSubmenuWindows(event.deltaY > 0 ? 1 : -1);
}, { passive: false });
window.addEventListener("resize", () => {
  applyResponsiveLayout();
  if (!compactChat.hidden) {
    compactChatHomePoint.x = compactChat.offsetLeft + compactChat.offsetWidth / 2;
    compactChatHomePoint.y = compactChat.offsetTop + Number.parseFloat(getComputedStyle(compactChat).minHeight) / 2;
  }
  updateInspectorCassetteShape();
  updateGridCenterGlowGeometry();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && !settingsWindow.hidden) closeSettings();
});

render();
applyResponsiveLayout();
updateGridCenterGlowGeometry();
updateLocalStatus();
void refreshDashboardSnapshot();
window.setInterval(updateLocalStatus, 30000);
window.setInterval(() => { void refreshDashboardSnapshot(); }, 10000);
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible") void refreshDashboardSnapshot();
});
