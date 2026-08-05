const spaces = {
  "all-is-one": ["ALL-is-One", "Központi holografikus jelenlét és beszédállapot.", ["Beszélgetés", "Aktuális állapot", "Teljes átirat"]],
  capabilities: ["CAPABILITIES", "Emeleti, read-only képességkatalógus.", ["Kommunikáció", "Alkalmazásvezérlés", "Dokumentumkezelés", "Önálló automatizálás"]],
  relationships: ["RELATIONSHIPS", "Emeleti kapcsolati galéria.", ["Kapcsolatok", "Adatutak", "Integrációk"]],
  agents: ["AGENTS", "Ügynökök koordinációs terme.", ["Ügynökök", "Feladatkiosztás", "Jogosultságok"]],
  tools: ["TOOLS", "Eszközök és munkafolyamatok műhelye.", ["Eszközök", "Műveletek", "Beállítások"]],
  "ai-providers": ["AI PROVIDERS", "MI-szolgáltatók szerverterme.", ["Szolgáltatók", "Alapértelmezett modell", "Adatút"]],
  automation: ["AUTOMATION", "Automatizálási garázs és munkapad.", ["Automatizálások", "Ütemezések", "Jóváhagyások"]],
  security: ["SECURITY", "Falba épített védett biztonsági széf.", ["Policy", "Engedélyek", "Biztonsági állapot"]],
  storage: ["STORAGE", "Pincei tárhely és megőrzési rendszer.", ["Tárhely", "Mentések", "Verziók", "Megőrzés"]],
  "system-environment": ["SYSTEM ENVIRONMENT", "Emeleti rendszerkörnyezeti galéria.", ["Rendszerkörnyezet", "Erőforrások", "Szolgáltatások"]]
};
const inspector = document.querySelector(".space-inspector");
const scene = document.querySelector(".living-scene");
const cameraReturn = document.querySelector(".camera-return");
const roomEntry = document.querySelector(".room-entry");
const aiProvidersRoom = document.querySelector('[data-room-view="ai-providers"]');
const capabilitiesRoom = document.querySelector('[data-room-view="capabilities"]');
let activeSpace;
document.querySelectorAll("[data-space]").forEach((button) => button.addEventListener("click", () => {
  activeSpace = button; const [title, description, functions] = spaces[button.dataset.space];
  inspector.querySelector("[data-title]").textContent = title;
  inspector.querySelector("[data-description]").textContent = description;
  inspector.querySelector("[data-functions]").innerHTML = functions.map((item) => `<button type="button">${item}<i>›</i></button>`).join("");
  scene.dataset.cameraTarget = button.dataset.space; scene.classList.add("camera-transition");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 520;
  window.setTimeout(() => {
    cameraReturn.hidden = false;
    if (button.dataset.space === "ai-providers") {
      aiProvidersRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => aiProvidersRoom.classList.add("room-visible"));
      aiProvidersRoom.querySelector(".routing-table").focus();
    } else if (button.dataset.space === "capabilities") {
      capabilitiesRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => capabilitiesRoom.classList.add("room-visible"));
      capabilitiesRoom.querySelector(".shelf-installed").focus();
    } else {
      roomEntry.querySelector("[data-room-entry-title]").textContent = title; roomEntry.hidden = false; roomEntry.querySelector("[data-room-workspace]").focus();
    }
  }, delay);
}));
roomEntry.querySelector("[data-room-workspace]").addEventListener("click",()=>{inspector.dataset.minimized="false";inspector.hidden=false;roomEntry.hidden=true;inspector.querySelector("[data-close]").focus()});
function returnToAtrium(){inspector.hidden=true;roomEntry.hidden=true;cameraReturn.hidden=true;aiProvidersRoom.querySelector(".digital-screen").hidden=true;delete aiProvidersRoom.dataset.screenFocus;aiProvidersRoom.classList.remove("room-visible");aiProvidersRoom.hidden=true;capabilitiesRoom.querySelector(".book-reader").hidden=true;capabilitiesRoom.classList.remove("room-visible","book-moving");delete capabilitiesRoom.dataset.bookOrigin;capabilitiesRoom.hidden=true;scene.classList.remove("camera-transition","inside-room");delete scene.dataset.cameraTarget;activeSpace?.focus()}
inspector.querySelector("[data-close]").addEventListener("click",()=>{if(scene.classList.contains("inside-room")){inspector.hidden=true}else{returnToAtrium()}});cameraReturn.addEventListener("click",returnToAtrium);document.addEventListener("keydown",event=>{if(event.key==="Escape"&&!inspector.hidden){if(scene.classList.contains("inside-room")){inspector.hidden=true}else{returnToAtrium()}}});

const contextPreviews = {
  clock: ["ÓRABEÁLLÍTÁS", [["HELYI IDŐ", "14:32", "Europe/Budapest · 24 órás formátum"], ["IDŐZÍTŐK", "Nincs aktív időzítő", "Ébresztések és világórák innen érhetők el."]]],
  calendar: ["NAPTÁR", [["MA", "Augusztus 4., kedd", "A napi események és feladatok idővonala."], ["KÖVETKEZŐ", "Nincs PREVIEW esemény", "A kanonikus naptáradatot az integrált rendszer adja."]]],
  location: ["HELY", [["AKTUÁLIS HELY", "Budapest", "Magyarország · Europe/Budapest"], ["HELYSZOLGÁLTATÁS", "Felhasználó által vezérelt", "A pontos hely csak külön engedéllyel használható."]]],
  weather: ["IDŐJÁRÁS", [["MOST", "26 °C · derült", "Hőérzet 26 °C · gyenge légmozgás"], ["ELŐREJELZÉS", "PREVIEW", "Az élő időjárásadatot a kanonikus szolgáltatás tölti be."]]]
};
const contextWindow = document.querySelector(".context-window");
document.querySelectorAll("[data-context]").forEach((button) => button.addEventListener("click", () => {
  const [title, rows] = contextPreviews[button.dataset.context];
  contextWindow.querySelector("[data-context-title]").textContent = title;
  contextWindow.querySelector("[data-context-content]").innerHTML = rows.map(([label, value, detail]) => `<article><small>${label}</small><strong>${value}</strong><p>${detail}</p></article>`).join("");
  contextWindow.dataset.minimized = "false"; contextWindow.hidden = false;
  contextWindow.querySelector("[data-context-close]").focus();
}));
contextWindow.querySelector("[data-context-close]").addEventListener("click", () => { contextWindow.hidden = true; });
document.addEventListener("keydown", (event) => { if (event.key === "Escape" && !contextWindow.hidden) contextWindow.hidden = true; });

const providerSurfaceMenus = {
  "Szolgáltatók": ["OpenAI", "Anthropic", "Google", "Helyi szolgáltatók", "Új szolgáltató hozzáadása"],
  "Modellek": ["Elérhető modellek", "Képességek és korlátok", "Kontextusméret", "Költségprofil", "Modellteszt"],
  "Alapértelmezett modell és adatút": ["Alapértelmezett provider", "Alapértelmezett modell", "Feladattípus szerinti útvonal", "Tartalék útvonal", "Tartós mentés"],
  "Szolgáltatói állapot": ["Kapcsolati állapot", "Válaszidő", "Használati keret", "Hibák és események", "Adatvédelmi útvonal"]
};
const digitalScreen = aiProvidersRoom.querySelector(".digital-screen");
aiProvidersRoom.querySelectorAll("[data-room-object]").forEach((object) => object.addEventListener("click", () => {
  const surface = object.dataset.roomObject;
  aiProvidersRoom.dataset.screenFocus = surface;
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 580;
  window.setTimeout(() => {
    digitalScreen.querySelector("[data-digital-title]").textContent = surface.toUpperCase();
    digitalScreen.querySelector("[data-digital-menu]").innerHTML = providerSurfaceMenus[surface].map((item) => `<button type="button">${item}</button>`).join("");
    digitalScreen.querySelector("[data-digital-selection]").textContent = "Válassz egy funkciót";
    digitalScreen.hidden = false;
    digitalScreen.querySelector("[data-digital-menu] button").focus();
  }, delay);
}));
digitalScreen.querySelector("[data-screen-back]").addEventListener("click",()=>{digitalScreen.hidden=true;delete aiProvidersRoom.dataset.screenFocus;aiProvidersRoom.querySelector(".routing-table").focus()});
digitalScreen.querySelector("[data-digital-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;digitalScreen.querySelectorAll("[data-digital-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");digitalScreen.querySelector("[data-digital-selection]").textContent=button.textContent});

const capabilityBooks = {
  "Kommunikáció": ["Állapot: Elérhető", "Érettség: Érett", "Függőség: Helyi UI", "Függőség: Szolgáltató"],
  "Alkalmazásvezérlés": ["Állapot: Korlátozott", "Érettség: Fejlődő", "Függőség: Platform", "Függőség: Szabály"],
  "Dokumentumkezelés": ["Állapot: Elérhető", "Érettség: Érett", "Függőség: Képesség", "Függőség: Tárhely"],
  "Önálló automatizálás": ["Állapot: Hiányzó", "Érettség: Tervezett", "Függőség: Áttekintés", "Függőség: Ütemező"]
};
const bookReader = capabilitiesRoom.querySelector(".book-reader");
capabilitiesRoom.querySelectorAll("[data-book]").forEach((shelf) => shelf.addEventListener("click", () => {
  const title = shelf.dataset.book; capabilitiesRoom.dataset.bookOrigin = title; capabilitiesRoom.classList.add("book-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 680;
  window.setTimeout(() => { bookReader.querySelector("[data-book-title]").textContent = title.toUpperCase(); bookReader.querySelector("[data-book-menu]").innerHTML = capabilityBooks[title].map((item) => `<button type="button">${item}</button>`).join(""); bookReader.hidden = false; capabilitiesRoom.classList.remove("book-moving"); bookReader.querySelector("[data-book-menu] button").focus(); }, delay);
}));
bookReader.querySelector("[data-book-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;bookReader.querySelectorAll("[data-book-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");bookReader.querySelector("[data-book-selection]").textContent=button.textContent});
bookReader.querySelector("[data-book-back]").addEventListener("click",()=>{bookReader.hidden=true;delete capabilitiesRoom.dataset.bookOrigin;capabilitiesRoom.querySelector(".shelf-installed").focus()});

const windowShelf = document.querySelector(".window-shelf");
const shelfItems = windowShelf.querySelector("[data-window-shelf-items]");
const managedWindows = [...document.querySelectorAll(".managed-window")];
let topWindowLayer = 30;
function windowLabel(win) { return win.querySelector("h1,h2")?.textContent || "ABLAK"; }
function focusManagedWindow(win) { win.style.zIndex = String(++topWindowLayer); }
function refreshShelf() {
  const minimized = managedWindows.filter((win) => win.dataset.minimized === "true");
  windowShelf.hidden = minimized.length === 0;
  shelfItems.innerHTML = minimized.map((win) => `<button type="button" data-window-restore="${win.dataset.windowId}">${windowLabel(win)}</button>`).join("");
}
managedWindows.forEach((win) => {
  win.addEventListener("pointerdown", () => focusManagedWindow(win));
  win.querySelector("[data-window-minimize]").addEventListener("click", () => { win.dataset.minimized = "true"; win.hidden = true; refreshShelf(); });
  win.querySelector("[data-window-dock]").addEventListener("click", () => {
    const next = win.classList.contains("window-docked-right") ? "left" : "right";
    win.classList.remove("window-docked-left", "window-docked-right");
    win.classList.add(`window-docked-${next}`);
    win.style.removeProperty("transform");
  });
  const handle = win.querySelector("[data-window-drag]");
  handle.addEventListener("pointerdown", (event) => {
    if (event.target.closest("button")) return;
    win.classList.remove("window-docked-left", "window-docked-right");
    const rect = win.getBoundingClientRect(); const offsetX = event.clientX - rect.left; const offsetY = event.clientY - rect.top;
    handle.setPointerCapture(event.pointerId);
    const move = (moveEvent) => { win.style.left = `${Math.max(0, Math.min(innerWidth - win.offsetWidth, moveEvent.clientX - offsetX))}px`; win.style.top = `${Math.max(0, Math.min(innerHeight - 50, moveEvent.clientY - offsetY))}px`; win.style.right = "auto"; };
    const end = () => { handle.removeEventListener("pointermove", move); handle.removeEventListener("pointerup", end); };
    handle.addEventListener("pointermove", move); handle.addEventListener("pointerup", end);
  });
});
shelfItems.addEventListener("click", (event) => {
  const button = event.target.closest("[data-window-restore]"); if (!button) return;
  const win = managedWindows.find((item) => item.dataset.windowId === button.dataset.windowRestore);
  win.dataset.minimized = "false"; win.hidden = false; focusManagedWindow(win); refreshShelf();
});
