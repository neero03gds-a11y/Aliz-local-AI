const visual = document.querySelector(".timeline-visual");
document.querySelectorAll("[data-state]").forEach((button) => button.addEventListener("click", () => {
  document.querySelectorAll("[data-state]").forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
  visual.className = `timeline-visual state-${button.dataset.state}`;
}));
