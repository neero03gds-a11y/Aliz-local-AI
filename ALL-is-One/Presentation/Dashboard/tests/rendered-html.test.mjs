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
  const [page, shell, layout, contract, controlApplication, providerPreference, remoteConsentSession, conversationSession, hu, en, orbitalVisual, orbitalLayout, widget, previewWindows, capabilityGraph, personalization, timelineTheme, quietTheme] = await Promise.all([
    readFile(new URL("../app/page.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/shell/DashboardShell.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/layout.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/dashboard-contract.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/control-application.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/provider-preference.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/remote-consent-session.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/conversation-session.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/localization/hu-HU.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/localization/en-US.ts", import.meta.url), "utf8"),
    readFile(new URL("../components/orbital/CinematicEarthVisual.tsx", import.meta.url), "utf8"),
    readFile(new URL("../config/orbital-layout.ts", import.meta.url), "utf8"),
    readFile(new URL("../app/widget/DashboardWidget.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/windows/PreviewWindowContent.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/windows/CapabilityGraphWindow.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/personalization.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/themes/TimelineUniverse.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/themes/QuietIntelligence.tsx", import.meta.url), "utf8"),
  ]);

  assert.match(layout, /title:\s*"ALL-is-One Dashboard Shell"/);
  assert.match(page, /DashboardShell/);
  assert.match(shell, /CinematicEarthVisual state="working" widgetScale/);
  assert.match(shell, /hero-earth-model/);
  assert.match(shell, /widget-launcher/);
  assert.match(shell, /DashboardWidget/);
  assert.match(shell, /widgetVisible/);
  assert.match(shell, /dashboardCollapsed/);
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
  assert.doesNotMatch(shell, /chatHistory\.slice\(-3\)/);
  assert.match(shell, /conversation_id: conversationId/);
  assert.match(widget, /conversation_id: conversationId/);
  assert.doesNotMatch(widget, /history\.slice\(-4\)/);
  assert.match(conversationSession, /sessionStorage/);
  assert.match(conversationSession, /maximumVisibleMessages = 200/);
  assert.match(shell, /reset-modal-backdrop/);
  assert.match(shell, /Minden ablak megjelenítése/);
  assert.match(shell, /Minden ablak elrejtése/);
  assert.match(shell, /activeDashboardGateway/);
  assert.match(shell, /communication-dock/);
  assert.match(shell, /useFocusBoundary/);
  assert.match(shell, /event\.key !== "Tab"/);
  assert.match(shell, /navigationSelector/);
  assert.match(shell, /aria-keyshortcuts/);
  assert.match(shell, /chat-reopen-button/);
  assert.match(shell, /setChatOpen\(true\)/);
  assert.doesNotMatch(shell, /className="provider-choice"/);
  assert.doesNotMatch(shell, /aria-label="Nyelvi szolgáltató"/);
  assert.match(hu, /Jó napot, Gábor/);
  assert.match(en, /Good afternoon, Gábor/);
  assert.match(contract, /window\.open/);
  assert.match(contract, /layout\.save/);
  assert.match(contract, /orbital\.component\.open/);
  assert.match(contract, /communication\.message\.submit/);
  assert.match(contract, /security\.lock\.toggle/);
  assert.match(contract, /previewDashboardGateway/);
  assert.match(contract, /PREVIEW válasz/);
  assert.match(contract, /alphaDashboardGateway/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/intent/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/providers/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/snapshot/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/capability-graph/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/capability-readiness/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/control\/outcome/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/control\/confirm/);
  assert.match(contract, /\/api\/core\/api\/dashboard\/control\/status/);
  assert.match(controlApplication, /planDashboardControl/);
  assert.match(controlApplication, /grants_authority !== false/);
  assert.match(shell, /applyControlInstruction/);
  assert.match(shell, /reportControlOutcome/);
  assert.match(shell, /confirmation_required/);
  assert.match(shell, /confirmResetLayout/);
  assert.match(shell, /cancelResetLayout/);
  assert.match(shell, /pendingControlStorageKey/);
  assert.match(shell, /controlConfirmationBusy/);
  assert.match(shell, /confirmControlInstruction/);
  assert.match(contract, /dashboard\/session\/\$\{restricted \? "restrict" : "resume"\}/);
  assert.match(contract, /dashboard\/actions\/macos\/propose/);
  assert.match(contract, /dashboard\/actions\/macos\/approve/);
  assert.match(contract, /dashboard\/tasks\/create/);
  assert.match(contract, /dashboard\/tasks\/transition/);
  assert.match(contract, /dashboard\/dictation\/propose/);
  assert.match(contract, /dashboard\/dictation\/approve/);
  assert.match(contract, /dashboard\/voice-session\/prepare/);
  assert.match(contract, /dashboard\/voice-session\/transition/);
  assert.match(contract, /dashboard\/voice-session\/segments\/drain/);
  assert.match(contract, /dashboard\/speech\/readback/);
  assert.match(contract, /automatic_send:\s*false/);
  assert.match(contract, /response_origin/);
  assert.match(shell, /ALL-is-One · HELYI/);
  assert.match(shell, /KÖZREMŰKÖDÉSÉVEL/);
  assert.match(providerPreference, /all-is-one-provider-preference-v1/);
  assert.match(providerPreference, /providerPreferenceEvent/);
  assert.match(shell, /approve_remote_transmission/);
  assert.match(shell, /writeRemoteConsentSession/);
  assert.match(remoteConsentSession, /sessionStorage/);
  assert.match(remoteConsentSession, /all-is-one-remote-consent-session-v1/);
  assert.match(remoteConsentSession, /ensureRemoteConsentSession/);
  assert.match(remoteConsentSession, /window\.confirm/);
  assert.match(shell, /Nem küldtem el az üzenetet/);
  assert.match(shell, /Beszélgetés mód folyamatosan küldheti/);
  assert.match(widget, /approve_remote_transmission/);
  assert.match(widget, /ensureRemoteConsentSession/);
  assert.match(orbitalVisual, /models\/orbital\/moon\/moon\.glb/);
  assert.match(orbitalLayout, /orbitalEntities/);
  assert.match(orbitalLayout, /showOrbitalFleet = true/);
  assert.doesNotMatch(widget, /CinematicEarthVisual/);
  assert.match(widget, /TimelineWidgetVisual/);
  assert.match(widget, /QuietIntelligenceVisual/);
  assert.match(widget, /all-is-one-widget-layout-v1/);
  assert.match(widget, /communication\.message\.submit/);
  assert.match(widget, /Widget bezárása/);
  assert.match(widget, /ALL-is-One leállítása/);
  assert.match(widget, /providerPreferenceEvent/);
  assert.match(widget, /provider_assisted/);
  assert.match(widget, /prepareDictation/);
  assert.match(widget, /Diktálás indítása/);
  assert.match(widget, /prepareVoiceSession/);
  assert.match(widget, /transitionVoiceSession/);
  assert.doesNotMatch(widget, /aio-widget-provider/);
  assert.doesNotMatch(widget, /Widget nyelvi szolgáltató/);
  assert.match(contract, /dashboard\/runtime\/shutdown/);
  assert.match(shell, /prepareDictation/);
  assert.match(shell, /A diktálás külön jóváhagyás után indul/);
  assert.match(shell, /prepareVoiceSession/);
  assert.match(shell, /drainVoiceSegments/);
  assert.match(shell, /Az ALL-is-One válaszol; a mikrofon szünetel/);
  assert.match(widget, /drainVoiceSegments/);
  assert.match(widget, /readResponse/);
  assert.match(previewWindows, /SystemOverview/);
  assert.match(previewWindows, /ÉLŐ CORE-ADAT/);
  assert.match(previewWindows, /getSnapshot/);
  assert.match(previewWindows, /Egyedi jóváhagyás és indítás/);
  assert.match(previewWindows, /createTask/);
  assert.match(previewWindows, /transitionTask/);
  assert.match(previewWindows, /SecurityCenter/);
  assert.match(previewWindows, /ApprovalCenter/);
  assert.match(previewWindows, /CommunicationWindow/);
  assert.match(previewWindows, /TaskCenter/);
  assert.match(previewWindows, /KnowledgeStorage/);
  assert.match(previewWindows, /CapabilityGraphWindow/);
  assert.match(capabilityGraph, /getCapabilityGraph/);
  assert.match(capabilityGraph, /LIVE — Core által hitelesített snapshot/);
  assert.match(capabilityGraph, /PREVIEW — nem élő rendszeradat/);
  assert.match(capabilityGraph, /tab === "capability"/);
  assert.match(previewWindows, /ProviderCenter/);
  assert.match(previewWindows, /Beállítás alapértelmezettként/);
  assert.match(previewWindows, /AKTÍV ALAPÉRTELMEZETT HANG/);
  assert.match(previewWindows, /Helyi neurális · offline/);
  assert.match(previewWindows, /A chatben nincs külön hangválasztó/);
  assert.match(previewWindows, /saveProviderPreference/);
  assert.match(previewWindows, /CapabilityCenter/);
  assert.match(previewWindows, /IntegrationCenter/);
  assert.match(previewWindows, /PlatformDevice/);
  assert.match(previewWindows, /MonitorCenter/);
  assert.match(previewWindows, /ActivityTimeline/);
  assert.match(previewWindows, /OwnerSession/);
  assert.match(previewWindows, /SettingsWindow/);
  assert.match(previewWindows, /A jóváhagyott rendszer-művelet befejeződött/);
  assert.match(previewWindows, /ThemeSettings/);
  assert.match(previewWindows, /TypographySettings/);
  assert.match(previewWindows, /AccessibilitySettings/);
  assert.match(previewWindows, /Import és export/);
  assert.match(personalization, /all-is-one-personalization-v1/);
  assert.match(personalization, /ALL-is-One Föld/);
  assert.match(personalization, /Timeline Universe/);
  assert.match(timelineTheme, /TimelineWidgetVisual/);
  assert.match(timelineTheme, /Nincs hitelesített időjárási adatforrás/);
  assert.match(timelineTheme, /Nincs hitelesített helyforrás/);
  assert.match(personalization, /Quiet Intelligence/);
  assert.match(personalization, /surface: "complete"/);
  assert.match(personalization, /selectable: true/);
  assert.match(personalization, /effectiveTheme/);
  assert.match(previewWindows, /disabled={!theme\.selectable}/);
  assert.match(previewWindows, /TERVEZETT PROFIL/);
  assert.match(widget, /effectiveTheme\(settings\.theme\)/);
  assert.match(quietTheme, /QuietIntelligenceVisual/);
  assert.match(quietTheme, /dictating/);
  assert.match(personalization, /fontScale/);
  assert.match(personalization, /reduceMotion/);
  assert.match(personalization, /showShortcutHints/);
  assert.match(personalization, /orbitalBrightness/);
  assert.match(previewWindows, /Jóváhagyási központ/);
  assert.match(previewWindows, /Diagnosztika/);
});
