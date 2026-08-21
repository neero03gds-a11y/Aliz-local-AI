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

const layerDepths = Object.fromEntries(
  layers.map((layer, index) => [layer, `Mélység ${String(index + 1).padStart(2, "0")}`]),
);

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
let centerIndex = 2;
let moving = false;
let queuedDirection = 0;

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

function setInspectorCollapsed(collapsed) {
  inspector.classList.toggle("is-collapsed", collapsed);
  inspectorCollapse.setAttribute("aria-expanded", String(!collapsed));
  inspectorTab.setAttribute("aria-expanded", String(!collapsed));
  inspector.setAttribute("aria-label", collapsed ? "Összecsukott állapotsáv" : "Állapot és felhasználói beállítások");
  window.setTimeout(() => (collapsed ? inspectorTab : inspectorCollapse).focus(), 790);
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

function applyDashboardSnapshot(snapshot) {
  if (!snapshot || snapshot.schema !== "dashboard_snapshot.v1") return false;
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
  return true;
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

window.allIsOneDashboard = Object.freeze({
  applySnapshot: applyDashboardSnapshot,
  applyReadiness: applyCapabilityReadiness,
  applyInstallationSettings,
});

window.addEventListener("all-is-one:dashboard-snapshot", (event) => applyDashboardSnapshot(event.detail));
window.addEventListener("all-is-one:capability-readiness", (event) => applyCapabilityReadiness(event.detail));
window.addEventListener("all-is-one:installation-settings", (event) => applyInstallationSettings(event.detail));

function render() {
  points.forEach((point) => {
    const slot = Number(point.dataset.slot);
    const layerIndex = wrap(centerIndex + slot - 2);
    const active = slot === 2;
    point.dataset.layer = layers[layerIndex];
    point.innerHTML = `<span class="rail-icon">${layerIcons[layers[layerIndex]]}</span><span class="rail-label"><strong>${layerLabels[layers[layerIndex]]}</strong><small>${layerDepths[layers[layerIndex]]}</small></span>`;
    point.setAttribute("aria-label", `${layerLabels[layers[layerIndex]]} réteg${active ? ", aktív" : ""}`);
    point.setAttribute("title", layerLabels[layers[layerIndex]]);
    point.classList.toggle("is-active", active);
    if (active) point.setAttribute("aria-current", "true");
    else point.removeAttribute("aria-current");
  });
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
  point.addEventListener("click", () => rotate(Number(point.dataset.slot) - 2));
});

rail.addEventListener("wheel", (event) => {
  event.preventDefault();
  if (Math.abs(event.deltaY) < 4) return;
  rotate(event.deltaY > 0 ? 1 : -1);
}, { passive: false });

rail.addEventListener("keydown", (event) => {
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
inspectorCollapse.addEventListener("click", () => setInspectorCollapsed(true));
inspectorTab.addEventListener("click", () => setInspectorCollapsed(false));
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && !settingsWindow.hidden) closeSettings();
});

render();
updateLocalStatus();
window.setInterval(updateLocalStatus, 30000);
