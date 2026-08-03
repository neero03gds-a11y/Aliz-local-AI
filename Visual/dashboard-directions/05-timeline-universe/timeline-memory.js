const memoryDetails = {
  dashboard: ["Timeline Universe témaválasztás", "Ellenőrzött", "Forráslánc: 3 / 3 elem"],
  remote: ["Mobil és tablet távoli vezérlés", "Felhasználói kontroll", "Forráslánc: 2 / 2 elem"],
  graph: ["Képességháló átadási csomag", "Ellenőrzött", "Forráslánc: 3 / 3 elem"],
  weather: ["Korábbi időjárási hely", "Hiányos bizonyíték", "Forráslánc: 1 / 3 elem"],
};
const memoryDetailsEn = {
  dashboard: ["Timeline Universe theme selection", "Verified", "Source chain: 3 / 3 items"],
  remote: ["Mobile and tablet remote control", "User controlled", "Source chain: 2 / 2 items"],
  graph: ["Capability graph handoff package", "Verified", "Source chain: 3 / 3 items"],
  weather: ["Previous weather location", "Incomplete evidence", "Source chain: 1 / 3 items"]
};
const activeMemoryDetails = new URLSearchParams(window.location.search).get("lang") === "en" ? memoryDetailsEn : memoryDetails;
document.querySelectorAll("[data-memory]").forEach((item) => item.addEventListener("click", () => {
  document.querySelectorAll("[data-memory]").forEach((entry) => entry.classList.remove("selected")); item.classList.add("selected");
  const [title, state, chain] = activeMemoryDetails[item.dataset.memory];
  document.querySelector(".memory-inspector h2").textContent = title;
  document.querySelector(".evidence-score strong").textContent = state;
  document.querySelector(".evidence-score small").textContent = chain;
}));
