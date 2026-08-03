const roomDetails = {
  atrium: ["Átrium", "Készen áll", "KÖZPONTI KÖZÖSSÉGI TÉR", "A rendszer találkozási, áttekintési és beszélgetési tere.", ["Fényasztal · Áttekintés", "Társalgópad · Beszélgetés", "Címerpanel · Munkamenet", "Értesítősín · Figyelmek"]],
  studio: ["Stúdió", "3 döntés vár", "KÖZÖS MUNKATÉR", "Projektek, feladatok és jóváhagyások együttműködési tere.", ["Rajzasztal · Projektek", "Feladatfiókok · Feladatok", "Pecsételt szekrény · Jóváhagyások", "Terminál · Aktív munka"]],
  library: ["Könyvtár", "Ellenőrzött", "KÖZÖS TUDÁSTÉR", "Ellenőrzött memória, tudás és képességek áttekinthető csarnoka.", ["Polcrendszer · Tudás", "Archív fiókok · Memória", "Katalógus · Képességek", "Olvasóasztal · Bizonyíték"]],
  observatory: ["Obszervatórium", "Stabil", "KÖZÖS MEGFIGYELŐTÉR", "Rendszerállapotok, monitorok és események panoramikus tere.", ["Jelablak · Monitorok", "Eseménytávcső · Aktivitás", "Riasztólencse · Figyelmek", "Konzol · Összehasonlítás"]],
  gateway: ["Kapcsolati Csarnok", "Engedélyköteles", "KÖZÖS KAPCSOLATI TÉR", "Integrációk, AI-szolgáltatók és látható adatútvonalak csarnoka.", ["Útvonaltérkép · Integrációk", "Provider terminálok · AI", "Kapupanel · Kapcsolat", "Forgókapu · Engedély"]],
  workshop: ["Műhely", "Helyi", "KÖZÖS ALKOTÓTÉR", "Beállítások, témák és személyes felületi eszközök moduláris tere.", ["Anyagfal · Témák", "Tipográfiafiók · Betűméret", "Fénypult · Színvilág", "Hangszerrács · Válaszhang"]],
  garage: ["Garázs", "Kapcsolódásra kész", "KÖZÖS TECHNIKAI TÉR", "Eszközök, távoli platformok, járművek és automatizálási végpontok tere.", ["Járműállások · Mobilitás", "Eszközszekrények · Platformok", "Töltőfal · Energia", "Munkapad · Automatizálás"]],
  machine: ["Gépház", "Védett rendszerállapot", "VÉDETT KÖZÖS RENDSZERTÉR", "A Core, infrastruktúra, erőforrások és szolgáltatások ellenőrizhető gépészeti tere.", ["Core-kamra · Állapot", "Gépsorok · Infrastruktúra", "Műszerek · Erőforrások", "Policy széf · Jogosultság"]],
  basement: ["Pincearchívum", "Védett hozzáférés", "MEGVILÁGÍTOTT MÉLYARCHÍVUM", "Biztonsági mentések, hosszú távú naplók, verziók és karanténba tett elemek ellenőrzött tere.", ["Archív polcok · Hosszú táv", "Mentésszéf · Visszaállítás", "Verziófiókok · Előzmények", "Karanténablak · Elkülönített elemek"]]
};
const floorPlan = document.querySelector(".floor-plan");
const roomScene = document.querySelector(".room-scene");
const returnButton = document.querySelector(".atrium-return");
let cameraTimer;

document.querySelectorAll("[data-room]").forEach((room) => room.addEventListener("click", () => {
  document.querySelectorAll("[data-room]").forEach((item) => item.classList.toggle("selected", item === room));
  const [name, state, kicker, description, functions] = roomDetails[room.dataset.room];
  document.querySelector(".room-inspector h2").textContent = name;
  document.querySelector(".room-state b").textContent = state;
  document.querySelector("[data-scene-kicker]").textContent = kicker;
  document.querySelector("[data-scene-title]").textContent = name;
  document.querySelector("[data-scene-description]").textContent = description;
  document.querySelector("[data-scene-functions]").innerHTML = functions.map((item) => `<button type="button">${item}<i>›</i></button>`).join("");
  floorPlan.dataset.cameraTarget = room.dataset.room;
  floorPlan.classList.add("camera-moving");
  window.clearTimeout(cameraTimer);
  cameraTimer = window.setTimeout(() => {
    floorPlan.hidden = true; roomScene.hidden = false; roomScene.dataset.room = room.dataset.room; returnButton.hidden = false;
  }, window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 560);
}));

returnButton.addEventListener("click", () => {
  window.clearTimeout(cameraTimer); roomScene.hidden = true; floorPlan.hidden = false; floorPlan.classList.remove("camera-moving"); delete floorPlan.dataset.cameraTarget; returnButton.hidden = true;
  document.querySelector('[data-room="atrium"]').focus();
});
