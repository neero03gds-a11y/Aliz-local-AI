import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

async function render() {
  const workerUrl = new URL("../dist/server/index.js", import.meta.url);
  workerUrl.searchParams.set("test", `${process.pid}-${Date.now()}`);
  const { default: worker } = await import(workerUrl.href);

  return worker.fetch(
    new Request("http://localhost/", { headers: { accept: "text/html" } }),
    { ASSETS: { fetch: async () => new Response("Not found", { status: 404 }) } },
    { waitUntil() {}, passThroughOnException() {} },
  );
}

test("server-renders the ALL-is-One Dashboard Shell", async () => {
  const response = await render();
  assert.equal(response.status, 200);
  assert.match(response.headers.get("content-type") ?? "", /^text\/html\b/i);

  const html = await response.text();
  assert.match(html, /<title>ALL-is-One Dashboard Shell<\/title>/i);
  assert.match(html, /A központi mag készen áll/);
  assert.match(html, /Dashboard Shell · szerkezeti alap/);
  assert.match(html, /Függő döntések/);
  assert.match(html, /Orbitális/);
  assert.match(html, /Dashboard Shell · helyi kontextus/);
  assert.doesNotMatch(html, /Your site is taking shape|Building your site|react-loading-skeleton/i);
});

test("keeps the localized Shell, orbital preview and Gateway contract explicit", async () => {
  const [page, shell, layout, contract, hu, en, orbitalVisual, orbitalLayout, widget, previewWindows, personalization] = await Promise.all([
    readFile(new URL("../app/page.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/shell/DashboardShell.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/layout.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/dashboard-contract.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/localization/hu-HU.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/localization/en-US.ts", import.meta.url), "utf8"),
    readFile(new URL("../components/orbital/CinematicEarthVisual.tsx", import.meta.url), "utf8"),
    readFile(new URL("../config/orbital-layout.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/widget/DashboardWidget.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/windows/PreviewWindowContent.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/personalization.tsx", import.meta.url), "utf8"),
  ]);

  assert.match(layout, /title:\s*"ALL-is-One Dashboard Shell"/);
  assert.match(page, /DashboardShell/);
  assert.match(shell, /CinematicEarthVisual state="working" widgetScale/);
  assert.match(shell, /hero-earth-model/);
  assert.match(shell, /widget-launcher/);
  assert.match(shell, /DashboardWidget/);
  assert.match(shell, /widgetVisible/);
  assert.match(shell, /dashboardCollapsed/);
  assert.match(shell, /id === "settings" \? \{ width: 820, height: 680 \}/);
  assert.match(shell, /surface-\$\{item\.id\}/);
  assert.match(shell, /widget-only/);
  assert.match(shell, /Dashboard összecsukása Widget nézetbe/);
  assert.match(shell, /window-layer/);
  assert.match(shell, /resize-handle/);
  assert.match(shell, /dockWindow/);
  assert.match(shell, /toggleMaximize/);
  assert.match(shell, /all-is-one-shell-layout-v1/);
  assert.match(shell, /snap-preview/);
  assert.match(shell, /top-left/);
  assert.match(shell, /bottom-right/);
  assert.match(shell, /shelf-menu/);
  assert.match(shell, /event\.altKey/);
  assert.match(shell, /user-hub-button/);
  assert.match(shell, /user-hub-menu/);
  assert.match(shell, /Biztonság és adatvédelem/);
  assert.match(shell, /key !== "owner" && key !== "settings"/);
  assert.match(shell, /window-global-menu/);
  assert.match(shell, /command-palette/);
  assert.match(shell, /notification-center/);
  assert.match(shell, /approval-review-modal/);
  assert.match(shell, /chat-preview-history/);
  assert.match(shell, /collapseChat/);
  assert.match(shell, /setChatOpen\(\(value\) => !value\)/);
  assert.match(shell, /chat-reopen-button/);
  assert.match(shell, /PREVIEW válasz/);
  assert.match(shell, /reset-modal-backdrop/);
  assert.match(shell, /Minden ablak megjelenítése/);
  assert.match(shell, /Minden ablak elrejtése/);
  assert.match(shell, /previewDashboardGateway/);
  assert.match(shell, /communication-dock/);
  assert.match(shell, /PreviewWindowContent locale=\{locale\}/);
  assert.match(shell, /Appearance and interface/);
  assert.match(shell, /WINDOW MANAGEMENT/);
  assert.match(shell, /Search interfaces or commands/);
  assert.match(shell, /Reset window layout/);
  assert.match(shell, /APPROVAL REVIEW · PREVIEW/);
  assert.match(shell, /LOCAL CENTER/);
  assert.match(shell, /Two approvals await a decision/);
  assert.match(shell, /Open windows/);
  assert.match(shell, /Dock left/);
  assert.match(shell, /useFocusBoundary/);
  assert.match(shell, /event\.key !== "Tab"/);
  assert.match(shell, /returnFocusRef\.current\?\.focus/);
  assert.match(shell, /navigationSelector/);
  assert.match(shell, /\["ArrowDown", "ArrowUp", "Home", "End"\]/);
  assert.match(shell, /commandKey && event\.altKey/);
  assert.match(shell, /The active window was rearranged with the keyboard/);
  assert.match(shell, /data-shortcut/);
  assert.match(shell, /aria-keyshortcuts/);
  assert.match(hu, /Jó napot, Gábor/);
  assert.match(en, /Good afternoon, Gábor/);
  assert.match(contract, /window\.open/);
  assert.match(contract, /layout\.save/);
  assert.match(contract, /orbital\.component\.open/);
  assert.match(contract, /communication\.message\.submit/);
  assert.match(contract, /security\.lock\.toggle/);
  assert.match(contract, /previewDashboardGateway/);
  assert.match(orbitalVisual, /models\/orbital\/moon\/moon\.glb/);
  assert.match(orbitalLayout, /orbitalEntities/);
  assert.match(orbitalLayout, /showOrbitalFleet = true/);
  assert.match(widget, /CinematicEarthVisual/);
  assert.match(widget, /all-is-one-widget-layout-v1/);
  assert.match(widget, /communication\.message\.submit/);
  assert.match(widget, /Widget bezárása/);
  assert.match(widget, /providerPreferenceEvent/);
  assert.doesNotMatch(widget, /aio-widget-provider/);
  assert.doesNotMatch(widget, /Widget nyelvi szolgáltató/);
  assert.match(previewWindows, /SystemOverview/);
  assert.match(previewWindows, /SecurityCenter/);
  assert.match(previewWindows, /ApprovalCenter/);
  assert.match(previewWindows, /CommunicationWindow/);
  assert.match(previewWindows, /TaskCenter/);
  assert.match(previewWindows, /KnowledgeStorage/);
  assert.match(previewWindows, /PREVIEW — nem élő rendszeradat/);
  assert.match(previewWindows, /Kereskedő agent/);
  assert.match(previewWindows, /Pénzügyi high-risk Policy/);
  assert.match(previewWindows, /Elfogadási bizonyíték/);
  assert.match(previewWindows, /GraphDetails/);
  assert.match(previewWindows, /Csomópont keresése/);
  assert.doesNotMatch(previewWindows, /function GraphDetails[\s\S]*?(Telepítés|Aktiválás|Végrehajtás)/);
  assert.match(previewWindows, /ProviderCenter/);
  assert.match(previewWindows, /Beállítás alapértelmezettként/);
  assert.match(previewWindows, /saveProviderPreference/);
  assert.match(previewWindows, /CapabilityCenter/);
  assert.match(previewWindows, /IntegrationCenter/);
  assert.match(previewWindows, /PlatformDevice/);
  assert.match(previewWindows, /MonitorCenter/);
  assert.match(previewWindows, /ActivityTimeline/);
  assert.match(previewWindows, /OwnerSession/);
  assert.match(previewWindows, /SettingsWindow/);
  assert.match(previewWindows, /WindowLocaleContext/);
  assert.match(previewWindows, /Personalization categories/);
  assert.match(previewWindows, /CUSTOM THEME PROFILES/);
  assert.match(previewWindows, /Theme profile name updated/);
  assert.match(previewWindows, /Visual Policy and Trust state machine/);
  assert.match(previewWindows, /Individual decisions · no bulk high-risk actions/);
  assert.match(previewWindows, /Local conversation preview/);
  assert.match(previewWindows, /Local task state · no automation/);
  assert.match(previewWindows, /Capability, knowledge and memory graph · without verified system data/);
  assert.match(previewWindows, /Default provider and model loaded from the local profile/);
  assert.match(previewWindows, /Capability tree · no self-modification/);
  assert.match(previewWindows, /Platform adapters and skill connections/);
  assert.match(previewWindows, /Every value includes source and refresh indicators/);
  assert.match(previewWindows, /Current OS, adapter and local capabilities/);
  assert.match(previewWindows, /Content-minimized local audit view/);
  assert.match(previewWindows, /Local profile and authentication context/);
  assert.match(previewWindows, /ThemeSettings/);
  assert.match(previewWindows, /SavedThemeCard/);
  assert.match(previewWindows, /Aktuális mentése/);
  assert.match(previewWindows, /duplicateProfile/);
  assert.match(previewWindows, /TypographySettings/);
  assert.match(previewWindows, /AccessibilitySettings/);
  assert.match(previewWindows, /Személyre szabási kategóriák/);
  assert.match(previewWindows, /Import és export/);
  assert.match(personalization, /all-is-one-personalization-v1/);
  assert.match(personalization, /all-is-one-theme-profiles-v1/);
  assert.match(personalization, /SavedThemeProfile/);
  assert.match(personalization, /saveProfile/);
  assert.match(personalization, /deleteProfile/);
  assert.match(personalization, /ALL-is-One Föld/);
  assert.match(personalization, /fontScale/);
  assert.match(personalization, /reduceMotion/);
  assert.match(personalization, /showShortcutHints/);
  assert.match(personalization, /orbitalBrightness/);
  assert.match(previewWindows, /Jóváhagyási központ/);
  assert.match(previewWindows, /Diagnosztika/);
});
