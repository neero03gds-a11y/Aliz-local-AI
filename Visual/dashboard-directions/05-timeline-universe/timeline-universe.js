const triggers = document.querySelectorAll("[data-panel]");
const panels = document.querySelectorAll("[data-context]");
let activeTrigger = null;

function closePanels(returnFocus = true) {
  panels.forEach((panel) => { panel.hidden = true; });
  triggers.forEach((trigger) => trigger.setAttribute("aria-expanded", "false"));
  if (returnFocus) activeTrigger?.focus();
  activeTrigger = null;
}

triggers.forEach((trigger) => {
  trigger.addEventListener("click", () => {
    const panel = document.querySelector(`[data-context="${trigger.dataset.panel}"]`);
    const opening = panel?.hidden;
    closePanels();
    if (panel && opening) {
      activeTrigger = trigger;
      panel.hidden = false;
      trigger.setAttribute("aria-expanded", "true");
      panel.querySelector("button")?.focus();
    }
  });
});

document.querySelectorAll("[data-close]").forEach((button) => button.addEventListener("click", () => closePanels()));
document.addEventListener("keydown", (event) => { if (event.key === "Escape") closePanels(); });

document.querySelector(".location-toggle button")?.addEventListener("click", (event) => {
  const button = event.currentTarget;
  button.setAttribute("aria-pressed", button.getAttribute("aria-pressed") === "true" ? "false" : "true");
});

if (new URLSearchParams(window.location.search).get("accessibility") === "high") {
  document.documentElement.classList.add("accessibility-profile");
}

const timelineTracks = [...document.querySelectorAll(".track")];
const eventNames = { done: "Ellenőrzött mérföldkő", event: "Esemény", dependency: "Függőség", present: "Jelenlegi állapot", decision: "Döntés", forecast: "Előrejelzés" };
const nodesForTrack = (track) => [...track.querySelectorAll(":scope > span, :scope > button")];

timelineTracks.forEach((track, trackIndex) => nodesForTrack(track).forEach((node, nodeIndex) => {
  const type = Object.keys(eventNames).find((name) => node.classList.contains(name)) || "event";
  node.tabIndex = trackIndex === 0 && nodeIndex === 0 ? 0 : -1;
  if (node.tagName !== "BUTTON") node.setAttribute("role", "button");
  node.setAttribute("aria-label", `${eventNames[type]} · ${trackIndex + 1}. idővonal · ${nodeIndex + 1}. pont`);
  node.addEventListener("focus", () => {
    document.querySelectorAll(".track > .keyboard-current").forEach((item) => item.classList.remove("keyboard-current"));
    node.classList.add("keyboard-current");
  });
  node.addEventListener("keydown", (event) => {
    let target;
    if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
      const row = nodesForTrack(track); const delta = event.key === "ArrowRight" ? 1 : -1;
      target = row[(row.indexOf(node) + delta + row.length) % row.length];
    } else if (event.key === "ArrowUp" || event.key === "ArrowDown") {
      const delta = event.key === "ArrowDown" ? 1 : -1; const nextTrack = timelineTracks[(trackIndex + delta + timelineTracks.length) % timelineTracks.length];
      const nextRow = nodesForTrack(nextTrack); target = nextRow[Math.min(nodeIndex, nextRow.length - 1)];
    }
    if (target) { event.preventDefault(); node.tabIndex = -1; target.tabIndex = 0; target.focus(); }
  });
}));
