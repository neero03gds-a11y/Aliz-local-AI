const spaces = {
  "all-is-one": ["ALL-is-One", "Központi holografikus jelenlét és beszédállapot.", ["Beszélgetés", "Aktuális állapot", "Teljes átirat"]],
  capabilities: ["KÉPESSÉGEK", "Emeleti, csak olvasható képességkatalógus.", ["Kommunikáció", "Alkalmazásvezérlés", "Dokumentumkezelés", "Önálló automatizálás"]],
  relationships: ["KAPCSOLATOK", "Emeleti kapcsolati galéria.", ["Kapcsolatok", "Adatutak", "Integrációk"]],
  agents: ["ÜGYNÖKÖK", "Ügynökök koordinációs terme.", ["Ügynökök", "Feladatkiosztás", "Jogosultságok"]],
  tools: ["ESZKÖZÖK", "Személyre szabási és beállítási műhely.", ["Témák", "Tipográfia", "Fény és szín", "Mozgás", "Hang", "Beállítások"]],
  "ai-providers": ["AI-SZOLGÁLTATÓK", "AI-szolgáltatók szerverterme.", ["Szolgáltatók", "Modellek", "Alapértelmezett modell és adatút", "Szolgáltatói állapot"]],
  automation: ["AUTOMATIZÁLÁS", "Automatizálási garázs és munkapad.", ["Automatizálások", "Ütemezések", "Jóváhagyások"]],
  security: ["BIZTONSÁG", "Falba épített védett biztonsági széf.", ["Szabályzat", "Engedélyek", "Biztonsági állapot"]],
  storage: ["TÁRHELY", "Pincei tárhely és megőrzési rendszer.", ["Tárhely", "Mentések", "Verziók", "Megőrzés"]],
  "system-environment": ["RENDSZERKÖRNYEZET", "Emeleti rendszergaléria.", ["Rendszerkörnyezet", "Erőforrások", "Szolgáltatások"]]
};
const inspector = document.querySelector(".space-inspector");
const scene = document.querySelector(".living-scene");
const cameraReturn = document.querySelector(".camera-return");
const roomEntry = document.querySelector(".room-entry");
const aiProvidersRoom = document.querySelector('[data-room-view="ai-providers"]');
const capabilitiesRoom = document.querySelector('[data-room-view="capabilities"]');
const toolsRoom = document.querySelector('[data-room-view="tools"]');
const agentsRoom = document.querySelector('[data-room-view="agents"]');
const automationRoom = document.querySelector('[data-room-view="automation"]');
const relationshipsRoom = document.querySelector('[data-room-view="relationships"]');
const systemEnvironmentRoom = document.querySelector('[data-room-view="system-environment"]');
const storageRoom = document.querySelector('[data-room-view="storage"]');
const securityRoom = document.querySelector('[data-room-view="security"]');
const allIsOneRoom = document.querySelector('[data-room-view="all-is-one"]');
const mainMenuRoom = document.querySelector('[data-room-view="main-menu"]');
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
    } else if (button.dataset.space === "tools") {
      toolsRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => toolsRoom.classList.add("room-visible"));
      toolsRoom.querySelector(".tool-themes").focus();
    } else if (button.dataset.space === "agents") {
      agentsRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => agentsRoom.classList.add("room-visible"));
      agentsRoom.querySelector(".agent-status-wall").focus();
    } else if (button.dataset.space === "automation") {
      automationRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => automationRoom.classList.add("room-visible"));
      automationRoom.querySelector(".automation-rack").focus();
    } else if (button.dataset.space === "relationships") {
      relationshipsRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => relationshipsRoom.classList.add("room-visible"));
      relationshipsRoom.querySelector(".relationship-integrations").focus();
    } else if (button.dataset.space === "system-environment") {
      systemEnvironmentRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => systemEnvironmentRoom.classList.add("room-visible"));
      systemEnvironmentRoom.querySelector(".system-resources").focus();
    } else if (button.dataset.space === "storage") {
      storageRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => storageRoom.classList.add("room-visible"));
      storageRoom.querySelector(".storage-archive").focus();
    } else if (button.dataset.space === "security") {
      securityRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => securityRoom.classList.add("room-visible"));
      securityRoom.querySelector(".security-policy").focus();
    } else if (button.dataset.space === "all-is-one") {
      delete allIsOneRoom.dataset.aioRaised;
      allIsOneRoom.hidden = false; scene.classList.add("inside-room");
      requestAnimationFrame(() => allIsOneRoom.classList.add("room-visible"));
      allIsOneRoom.querySelector("[data-aio-prompt] input").focus();
    } else {
      roomEntry.querySelector("[data-room-entry-title]").textContent = title; roomEntry.hidden = false; roomEntry.querySelector("[data-room-workspace]").focus();
    }
  }, delay);
}));
document.querySelector("[data-navigation-room='main-menu']").addEventListener("click",(event)=>{
  activeSpace=event.currentTarget;scene.dataset.cameraTarget="main-menu";scene.classList.add("camera-transition");
  const delay=window.matchMedia("(prefers-reduced-motion: reduce)").matches?0:520;
  window.setTimeout(()=>{cameraReturn.hidden=false;mainMenuRoom.hidden=false;scene.classList.add("inside-room");requestAnimationFrame(()=>mainMenuRoom.classList.add("room-visible"));mainMenuRoom.querySelector("[data-nav-target]").focus()},delay);
});
document.querySelectorAll("[data-nav-target]").forEach((button) => button.addEventListener("click", () => {
  const target=button.dataset.navTarget;returnToAtrium();
  if (target === "conversation") { document.querySelector(".chat input").focus(); return; }
  requestAnimationFrame(()=>document.querySelector(`[data-space="${target}"]`)?.click());
}));
roomEntry.querySelector("[data-room-workspace]").addEventListener("click",()=>{inspector.dataset.minimized="false";inspector.hidden=false;roomEntry.hidden=true;inspector.querySelector("[data-close]").focus()});
function returnToAtrium(){inspector.hidden=true;roomEntry.hidden=true;cameraReturn.hidden=true;aiProvidersRoom.querySelector(".digital-screen").hidden=true;delete aiProvidersRoom.dataset.screenFocus;aiProvidersRoom.classList.remove("room-visible");aiProvidersRoom.hidden=true;capabilitiesRoom.querySelector(".book-reader").hidden=true;capabilitiesRoom.classList.remove("room-visible","book-moving");delete capabilitiesRoom.dataset.bookOrigin;capabilitiesRoom.hidden=true;toolsRoom.querySelector(".tool-surface").hidden=true;toolsRoom.classList.remove("room-visible","drawer-moving");delete toolsRoom.dataset.toolFocus;toolsRoom.hidden=true;agentsRoom.querySelector(".agent-surface").hidden=true;agentsRoom.classList.remove("room-visible","artifact-moving");delete agentsRoom.dataset.agentFocus;agentsRoom.hidden=true;automationRoom.querySelector(".automation-surface").hidden=true;automationRoom.classList.remove("room-visible","artifact-moving");delete automationRoom.dataset.automationFocus;automationRoom.hidden=true;relationshipsRoom.querySelector(".relationship-surface").hidden=true;relationshipsRoom.classList.remove("room-visible","artifact-moving");delete relationshipsRoom.dataset.relationshipFocus;relationshipsRoom.hidden=true;systemEnvironmentRoom.querySelector(".system-surface").hidden=true;systemEnvironmentRoom.classList.remove("room-visible","artifact-moving");delete systemEnvironmentRoom.dataset.systemFocus;systemEnvironmentRoom.hidden=true;storageRoom.querySelector(".storage-surface").hidden=true;storageRoom.classList.remove("room-visible");delete storageRoom.dataset.storageFocus;storageRoom.hidden=true;securityRoom.querySelector(".security-surface").hidden=true;securityRoom.classList.remove("room-visible");delete securityRoom.dataset.securityFocus;securityRoom.hidden=true;allIsOneRoom.querySelector(".aio-surface").hidden=true;allIsOneRoom.classList.remove("room-visible");delete allIsOneRoom.dataset.aioFocus;allIsOneRoom.hidden=true;mainMenuRoom.classList.remove("room-visible");mainMenuRoom.hidden=true;scene.classList.remove("camera-transition","inside-room");delete scene.dataset.cameraTarget;activeSpace?.focus()}
inspector.querySelector("[data-close]").addEventListener("click",()=>{if(scene.classList.contains("inside-room")){inspector.hidden=true}else{returnToAtrium()}});cameraReturn.addEventListener("click",returnToAtrium);document.addEventListener("keydown",event=>{if(event.key==="Escape"&&!inspector.hidden){if(scene.classList.contains("inside-room")){inspector.hidden=true}else{returnToAtrium()}}});

const contextPreviews = {
  clock: ["ÓRABEÁLLÍTÁSOK", [["HELYI IDŐ", "14:32", "Europe/Budapest · 24 órás formátum"], ["IDŐZÍTŐK", "Nincs aktív időzítő", "Ébresztések és világórák innen érhetők el."]]],
  calendar: ["NAPTÁR", [["MA", "2026. augusztus 4., kedd", "A napi események és feladatok idővonala."], ["KÖVETKEZŐ", "Nincs ELŐNÉZET-esemény", "A kanonikus naptáradatot az integrált rendszer adja."]]],
  location: ["HELY", [["AKTUÁLIS HELY", "Budapest", "Magyarország · Europe/Budapest"], ["HELYSZOLGÁLTATÁS", "Felhasználó által vezérelt", "A pontos hely csak külön engedéllyel használható."]]],
  weather: ["IDŐJÁRÁS", [["MOST", "26 °C · derült", "Hőérzet 26 °C · gyenge légmozgás"], ["ELŐREJELZÉS", "ELŐNÉZET", "Az élő időjárásadatot a kanonikus szolgáltatás tölti be."]]]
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
    digitalScreen.querySelector("[data-digital-title]").textContent = surface;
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
  window.setTimeout(() => { bookReader.querySelector("[data-book-title]").textContent = title; bookReader.querySelector("[data-book-menu]").innerHTML = capabilityBooks[title].map((item) => `<button type="button">${item}</button>`).join(""); bookReader.hidden = false; capabilitiesRoom.classList.remove("book-moving"); bookReader.querySelector("[data-book-menu] button").focus(); }, delay);
}));
bookReader.querySelector("[data-book-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;bookReader.querySelectorAll("[data-book-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");bookReader.querySelector("[data-book-selection]").textContent=button.textContent});
bookReader.querySelector("[data-book-back]").addEventListener("click",()=>{bookReader.hidden=true;delete capabilitiesRoom.dataset.bookOrigin;capabilitiesRoom.querySelector(".shelf-installed").focus()});

const toolMenus = {
  "Témák": ["Téma kiválasztása", "Téma hozzáadása", "Saját témák", "Témaprofilok"],
  "Tipográfia": ["Betűcsalád", "Betűméret", "Betűvastagság", "Sorköz", "Felületi sűrűség"],
  "Fény és szín": ["Színvilág", "Kontraszt", "Áttetszőség", "Fényerő", "Színvakbarát profil"],
  "Mozgás": ["Teljes mozgás", "Csökkentett mozgás", "Statikus mód", "Átmenetek sebessége"],
  "Hang": ["Válaszhang", "macOS rendszerhangok", "Beszédtempó", "Hangerő", "Visszajelző hangok"],
  "Beállítások": ["Nyelv és régió", "Dátum és idő", "Akadálymentesség", "Layout", "Alaphelyzet"]
};
const toolSurface = toolsRoom.querySelector(".tool-surface");
toolsRoom.querySelectorAll("[data-tool-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.toolObject;
  toolsRoom.dataset.toolFocus = title;
  toolsRoom.classList.add("drawer-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => {
    toolSurface.dataset.kind = object.dataset.toolKind;
    toolSurface.querySelector("[data-tool-title]").textContent = title;
    toolSurface.querySelector("[data-tool-menu]").innerHTML = toolMenus[title].map((item) => `<button type="button">${item}</button>`).join("");
    toolSurface.querySelector("[data-tool-selection]").textContent = "Válassz egy lehetőséget";
    toolSurface.hidden = false;
    toolsRoom.classList.remove("drawer-moving");
    toolSurface.querySelector("[data-tool-menu] button").focus();
  }, delay);
}));
toolSurface.querySelector("[data-tool-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;toolSurface.querySelectorAll("[data-tool-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");toolSurface.querySelector("[data-tool-selection]").textContent=button.textContent});
toolSurface.querySelector("[data-tool-back]").addEventListener("click",()=>{toolSurface.hidden=true;const title=toolsRoom.dataset.toolFocus;delete toolsRoom.dataset.toolFocus;(toolsRoom.querySelector(`[data-tool-object="${title}"]`)||toolsRoom.querySelector(".tool-themes")).focus()});

const agentMenus = {
  "Ügynökök": ["Összes ügynök", "Aktív", "Várakozó", "Blokkolt", "Állapot részletei"],
  "Feladatkiosztás": ["Aktív feladatok", "Kiosztási sor", "Prioritások", "Függőségek", "Átadási állapot"],
  "Jogosultságok": ["Jogosultsági állapot", "Kért engedélyek", "Korlátozások", "Jóváhagyási előzmények"]
};
const agentSurface = agentsRoom.querySelector(".agent-surface");
agentsRoom.querySelectorAll("[data-agent-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.agentObject;
  agentsRoom.dataset.agentFocus = title;
  agentsRoom.classList.add("artifact-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => {
    agentSurface.dataset.kind = object.dataset.agentSurface;
    agentSurface.querySelector("[data-agent-title]").textContent = title;
    agentSurface.querySelector("[data-agent-menu]").innerHTML = agentMenus[title].map((item) => `<button type="button">${item}</button>`).join("");
    agentSurface.querySelector("[data-agent-selection]").textContent = "Válassz egy nézetet";
    agentSurface.hidden = false;
    agentsRoom.classList.remove("artifact-moving");
    agentSurface.querySelector("[data-agent-menu] button").focus();
  }, delay);
}));
agentSurface.querySelector("[data-agent-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;agentSurface.querySelectorAll("[data-agent-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");agentSurface.querySelector("[data-agent-selection]").textContent=button.textContent});
agentSurface.querySelector("[data-agent-back]").addEventListener("click",()=>{agentSurface.hidden=true;const title=agentsRoom.dataset.agentFocus;delete agentsRoom.dataset.agentFocus;(agentsRoom.querySelector(`[data-agent-object="${title}"]`)||agentsRoom.querySelector(".agent-status-wall")).focus()});

const automationMenus = {
  "Automatizálások": ["Összes automatizálás", "Aktív", "Szüneteltetett", "Futási állapot", "Futási előzmények"],
  "Ütemezések": ["Következő futások", "Naptárnézet", "Időzítési szabályok", "Eseményindítók", "Időzóna"],
  "Jóváhagyások": ["Jóváhagyásra vár", "Engedélyezett", "Elutasított", "Kockázati szint", "Jóváhagyási előzmények"]
};
const automationSurface = automationRoom.querySelector(".automation-surface");
automationRoom.querySelectorAll("[data-automation-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.automationObject;
  automationRoom.dataset.automationFocus = title;
  automationRoom.classList.add("artifact-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => {
    automationSurface.dataset.kind = object.dataset.automationSurface;
    automationSurface.querySelector("[data-automation-title]").textContent = title;
    automationSurface.querySelector("[data-automation-menu]").innerHTML = automationMenus[title].map((item) => `<button type="button">${item}</button>`).join("");
    automationSurface.querySelector("[data-automation-selection]").textContent = "Válassz egy nézetet";
    automationSurface.hidden = false;
    automationRoom.classList.remove("artifact-moving");
    automationSurface.querySelector("[data-automation-menu] button").focus();
  }, delay);
}));
automationSurface.querySelector("[data-automation-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;automationSurface.querySelectorAll("[data-automation-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");automationSurface.querySelector("[data-automation-selection]").textContent=button.textContent});
automationSurface.querySelector("[data-automation-back]").addEventListener("click",()=>{automationSurface.hidden=true;const title=automationRoom.dataset.automationFocus;delete automationRoom.dataset.automationFocus;(automationRoom.querySelector(`[data-automation-object="${title}"]`)||automationRoom.querySelector(".automation-rack")).focus()});

const relationshipMenus = {
  "Integrációk": ["Összes integráció", "Kapcsolt szolgáltatások", "Helyi kapcsolatok", "Külső kapcsolatok", "Kapcsolati állapot"],
  "Kapcsolati térkép": ["Aktív adatútvonalak", "Kapcsolati topológia", "Hálózati állapot", "Adatforrások", "Eseményútvonalak"],
  "Programok és eszközök": ["Kapcsolt programok", "Regisztrált eszközök", "Platformkapcsolatok", "Távoli vezérlés", "Elérhetőségi állapot"],
  "Jogosultságok": ["Kapcsolati engedélyek", "Adathozzáférések", "Kért jogosultságok", "Korlátozások", "Jóváhagyási előzmények"]
};
const relationshipSurface = relationshipsRoom.querySelector(".relationship-surface");
relationshipsRoom.querySelectorAll("[data-relationship-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.relationshipObject;
  relationshipsRoom.dataset.relationshipFocus = title;
  relationshipsRoom.classList.add("artifact-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => {
    relationshipSurface.dataset.kind = object.dataset.relationshipSurface;
    relationshipSurface.querySelector("[data-relationship-title]").textContent = title;
    relationshipSurface.querySelector("[data-relationship-menu]").innerHTML = relationshipMenus[title].map((item) => `<button type="button">${item}</button>`).join("");
    relationshipSurface.querySelector("[data-relationship-selection]").textContent = "Válassz egy nézetet";
    relationshipSurface.hidden = false;
    relationshipsRoom.classList.remove("artifact-moving");
    relationshipSurface.querySelector("[data-relationship-menu] button").focus();
  }, delay);
}));
relationshipSurface.querySelector("[data-relationship-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;relationshipSurface.querySelectorAll("[data-relationship-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");relationshipSurface.querySelector("[data-relationship-selection]").textContent=button.textContent});
relationshipSurface.querySelector("[data-relationship-back]").addEventListener("click",()=>{relationshipSurface.hidden=true;const title=relationshipsRoom.dataset.relationshipFocus;delete relationshipsRoom.dataset.relationshipFocus;(relationshipsRoom.querySelector(`[data-relationship-object="${title}"]`)||relationshipsRoom.querySelector(".relationship-integrations")).focus()});

const systemMenus = {
  "Erőforrások": ["Processzor", "Memória", "Tárhely", "Hálózat", "Energiaállapot"],
  "Rendszerállapot": ["Általános állapot", "Platformállapot", "Kapcsolati állapot", "Biztonsági állapot", "Adatfrissesség"],
  "Monitorok": ["Rendszerfigyelés", "Folyamatfigyelés", "Hálózatfigyelés", "Események", "Riasztások"],
  "Szolgáltatások": ["Összes szolgáltatás", "Aktív szolgáltatások", "Leállított szolgáltatások", "Függőségek", "Szolgáltatási események"],
  "Diagnosztika": ["Gyors ellenőrzés", "Rendszernaplók", "Hibák", "Teljesítményvizsgálat", "Diagnosztikai jelentés"]
};
const systemSurface = systemEnvironmentRoom.querySelector(".system-surface");
systemEnvironmentRoom.querySelectorAll("[data-system-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.systemObject;
  systemEnvironmentRoom.dataset.systemFocus = title;
  systemEnvironmentRoom.classList.add("artifact-moving");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => {
    systemSurface.dataset.kind = object.dataset.systemSurface;
    systemSurface.querySelector("[data-system-title]").textContent = title;
    systemSurface.querySelector("[data-system-menu]").innerHTML = systemMenus[title].map((item) => `<button type="button">${item}</button>`).join("");
    systemSurface.querySelector("[data-system-selection]").textContent = "Válassz egy nézetet";
    systemSurface.hidden = false;
    systemEnvironmentRoom.classList.remove("artifact-moving");
    systemSurface.querySelector("[data-system-menu] button").focus();
  }, delay);
}));
systemSurface.querySelector("[data-system-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;systemSurface.querySelectorAll("[data-system-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");systemSurface.querySelector("[data-system-selection]").textContent=button.textContent});
systemSurface.querySelector("[data-system-back]").addEventListener("click",()=>{systemSurface.hidden=true;const title=systemEnvironmentRoom.dataset.systemFocus;delete systemEnvironmentRoom.dataset.systemFocus;(systemEnvironmentRoom.querySelector(`[data-system-object="${title}"]`)||systemEnvironmentRoom.querySelector(".system-resources")).focus()});

const storageMenus = {
  "Archívum": ["Archív állományok", "Dátum szerinti nézet", "Forrás szerinti nézet", "Tulajdonos", "Archív állapot"],
  "Mentések": ["Visszaállítási pontok", "Legutóbbi mentések", "Ellenőrzött mentések", "Elavult mentések", "Mentési állapot"],
  "Verziók": ["Verzióelőzmények", "Összehasonlítás", "Változási jegyzék", "Forráslánc", "Visszaállíthatóság"],
  "Megőrzés": ["Megőrzési szabályok", "Lejáratok", "Tulajdonosi vezérlés", "Törlési javaslatok", "Védett elemek"],
  "Naplók": ["Eseménynapló", "Műveleti napló", "Hozzáférési napló", "Hibajegyzék", "Eredet és bizonyíték"],
  "Karantén": ["Elkülönített elemek", "Elkülönítés oka", "Forrás", "Feloldási jogosultság", "Vizsgálati állapot"],
  "Helyreállítás": ["Helyreállítási javaslat", "Célállapot", "Érintett elemek", "Kockázatok", "Jóváhagyási állapot"]
};
const storageSurface = storageRoom.querySelector(".storage-surface");
storageRoom.querySelectorAll("[data-storage-object]").forEach((object) => object.addEventListener("click", () => {
  const title = object.dataset.storageObject; storageRoom.dataset.storageFocus = title;
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 620;
  window.setTimeout(() => { storageSurface.querySelector("[data-storage-title]").textContent=title; storageSurface.querySelector("[data-storage-menu]").innerHTML=storageMenus[title].map((item)=>`<button type="button">${item}</button>`).join(""); storageSurface.querySelector("[data-storage-selection]").textContent="Válassz egy nézetet"; storageSurface.hidden=false; storageSurface.querySelector("[data-storage-menu] button").focus(); },delay);
}));
storageSurface.querySelector("[data-storage-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;storageSurface.querySelectorAll("[data-storage-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");storageSurface.querySelector("[data-storage-selection]").textContent=button.textContent});
storageSurface.querySelector("[data-storage-back]").addEventListener("click",()=>{storageSurface.hidden=true;const title=storageRoom.dataset.storageFocus;delete storageRoom.dataset.storageFocus;(storageRoom.querySelector(`[data-storage-object="${title}"]`)||storageRoom.querySelector(".storage-archive")).focus()});

const securityMenus={"Szabályzat":["Aktív szabályok","Műveleti korlátok","Adatkezelési szabályok","Kockázati szintek","Szabályváltozások"],"Engedélyek":["Engedélyállapot","Kért engedélyek","Jóváhagyásra vár","Korlátozott műveletek","Engedélyelőzmények"],"Adatvédelem":["Adatkezelési profil","Helyi adatút","Külső adatátadás","Személyes adatok","Megőrzési korlátok"],"Auditnapló":["Biztonsági események","Hozzáférési események","Döntési nyomvonal","Szabálysértések","Eredet és időbélyeg"]};
const securitySurface=securityRoom.querySelector(".security-surface");
securityRoom.querySelectorAll("[data-security-object]").forEach((object)=>object.addEventListener("click",()=>{const title=object.dataset.securityObject;securityRoom.dataset.securityFocus=title;const delay=window.matchMedia("(prefers-reduced-motion: reduce)").matches?0:620;window.setTimeout(()=>{securitySurface.querySelector("[data-security-title]").textContent=title;securitySurface.querySelector("[data-security-menu]").innerHTML=securityMenus[title].map((item)=>`<button type="button">${item}</button>`).join("");securitySurface.querySelector("[data-security-selection]").textContent="Válassz egy nézetet";securitySurface.hidden=false;securitySurface.querySelector("[data-security-menu] button").focus()},delay)}));
securitySurface.querySelector("[data-security-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;securitySurface.querySelectorAll("[data-security-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");securitySurface.querySelector("[data-security-selection]").textContent=button.textContent});
securitySurface.querySelector("[data-security-back]").addEventListener("click",()=>{securitySurface.hidden=true;const title=securityRoom.dataset.securityFocus;delete securityRoom.dataset.securityFocus;(securityRoom.querySelector(`[data-security-object="${title}"]`)||securityRoom.querySelector(".security-policy")).focus()});

const aioMenus={"Állapot":["Jelenlegi állapot","Aktív feladat","Kapcsolati állapot","Szolgáltatási állapot","Figyelmet igényel"],"Átirat":["Teljes átirat","Legutóbbi válaszok","Keresés az átiratban","Másolható nézet","Átirat törlési javaslat"],"Munkamenet":["Aktuális cél","Folyamatban","Várakozó lépések","Függőségek","Munkamenet összegzése"]};
const aioSurface=allIsOneRoom.querySelector(".aio-surface");
allIsOneRoom.querySelectorAll("[data-aio-object]").forEach((object)=>object.addEventListener("click",()=>{const title=object.dataset.aioObject;allIsOneRoom.dataset.aioFocus=title;allIsOneRoom.dataset.aioRaised=title;const delay=window.matchMedia("(prefers-reduced-motion: reduce)").matches?0:720;window.setTimeout(()=>{aioSurface.querySelector("[data-aio-title]").textContent=title;aioSurface.querySelector("[data-aio-menu]").innerHTML=aioMenus[title].map((item)=>`<button type="button">${item}</button>`).join("");aioSurface.querySelector("[data-aio-selection]").textContent="Válassz egy nézetet";aioSurface.hidden=false;aioSurface.querySelector("[data-aio-menu] button").focus()},delay)}));
aioSurface.querySelector("[data-aio-menu]").addEventListener("click",(event)=>{const button=event.target.closest("button");if(!button)return;aioSurface.querySelectorAll("[data-aio-menu] button").forEach((item)=>item.removeAttribute("aria-current"));button.setAttribute("aria-current","true");aioSurface.querySelector("[data-aio-selection]").textContent=button.textContent});
aioSurface.querySelector("[data-aio-back]").addEventListener("click",()=>{aioSurface.hidden=true;const title=allIsOneRoom.dataset.aioFocus;delete allIsOneRoom.dataset.aioFocus;delete allIsOneRoom.dataset.aioRaised;(allIsOneRoom.querySelector(`[data-aio-object="${title}"]`)||allIsOneRoom.querySelector("[data-aio-prompt] input")).focus()});
allIsOneRoom.querySelector("[data-aio-prompt]").addEventListener("submit",(event)=>{event.preventDefault();const input=event.currentTarget.querySelector("input");if(!input.value.trim())return;input.value="";allIsOneRoom.querySelector(".aio-state").focus()});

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

const chat = document.querySelector(".chat");
const chatToggle = chat.querySelector("header button");
chatToggle.addEventListener("click",()=>{const collapsed=chat.classList.toggle("collapsed");chatToggle.textContent=collapsed?"‹":"›";chatToggle.dataset.l10nAria=collapsed?"Kommunikációs sáv kinyitása":"Kommunikációs sáv összecsukása";window.LivingLocale?.refresh(chatToggle)});
