import assert from "node:assert/strict";
import {access,readFile} from "node:fs/promises";
import {join,dirname} from "node:path";
import {fileURLToPath} from "node:url";

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const html=await readFile(join(root,"index.html"),"utf8");
const css=await readFile(join(root,"quiet-intelligence.css"),"utf8");
const js=await readFile(join(root,"quiet-intelligence.js"),"utf8");
const manifest=JSON.parse(await readFile(join(root,"theme-manifest.json"),"utf8"));

assert.match(html,/data-open-workspace="projects"/);
assert.match(html,/data-communication/);
assert.match(html,/data-widget/);
assert.match(html,/PREVIEW/);
assert.match(css,/\.reveal-signal/);
assert.match(css,/prefers-reduced-motion/);
assert.match(js,/workspaceTrigger\?\.focus/);
assert.equal(manifest.dataMode,"PREVIEW-only");
assert.equal(manifest.visualWorld.shellDerived,false);
assert.ok(manifest.excluded.includes("core-integration"));
assert.ok(manifest.excluded.includes("blender"));
assert.doesNotMatch(html,/sidebar|dashboard-shell|card-grid/i);
for(const baseline of ["desktop-large-idle-1440x900.png","desktop-large-projects-1440x900.png","desktop-medium-projects-1180x760.png","desktop-minimum-projects-720x560.png","desktop-large-widget-1440x900.png","desktop-large-projects-text-130.png","desktop-large-projects-text-150.png","desktop-large-projects-text-200.png","desktop-minimum-projects-text-130.png","desktop-minimum-projects-text-150.png","desktop-minimum-projects-text-200.png","desktop-large-projects-high-contrast-1440x900.png"]){await access(join(root,"tests","baselines",baseline))}
for(const asset of [...html.matchAll(/(?:src|href)="([^"?#]+)(?:[?#][^"]*)?"/g)].map(match=>match[1]).filter(path=>!path.startsWith("#"))){await access(join(root,asset))}
console.log("Quiet Intelligence static contract: OK");
