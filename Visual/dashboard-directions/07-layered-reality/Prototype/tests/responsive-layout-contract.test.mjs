import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const checkpoint = new URL("../checkpoints/01-background/", import.meta.url);
const [html, css, script] = await Promise.all([
  readFile(new URL("index.html", checkpoint), "utf8"),
  readFile(new URL("styles.css", checkpoint), "utf8"),
  readFile(new URL("rail.js", checkpoint), "utf8"),
]);

test("the chat and open inspector share the canonical lower anchor", () => {
  assert.match(css, /\.compact-chat\s*\{[\s\S]*?bottom:\s*var\(--layout-bottom\)/);
  assert.match(css, /\.inspector\s*\{[\s\S]*?bottom:\s*var\(--layout-bottom\)/);
});

test("the workspace derives its bounds from the side systems", () => {
  assert.match(css, /\.submenu-window-stage\s*\{[\s\S]*?left:\s*var\(--workspace-left\)/);
  assert.match(css, /right:\s*calc\(var\(--layout-right\) \+ var\(--inspector-width\)/);
  assert.match(css, /bottom:\s*var\(--workspace-bottom\)/);
});

test("all canonical width and height classes are present", () => {
  for (const query of [
    "@media (max-width: 1050px)",
    "@media (max-width: 899px)",
    "@media (max-width: 720px)",
    "@media (max-height: 699px)",
    "@media (max-height: 579px)",
  ]) assert.ok(css.includes(query), `missing ${query}`);
});

test("responsive assets are cache-versioned and resize geometry is recomputed", () => {
  assert.match(html, /styles\.css\?v=responsive-layout-v13/);
  assert.match(html, /rail\.js\?v=responsive-layout-v13/);
  assert.match(script, /function applyResponsiveLayout\(\)/);
  assert.match(script, /window\.addEventListener\("resize"/);
  assert.match(script, /const compactChatHomePoint = \{/);
  assert.match(script, /compactChat\.offsetLeft \+ compactChat\.offsetWidth \/ 2/);
  assert.match(script, /getComputedStyle\(compactChat\)\.minHeight/);
  assert.match(script, /if \(!compactChat\.hidden\)/);
  assert.match(script, /const visibleGridBandCenterY = window\.innerHeight \* 5 \/ 6/);
  assert.match(script, /workspaceCenterX = \(workspaceRect\.left \+ workspaceRight\) \/ 2/);
  assert.match(script, /let rowNumber = conversationOpen[\s\S]*?Math\.round\(\(height - targetY\) \/ rowGap - 0\.5\)/);
  assert.match(script, /if \(!conversationOpen\)[\s\S]*?closestDistance/);
  assert.match(script, /distance = \(centerX - workspaceCenterX\) \*\* 2/);
  assert.match(script, /collapsedPackLeft = submenuCassetteItems\.length[\s\S]*?Math\.min\(\.\.\.submenuCassetteItems\.map/);
  assert.match(script, /workspaceRight = collapsedState \? collapsedPackLeft : workspaceRect\.right/);
  assert.match(script, /Math\.floor\(\(targetProjection \+ gradientLength \/ 2\) \/ diagonalGap\) - 1/);
});

test("the overview implements the shared truthful Dashboard window contract", () => {
  for (const state of ["loading", "empty", "live", "restricted", "planned", "error"]) {
    assert.match(script, new RegExp(`${state}: \\{ label:`));
  }
  assert.match(script, /submenu\.id === "overview"[\s\S]*?renderOverviewWindowBody\(\)/);
  assert.match(script, /data-dashboard-window-state="\$\{state\}"/);
  assert.match(script, /Technikai készültség/);
  assert.match(script, /Személyes elfogadás/);
  assert.match(script, /Core · dashboard_snapshot\.v1/);
  assert.match(script, /Frissítve/);
  assert.match(script, /Lista[\s\S]*?Részlet[\s\S]*?Bizonyíték[\s\S]*?Művelet/);
  assert.match(script, /Intent még nincs bekötve/);
  assert.match(script, /disabled aria-disabled="true"/);
  assert.match(css, /\.overview-window-body/);
  assert.match(css, /\.overview-contract-grid/);
});

test("the overview reads the existing Core snapshot only through the same-origin Dashboard proxy", () => {
  assert.match(script, /const dashboardSnapshotEndpoint = "\/api\/core\/api\/dashboard\/snapshot"/);
  assert.match(script, /async function refreshDashboardSnapshot\(\)/);
  assert.match(script, /fetch\(dashboardSnapshotEndpoint,[\s\S]*?cache: "no-store"[\s\S]*?credentials: "same-origin"/);
  assert.match(script, /if \(!response\.ok \|\| !payload\?\.dashboard\)/);
  assert.match(script, /applyDashboardSnapshot\(payload\.dashboard\)/);
  assert.match(script, /latestDashboardLoadState = "error"/);
  assert.match(script, /refreshSnapshot: refreshDashboardSnapshot/);
  assert.match(script, /setInterval\(\(\) => \{ void refreshDashboardSnapshot\(\); \}, 10000\)/);
  assert.doesNotMatch(script, /X-ALL-is-One-Dashboard-Token/);
  assert.doesNotMatch(script, /127\.0\.0\.1:8765/);
});

test("the grid lattice and conversation glow are pinned to the lower-left viewport", () => {
  assert.match(css, /--grid-row-gap:\s*50px/);
  assert.match(css, /--grid-diagonal-gap:\s*62px/);
  assert.match(css, /\.surface-grid\s*\{[\s\S]*?left:\s*-261px/);
  assert.match(css, /\.surface-grid\s*\{[\s\S]*?bottom:\s*-128px/);
  assert.match(css, /transform-origin:\s*787\.5px 246px/);
  assert.match(script, /getPropertyValue\("--grid-row-gap"\)/);
  assert.match(script, /getPropertyValue\("--grid-diagonal-gap"\)/);
  assert.match(script, /toGridPoint\(\s*196,\s*window\.innerHeight - 50/);
});

test("a newly selected glow cell appears before its bottom-up beam and exits in reverse", () => {
  assert.match(css, /\.grid-center-glow\.is-appearing\s*\{[\s\S]*?grid-cell-appear 620ms/);
  assert.match(css, /\.grid-light-beam\.is-appearing\s*\{[\s\S]*?grid-beam-appear 1100ms ease-out 520ms/);
  assert.match(css, /clip-path:\s*inset\(100% 0 0 0\)/);
  assert.match(css, /\.grid-light-beam\.is-disappearing\s*\{[\s\S]*?grid-beam-disappear 720ms/);
  assert.match(css, /\.grid-center-glow\[hidden\]\.is-disappearing\s*\{[\s\S]*?420ms ease-in 2460ms/);
  assert.match(script, /const glowCellKey = `\$\{rowNumber\}:\$\{diagonalNumber\}:\$\{glowState\}`/);
  assert.match(script, /glowCellKey !== activeGlowCellKey/);
  assert.match(script, /void gridCenterGlow\.offsetWidth/);
});

test("the energy orb is born from the marker pulse and returns through the reverse sequence", () => {
  assert.match(css, /\.energy-orb\.is-visible\.is-birthing[\s\S]*?energy-orb-birth[\s\S]*?2400ms/);
  assert.match(css, /@keyframes energy-orb-birth/);
  assert.match(css, /@keyframes energy-orb-return/);
  assert.match(css, /energy-axis-marker-depart 320ms ease-in 700ms/);
  assert.match(css, /energy-axis-ray-disappear 720ms ease-in 1020ms/);
  assert.match(css, /grid-beam-disappear 720ms ease-in 1740ms/);
  assert.match(css, /grid-cell-disappear 420ms ease-in 2460ms/);
  assert.match(css, /\.energy-orb\.is-visible\.is-departing\s*\{[\s\S]*?z-index:\s*9/);
  assert.match(css, /\.energy-axis-ray\.is-visible\.is-disappearing::after\s*\{[\s\S]*?animation:\s*none/);
  assert.match(script, /energyOrb\.classList\.add\("is-birthing"\)/);
  assert.match(script, /energyOrb\.classList\.add\("is-departing"\)/);
  assert.doesNotMatch(css, /\.energy-axis-marker\s*\{[^}]*transition:/);
});

test("side-panel and chat layout changes wait for the complete energy return", () => {
  assert.match(script, /function deferLayoutUntilEnergyReturn\(commitLayoutChange\)/);
  assert.match(script, /const energySequenceVisible = !gridCenterGlow\.hidden[\s\S]*?energyOrb\.classList\.contains\("is-visible"\)/);
  assert.match(script, /if \(!energySequenceVisible\)[\s\S]*?commitLayoutChange\(\)/);
  assert.match(script, /layoutTransitionPending = true/);
  assert.match(script, /commitLayoutChange\(\);[\s\S]*?layoutTransitionPending = false[\s\S]*?2920/);
  assert.match(script, /inspectorCollapse\.addEventListener\("click", \(\) => deferLayoutUntilEnergyReturn/);
  assert.match(script, /compactChatExpand\.addEventListener\("click", \(\) => deferLayoutUntilEnergyReturn/);
  assert.match(script, /submenuCassettes\.addEventListener\("click"[\s\S]*?deferLayoutUntilEnergyReturn\(\(\) => openSubmenuWindow\(cassette\.dataset\.submenu\)\)/);
  assert.match(script, /submenuId === "conversation"[\s\S]*?deferLayoutUntilEnergyReturn/);
  assert.match(css, /\.grid-center-glow\.is-sequence-disappearing/);
});

test("the golden axis marker projects the lit cell center onto the workspace midpoint", () => {
  assert.match(html, /class="energy-axis-ray"/);
  assert.match(html, /class="energy-orb"/);
  assert.match(html, /class="energy-axis-marker"/);
  assert.match(css, /\.energy-axis-marker\s*\{[\s\S]*?width:\s*3px[\s\S]*?#fff1ae/);
  assert.match(css, /\.energy-axis-ray\s*\{[\s\S]*?width:\s*1px[\s\S]*?#ffe482/);
  assert.match(css, /energy-axis-ray-appear 720ms ease-out 1450ms/);
  assert.match(css, /energy-axis-running-light 2800ms ease-in-out 2400ms infinite/);
  assert.match(css, /energy-axis-marker-arrive 320ms ease-out 2080ms/);
  assert.match(css, /energy-axis-marker-pulse 2600ms ease-in-out 2400ms infinite/);
  assert.match(script, /const workspaceCenterY = conversationOpen[\s\S]*?rail\.getBoundingClientRect\(\)\.bottom \+ center\[1\]/);
  assert.match(script, /workspaceRect\.top \+ workspaceRect\.height \/ 2/);
  assert.match(script, /const cellInteriorY = Math\.max\(\.\.\.screenVertices\.map[\s\S]*?\) - 5/);
  assert.match(script, /energyAxisRay\.style\.left = `\$\{center\[0\]\}px`/);
  assert.match(script, /energyAxisRay\.style\.height = `\$\{Math\.max\(0, cellInteriorY - workspaceCenterY\)\}px`/);
  assert.match(script, /energyAxisMarker\.style\.left = `\$\{center\[0\]\}px`/);
  assert.match(script, /energyAxisMarker\.style\.top = `\$\{workspaceCenterY\}px`/);
});

test("the energy point carries nested outlined pentagonal gold and cyan particle shells", () => {
  assert.match(css, /\.energy-orb\s*\{[\s\S]*?width:\s*180px/);
  assert.match(script, /const orbPentagons = Array\.from\(\{ length: 48 \}/);
  assert.match(script, /const angularRadius = 0\.29/);
  assert.match(script, /const vertices = Array\.from\(\{ length: 5 \}/);
  assert.match(script, /vertices\.flatMap\(\(start, edgeIndex\)/);
  assert.match(script, /Array\.from\(\{ length: 8 \}/);
  assert.match(script, /const selectedPointCount = Math\.floor\(projected\.length \* 0\.2\)/);
  assert.match(script, /\.slice\(0, selectedPointCount\)/);
  assert.match(script, /orbContext\.lineWidth = 1/);
  assert.match(script, /const pulsePeriod = 2600/);
  assert.match(script, /const synchronizedBeamPulse = beamEnvelope \* masterPulse/);
  assert.match(script, /const selectedPointIndexes = new Set\(selectedPoints\.map/);
  assert.match(script, /const isBeamTarget = selectedPointIndexes\.has\(pointIndex\)/);
  assert.match(script, /isBeamTarget \? 3 \+ masterPulse/);
  assert.match(script, /function orbWaveDirection\(cycle, shellSeed\)/);
  assert.match(script, /const waveCycleLength = 6400/);
  assert.match(script, /const tidalWave = Math\.sin\(surfacePosition \* Math\.PI \* 3/);
  assert.match(script, /const wavedRadius = radius \+ tidalWave \* waveAmplitude/);
  assert.match(script, /drawOrbShell\(68,[\s\S]*?rgba\(112, 224, 241, ALPHA\)/);
  assert.match(script, /drawOrbShell\(40,[\s\S]*?rgba\(255, 199, 74, ALPHA\)/);
  assert.match(script, /energyOrb\.style\.left = `\$\{center\[0\]\}px`/);
  assert.match(script, /energyOrb\.style\.top = `\$\{workspaceCenterY\}px`/);
});
