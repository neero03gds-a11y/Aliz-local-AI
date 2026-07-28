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

test("server-renders the ALL-is-One Dashboard preview", async () => {
  const response = await render();
  assert.equal(response.status, 200);
  assert.match(response.headers.get("content-type") ?? "", /^text\/html\b/i);

  const html = await response.text();
  assert.match(html, /<title>ALL-is-One Dashboard Preview<\/title>/i);
  assert.match(html, /ALL-is-One megnyitása/);
  assert.match(html, /Vizuális előnézet/);
  assert.match(html, /Vezérlőpult/);
  assert.match(html, /Orbitális/);
  assert.match(html, /Előnézeti mód/);
  assert.doesNotMatch(html, /Your site is taking shape|Building your site|react-loading-skeleton/i);
});

test("keeps the orbital preview and Gateway contract explicit", async () => {
  const [page, layout, contract, orbitalVisual, orbitalLayout] = await Promise.all([
    readFile(new URL("../app/page.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/layout.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/dashboard-contract.ts", import.meta.url), "utf8"),
    readFile(new URL("../components/orbital/CinematicEarthVisual.tsx", import.meta.url), "utf8"),
    readFile(new URL("../config/orbital-layout.ts", import.meta.url), "utf8"),
  ]);

  assert.match(layout, /title:\s*"ALL-is-One Dashboard Preview"/);
  assert.match(page, /CinematicEarthVisual/);
  assert.match(page, /previewDashboardGateway/);
  assert.match(contract, /orbital\.component\.open/);
  assert.match(contract, /communication\.message\.submit/);
  assert.match(contract, /security\.lock\.toggle/);
  assert.match(contract, /previewDashboardGateway/);
  assert.match(orbitalVisual, /models\/orbital\/moon\/moon\.glb/);
  assert.match(orbitalLayout, /orbitalEntities/);
  assert.match(orbitalLayout, /showOrbitalFleet = true/);
});
