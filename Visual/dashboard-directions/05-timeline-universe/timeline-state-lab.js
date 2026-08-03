const copy = {
  loading: ["⌁", "Az idővonal betöltése…", "A Dashboard ellenőrzi a helyi snapshotot és a források frissességét.", "Helyi adatút", "Megszakítás", "Az előző tartalom nem jelenik meg friss adatként, amíg az ellenőrzés be nem fejeződik."],
  empty: ["○", "Még nincs megjeleníthető esemény", "Ehhez az időszakhoz nem érkezett ellenőrzött rendszeradat.", "Időtartomány módosítása", "Frissítés", "Az üres állapot nem hiba, és nem töltődik fel mintaeseményekkel."],
  stale: ["◇", "Az idővonal elavult", "Az utolsó hiteles snapshot régebbi a megengedett frissességi határnál.", "Utolsó frissítés: 42 perce", "Újrapróbálás", "A meglévő adatok láthatók maradhatnak, de mindenhol elavult jelölést kapnak."],
  offline: ["⌁", "Nincs kapcsolat az adatforrással", "A helyi Dashboard elérhető, de a szükséges rendszerút jelenleg offline.", "Offline mód", "Kapcsolat ellenőrzése", "Csak a már hitelesített helyi adatok olvashatók; új művelet nem indul."],
  error: ["!", "Az idővonal nem tölthető be", "A forrás hibát jelzett. A Dashboard nem helyettesíti az adatot PREVIEW-tartalommal.", "Hibakód: DATA-ROUTE", "Diagnosztika", "A részletes hiba és adatút megnyitható, de végrehajtás csak Core-döntéssel történhet."]
};
const copyEn = {
  loading: ["⌁", "Loading timeline…", "The Dashboard is checking the local snapshot and source freshness.", "Local data path", "Cancel", "Previous content is not shown as fresh until verification completes."],
  empty: ["○", "No events to display yet", "No verified system data arrived for this period.", "Change time range", "Refresh", "An empty state is not an error and is not filled with sample events."],
  stale: ["◇", "The timeline is stale", "The last trusted snapshot is older than the allowed freshness limit.", "Last update: 42 minutes ago", "Retry", "Existing data may remain visible, but every value receives a stale label."],
  offline: ["⌁", "The data source is unavailable", "The local Dashboard is available, but the required system route is offline.", "Offline mode", "Check connection", "Only previously verified local data can be read; no new action starts."],
  error: ["!", "The timeline cannot be loaded", "The source returned an error. The Dashboard does not replace data with PREVIEW content.", "Error code: DATA-ROUTE", "Diagnostics", "The detailed error and data path can be opened, but execution requires a Core decision."]
};
const activeCopy = new URLSearchParams(window.location.search).get("lang") === "en" ? copyEn : copy;
const frame = document.querySelector(".state-frame"), icon = document.querySelector(".state-icon"), title = document.querySelector(".state-message h2"), description = document.querySelector(".state-message p"), actions = document.querySelectorAll(".state-message footer span"), explanation = document.querySelector(".state-frame>aside p");
document.querySelectorAll("[data-state]").forEach((button) => button.addEventListener("click", () => { const state = button.dataset.state, values = activeCopy[state]; document.querySelectorAll("[data-state]").forEach((item) => item.classList.toggle("active", item === button)); frame.className = `state-frame state-${state}`; icon.textContent = values[0]; title.textContent = values[1]; description.textContent = values[2]; actions[0].textContent = values[3]; actions[1].textContent = values[4]; explanation.textContent = values[5]; }));
