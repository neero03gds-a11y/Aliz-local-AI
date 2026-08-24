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
  assert.match(html, /styles\.css\?v=responsive-layout-v4/);
  assert.match(html, /rail\.js\?v=responsive-layout-v4/);
  assert.match(script, /function applyResponsiveLayout\(\)/);
  assert.match(script, /window\.addEventListener\("resize"/);
  assert.match(script, /const compactChatHomePoint = \{/);
  assert.match(script, /compactChat\.offsetLeft \+ compactChat\.offsetWidth \/ 2/);
  assert.match(script, /getComputedStyle\(compactChat\)\.minHeight/);
  assert.match(script, /if \(!compactChat\.hidden\)/);
});
