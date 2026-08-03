const utilityTabs = [...document.querySelectorAll("[data-utility-tab]")];
const utilityPanels = [...document.querySelectorAll("[data-utility-panel]")];

function selectUtility(name, focusPanel = false) {
  utilityTabs.forEach((tab) => tab.classList.toggle("active", tab.dataset.utilityTab === name));
  utilityPanels.forEach((panel) => {
    const active = panel.dataset.utilityPanel === name;
    panel.hidden = !active;
    panel.classList.toggle("active", active);
    if (active && focusPanel) panel.querySelector("button, select, input")?.focus();
  });
}

utilityTabs.forEach((tab) => tab.addEventListener("click", () => selectUtility(tab.dataset.utilityTab, true)));
document.querySelectorAll(".switch").forEach((button) => button.addEventListener("click", () => {
  button.setAttribute("aria-pressed", button.getAttribute("aria-pressed") === "true" ? "false" : "true");
}));

document.querySelector("[data-font-size]")?.addEventListener("input", (event) => {
  const value = event.currentTarget.value;
  const english = new URLSearchParams(window.location.search).get("lang") === "en";
  const sizeName = english ? (value > 110 ? "Large" : value < 100 ? "Compact" : "Normal") : (value > 110 ? "Nagy" : value < 100 ? "Kompakt" : "Normál");
  document.querySelector("[data-font-value]").textContent = `${value}% · ${sizeName}`;
});

document.querySelectorAll(".theme-card:not(.add)").forEach((card) => card.addEventListener("click", () => {
  document.querySelectorAll(".theme-card").forEach((item) => item.classList.remove("selected"));
  card.classList.add("selected");
}));
