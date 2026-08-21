(()=>{
"use strict";
const world=document.querySelector(".quiet-world");
const requestedTextScale=new URLSearchParams(window.location.search).get("textScale");
if(["130","150","200"].includes(requestedTextScale))world.dataset.textScale=requestedTextScale;
const workspace=document.querySelector("[data-workspace-surface]");
const projectsVertical=document.querySelector("[data-projects-vertical]");
const genericWorkspace=document.querySelector("[data-generic-workspace]");
const contextLayer=document.querySelector("[data-context-layer]");
const search=document.querySelector("[data-search]");
const widget=document.querySelector("[data-widget]");
const dialog=document.querySelector("[data-intent-dialog]");
let workspaceTrigger=null,contextTrigger=null;
const layeredSurfaces=[workspace,contextLayer,search,widget].filter(Boolean);
let windowLayerSequence=60;

function surfaceIsVisible(surface){return !surface.hidden&&getComputedStyle(surface).display!=="none"}
function syncWindowLayerSignals(){
  const host=document.querySelector("[data-edge-workspaces]");
  if(!host)return;
  host.querySelectorAll("[data-window-surface]").forEach(signal=>signal.remove());
  world.dataset.visibleWindowCount=String(layeredSurfaces.filter(surfaceIsVisible).length);
}
function activateWindow(surface){
  if(!surface||!surfaceIsVisible(surface))return;
  windowLayerSequence+=1;
  for(const candidate of layeredSurfaces){
    const active=candidate===surface;
    candidate.dataset.windowActive=String(active);
    candidate.removeAttribute("inert");
    candidate.removeAttribute("aria-hidden");
  }
  surface.dataset.windowLayer=String(windowLayerSequence);
  surface.style.zIndex=String(windowLayerSequence);
  world.dataset.activeWindow=surface===workspace?"workspace":surface===contextLayer?"context":surface===search?"search":"widget";
  syncWindowLayerSignals();
}
function activateTopVisible(excluded=null){
  const candidates=layeredSurfaces.filter(surface=>surface!==excluded&&surfaceIsVisible(surface));
  const top=candidates.sort((first,second)=>Number(second.dataset.windowLayer||getComputedStyle(second).zIndex||0)-Number(first.dataset.windowLayer||getComputedStyle(first).zIndex||0))[0];
  if(top)activateWindow(top);else{world.dataset.activeWindow="none";syncWindowLayerSignals()}
}
for(const surface of layeredSurfaces){
  surface.addEventListener("pointerdown",()=>activateWindow(surface),true);
  surface.addEventListener("focusin",()=>activateWindow(surface));
}

const workspaceNamesByLocale={hu:{focus:"Aktuális fókusz",projects:"Feladatok és projektek",memory:"Memória és tudás",system:"Rendszerállapot",approvals:"Jóváhagyások",ai:"AI-szolgáltatók",capabilities:"Képességek és kapcsolatok",owner:"Tulajdonos és folytonosság",activity:"Értesítések és aktivitás",appearance:"Megjelenés és személyre szabás"},en:{focus:"Current focus",projects:"Tasks and projects",memory:"Memory and knowledge",system:"System status",approvals:"Approvals",ai:"AI providers",capabilities:"Capabilities and connections",owner:"Owner and continuity",activity:"Notifications and activity",appearance:"Appearance and personalization"}};
const workspaceNames=()=>workspaceNamesByLocale[world.dataset.locale]||workspaceNamesByLocale.hu;
const genericDetailsByLocale={hu:{focus:"Az aktuális szándék és a következő érdemi lépés.",memory:"Ellenőrzött tények, döntések, eredet és megőrzés.",system:"Core, biztonság, platform és kapcsolat — kizárólag igazolt forrásból.",approvals:"Műveleti szerződés és biztonsági döntési út.",ai:"Helyi és távoli szolgáltatók elkülönített adatútja.",capabilities:"Képességek, eszközök, integrációk és engedélyek.",owner:"Identitás, munkamenet, bizalom és eszközfolytonosság.",activity:"Időrendi események és figyelmet kérő változások.",appearance:"Fény, kontraszt, szöveg, mozgás, hang és beszéd."},en:{focus:"The current intent and its next meaningful step.",memory:"Verified facts, decisions, provenance and retention.",system:"Core, security, platform and connection — only from verified sources.",approvals:"Operation contract and security decision path.",ai:"Separated data paths for local and remote providers.",capabilities:"Capabilities, tools, integrations and permissions.",owner:"Identity, session, trust and device continuity.",activity:"Chronological events and changes requiring attention.",appearance:"Light, contrast, text, motion, audio and speech."}};
const genericContentByLocale={
  hu:{
    focus:{items:["Aktív szándék és kapcsolódó munkakörnyezet.","Következő érdemi lépés és figyelmi jelzések.","A kommunikációs felületből indítható PREVIEW-kérés."],actions:["Fókusz részletei","Következő lépés"]},
    memory:{items:["Ellenőrzött emlékek és rögzített döntések.","Eredet, megőrzés és hozzáférési határ.","Felhasználó által kontrollált memóriaút."],actions:["Memória áttekintése","Eredet megtekintése"]},
    system:{items:["Helyi rendszerállapot és rendelkezésre állás.","Biztonsági, kapcsolat- és platformjelzések.","Minden érték kizárólag PREVIEW, nincs Core-adat."],actions:["Állapot részletei","Kapcsolatok áttekintése"]},
    approvals:{items:["Függőben lévő műveleti jóváhagyások.","Kockázati és döntési szerződés PREVIEW-nézetben.","Végrehajtás és Policy-kapcsolat nincs bekötve."],actions:["Jóváhagyási út","Döntési előzmények"]},
    ai:{items:["Alapértelmezett szolgáltató és modell későbbi beállítási pontja.","Helyi és távoli adatút elkülönítve jelenik meg.","Provider- vagy modellválasztó nem kerül a Widgetbe."],actions:["Szolgáltatók áttekintése","Alapértelmezés előnézete"]},
    capabilities:{items:["Képességek, eszközök és integrációs jogosultságok.","Eredet, állapot és függőségi viszonyok.","Aktív képesség csak hiteles Core-snapshotból jelölhető."],actions:["Képességháló","Függőségek"]},
    owner:{items:["Tulajdonos, munkamenet és eszközfolytonosság.","Identitási és bizalmi jelzések.","Hitelesítési állítás nincs, ez helyi PREVIEW."],actions:["Munkamenet részletei","Folytonosság"]},
    activity:{items:["Időrendi események és figyelmet kérő változások.","Rendszer-, projekt- és jóváhagyási jelzések.","Az értesítések helyi, mintaszerű adatok."],actions:["Aktivitási napló","Értesítési szabályok"]},
    appearance:{items:["Fénytörési színvilág, kontraszt és szövegméret.","Mozgás, hang és beszéd megjelenítési beállításai.","Egyéni témaprofil későbbi, helyi PREVIEW-belépési pontja."],actions:["Megjelenés beállítása","Akadálymentesség"]}
  },
  en:{
    focus:{items:["Active intent and its related workspace.","Next meaningful step and attention signals.","A local PREVIEW request can start from communication."],actions:["Focus details","Next step"]},
    memory:{items:["Verified memories and recorded decisions.","Provenance, retention and access boundary.","A user-controlled memory path."],actions:["Review memory","View provenance"]},
    system:{items:["Local system state and availability.","Security, connection and platform signals.","All values are PREVIEW-only; there is no Core data."],actions:["State details","Review connections"]},
    approvals:{items:["Pending operational approvals.","Risk and decision contract in PREVIEW view.","Execution and Policy are not connected."],actions:["Approval path","Decision history"]},
    ai:{items:["Future default provider and model configuration point.","Local and remote data paths remain separated.","Provider and model selection never appears in the Widget."],actions:["Review providers","Preview default"]},
    capabilities:{items:["Capabilities, tools and integration permissions.","Provenance, state and dependency relations.","An active capability needs a verified Core snapshot."],actions:["Capability graph","Dependencies"]},
    owner:{items:["Owner, session and device continuity.","Identity and trust signals.","No authentication state is asserted; this is local PREVIEW."],actions:["Session details","Continuity"]},
    activity:{items:["Chronological events and changes requiring attention.","System, project and approval signals.","Notifications are local sample data."],actions:["Activity log","Notification rules"]},
    appearance:{items:["Refraction palette, contrast and text size.","Motion, audio and speech presentation preferences.","A later local PREVIEW entry point for custom profiles."],actions:["Adjust appearance","Accessibility"]}
  }
};
const projectDataByLocale={hu:{quiet:{title:"Önálló vizuális héj",state:"Folyamatban · 68%",next:"Navigáció és kommunikáció ellenőrzése",owner:"Visual-Codi",dependency:"Személyes vizuális elfogadás",progress:68},cognition:{title:"Szemantikus állapotmodell",state:"Tervezett · 24%",next:"Állapot- és eredetszerződés",owner:"Cognition-Codi",dependency:"Kanonikus döntés",progress:24},platform:{title:"Integrációs ellenőrzés",state:"Szünetel · 41%",next:"Visual World elfogadása után",owner:"Mac-Codi",dependency:"Platformadapter-határ",progress:41}},en:{quiet:{title:"Independent visual shell",state:"In progress · 68%",next:"Review navigation and communication",owner:"Visual-Codi",dependency:"Personal visual review",progress:68},cognition:{title:"Semantic state model",state:"Planned · 24%",next:"State and provenance contract",owner:"Cognition-Codi",dependency:"Canonical decision",progress:24},platform:{title:"Integration review",state:"Paused · 41%",next:"After Visual World acceptance",owner:"Mac-Codi",dependency:"Platform adapter boundary",progress:41}}};
const projectData=()=>projectDataByLocale[world.dataset.locale]||projectDataByLocale.hu;
const uiCopy={
  hu:{quiet:"Csendes nézet",ready:"A rendszer készen áll.",readyDetail:"Nincs függőben lévő jóváhagyás.",reveal:"Aktuális munka felfedése",writing:"Írás",dictating:"Diktálás",conversation:"Beszélgetés",help:"Miben segíthetek?",placeholder:"Írd le a szándékodat…",send:"Elküldés",search:"Keresés",searchPlaceholder:"Keress funkciót vagy műveletet…",contrast:"Erős kontraszt",motion:"Csökkentett mozgás",collapse:"Visszacsukás",close:"Bezárás",previewSummary:"Egy feladat aktív, két projekt figyelmet igényel.",prepared:"Előkészített vizuális tartomány · PREVIEW"},
  en:{quiet:"Quiet view",ready:"The system is ready.",readyDetail:"No approval is pending.",reveal:"Reveal current work",writing:"Writing",dictating:"Dictation",conversation:"Conversation",help:"How can I help?",placeholder:"Describe your intent…",send:"Send",search:"Search",searchPlaceholder:"Search for a function or action…",contrast:"High contrast",motion:"Reduced motion",collapse:"Collapse",close:"Close",previewSummary:"One task is active; two projects need attention.",prepared:"Prepared visual domain · PREVIEW"}
};
const worldStateCopy={hu:{idle:"Nyugalom",dictating:"Diktálás",conversation:"Beszélgetés",processing:"Feldolgozás",speaking:"Válasz",warning:"Figyelem"},en:{idle:"Idle",dictating:"Dictating",conversation:"Conversation",processing:"Processing",speaking:"Speaking",warning:"Attention"}};
const verticalCopy={hu:{current:"AKTUÁLIS LÉPÉS",state:"Állapot",next:"Következő",owner:"Felelős",dependency:"Függőség",updated:"Frissítve",open:"Feladat megnyitása",pause:"Szüneteltetési szándék",activity:"Aktivitás",flow:"Feladatút",steps:["Saját kompozíció","Navigáció és mozgásrendszer","Kommunikációs út","Vizuális összehasonlítás"],generic:"FUNKCIÓTARTOMÁNY",genericButton:"Feladatok vertikum megnyitása",contextClose:"Kontextus bezárása",searchClose:"Bezárás",widgetPlaceholder:"Kérdezz vagy adj utasítást…"},en:{current:"CURRENT STEP",state:"Status",next:"Next",owner:"Owner",dependency:"Dependency",updated:"Updated",open:"Open task",pause:"Pause intent",activity:"Activity",flow:"Task path",steps:["Own composition","Navigation and motion","Communication path","Visual comparison"],generic:"FUNCTION DOMAIN",genericButton:"Open Tasks vertical",contextClose:"Close context",searchClose:"Close",widgetPlaceholder:"Ask or give an instruction…"}};
const supplementCopy={hu:{streamStatus:["Folyamatban · 68%","Tervezett","Szünetel"],streamDetail:["Visual World prototípus","Szemantikus állapotmodell","Integrációs ellenőrzés"],projects:"Projektek",progress:"Projekt készültsége",updatedNow:"PREVIEW · most",collapseAria:"Munkafelület visszacsukása",closeAria:"Munkafelület bezárása"},en:{streamStatus:["In progress · 68%","Planned","Paused"],streamDetail:["Visual World prototype","Semantic state model","Integration review"],projects:"Projects",progress:"Project completion",updatedNow:"PREVIEW · now",collapseAria:"Collapse workspace",closeAria:"Close workspace"}};
const semanticCopy={
  hu:{skip:"Ugrás a tartalomhoz",environment:"Környezeti információk",brand:"Quiet Intelligence téma és megjelenés",currentView:"Aktuális nézet",local:"Helyi",windowGroup:"Ablakkezelési szándékok",minimize:"Minimalizálás",maximize:"Teljes méret",windowClose:"Bezárás",visualSpace:"Quiet Intelligence vizuális tér",openSystem:"Rendszerállapot megnyitása",navigation:"Fő funkciók",preview:"PREVIEW · HELYI VIZUÁLIS ADAT",collapsed:"Visszacsukott aktív munkafelületek",communication:"Kommunikáció",send:"Kérés elküldése",contextPreview:"PREVIEW · FORRÁS NINCS BEKÖTVE",intentPreview:"PREVIEW · MŰVELETI SZÁNDÉK",intentClose:"Értem",searchOpen:"Gyorskereső megnyitása",searchRegion:"Gyorskereső",searchInput:"Funkció keresése",a11y:"Hozzáférhetőségi előnézet",you:"Te",assistant:"ALL-is-One",response:"A kérés helyi vizuális előnézetben megjelent. Végrehajtás és Core-kapcsolat nincs.",projectIntent:"A szándék vizuálisan rögzítve. A prototípus nem kapcsolódik Core-, Policy- vagy végrehajtási réteghez, ezért művelet nem történt.",windowIntent:"Platformablak-művelet nincs bekötve. Ez kizárólag vizuális szándék-előnézet."},
  en:{skip:"Skip to content",environment:"Environmental information",brand:"Quiet Intelligence theme and appearance",currentView:"Current view",local:"Local",windowGroup:"Window management intents",minimize:"Minimize",maximize:"Full size",windowClose:"Close",visualSpace:"Quiet Intelligence visual space",openSystem:"Open system status",navigation:"Main functions",preview:"PREVIEW · LOCAL VISUAL DATA",collapsed:"Collapsed active workspaces",communication:"Communication",send:"Send request",contextPreview:"PREVIEW · SOURCE NOT CONNECTED",intentPreview:"PREVIEW · OPERATION INTENT",intentClose:"Understood",searchOpen:"Open quick search",searchRegion:"Quick search",searchInput:"Search functions",a11y:"Accessibility preview",you:"You",assistant:"ALL-is-One",response:"The request appeared in the local visual preview. No action ran and Core is not connected.",projectIntent:"The intent was recorded visually. The prototype is not connected to Core, Policy or execution layers, so no action occurred.",windowIntent:"The platform window action is not connected. This is a visual intent preview only."}
};

function renderGenericWorkspace(id){const locale=world.dataset.locale;const content=(genericContentByLocale[locale]||genericContentByLocale.hu)[id];const details=(genericDetailsByLocale[locale]||genericDetailsByLocale.hu)[id];const items=document.querySelector("[data-generic-items]");const actions=document.querySelector("[data-generic-actions]");document.querySelector("[data-generic-title]").textContent=workspaceNames()[id]||id;document.querySelector("[data-generic-detail]").textContent=details||"PREVIEW";items.replaceChildren(...(content?.items||[]).map(text=>{const item=document.createElement("li");item.textContent=text;return item}));actions.replaceChildren(...(content?.actions||[]).map(label=>{const button=document.createElement("button");button.type="button";button.dataset.genericAction=label;button.textContent=label;return button}))}
function openWorkspace(id,trigger){const copy=uiCopy[world.dataset.locale];const names=workspaceNames();workspaceTrigger=trigger||document.activeElement;world.dataset.workspace=id;workspace.hidden=false;activateWindow(workspace);document.querySelector("[data-workspace-title]").textContent=names[id]||id;if(id==="projects"){projectsVertical.hidden=false;genericWorkspace.hidden=true;document.querySelector("[data-workspace-summary]").textContent=copy.previewSummary}else{projectsVertical.hidden=true;genericWorkspace.hidden=false;document.querySelector("[data-workspace-summary]").textContent=copy.prepared;renderGenericWorkspace(id)}requestAnimationFrame(()=>document.querySelector("[data-workspace-title]").focus())}
function closeWorkspace(collapse=false){const name=workspaceNames()[world.dataset.workspace];if(collapse&&name){const edge=document.createElement("button");edge.type="button";edge.className="edge-signal";edge.dataset.edgeWorkspace=world.dataset.workspace;edge.innerHTML=`<span>${name}</span>`;edge.addEventListener("click",()=>{openWorkspace(edge.dataset.edgeWorkspace,edge);edge.remove()});document.querySelector("[data-edge-workspaces]").append(edge)}world.dataset.workspace="none";workspace.hidden=true;workspace.dataset.windowActive="false";activateTopVisible(workspace);workspaceTrigger?.focus()}
document.querySelectorAll("[data-open-workspace]").forEach(button=>button.addEventListener("click",()=>openWorkspace(button.dataset.openWorkspace,button)));
document.querySelector("[data-collapse-workspace]").addEventListener("click",()=>closeWorkspace(true));
document.querySelector("[data-close-workspace]").addEventListener("click",()=>closeWorkspace(false));
document.querySelector("[data-return-projects]").addEventListener("click",event=>openWorkspace("projects",event.currentTarget));
document.querySelector("[data-generic-actions]").addEventListener("click",event=>{const action=event.target.closest("[data-generic-action]");if(!action)return;document.querySelector("[data-intent-title]").textContent=action.textContent;document.querySelector("[data-intent-body]").textContent=semanticCopy[world.dataset.locale].projectIntent;dialog.showModal()});

function renderProject(id){const data=projectData()[id];document.querySelector("[data-project-title]").textContent=data.title;document.querySelector("[data-project-state]").textContent=data.state;document.querySelector("[data-project-next]").textContent=data.next;document.querySelector("[data-project-owner]").textContent=data.owner;document.querySelector("[data-project-dependency]").textContent=data.dependency;const progress=document.querySelector(".project-progress");progress.setAttribute("aria-valuenow",data.progress);progress.querySelector("i").style.width=`${data.progress}%`}
document.querySelectorAll("[data-project]").forEach(button=>button.addEventListener("click",()=>{document.querySelectorAll("[data-project]").forEach(node=>{node.classList.remove("active");node.removeAttribute("aria-current")});button.classList.add("active");button.setAttribute("aria-current","true");renderProject(button.dataset.project)}));
document.querySelectorAll("[data-project-action]").forEach(button=>button.addEventListener("click",()=>{document.querySelector("[data-intent-title]").textContent=button.textContent;document.querySelector("[data-intent-body]").textContent=semanticCopy[world.dataset.locale].projectIntent;dialog.showModal()}));

const contextsByLocale={hu:{calendar:["Dátum és naptár","2026. augusztus 10., hétfő. Eseményadat nincs bekötve."],weather:["Hely és időjárás","Budapest · 24 °C. A megjelenített érték PREVIEW."],time:["Idő","09:42 · Europe/Budapest. Platformadapter nincs bekötve."],connection:["Kapcsolat és adatút","Helyi PREVIEW állapot. LAN-, Wi-Fi-, VPN- és távoli adatok nem élők."],owner:["Tulajdonos és munkamenet","Gábor · helyi PREVIEW munkamenet. Hitelesítési állítás nincs."],appearance:["Megjelenés","Quiet Intelligence · erős kontraszt és csökkentett mozgás helyben kipróbálható."]},en:{calendar:["Date and calendar","Monday, August 10, 2026. Calendar events are not connected."],weather:["Location and weather","Budapest · 24 °C. The displayed value is PREVIEW data."],time:["Time","09:42 · Europe/Budapest. No platform adapter is connected."],connection:["Connection and data path","Local PREVIEW status. LAN, Wi-Fi, VPN and remote data are not live."],owner:["Owner and session","Gábor · local PREVIEW session. No authentication state is asserted."],appearance:["Appearance","Quiet Intelligence · high contrast and reduced motion can be previewed locally."]}};
function renderContext(id){const contexts=contextsByLocale[world.dataset.locale]||contextsByLocale.hu;const [title,body]=contexts[id];document.querySelector("[data-context-title]").textContent=title;document.querySelector("[data-context-body]").textContent=body}
document.querySelectorAll("[data-context]").forEach(button=>button.addEventListener("click",()=>{contextTrigger=button;renderContext(button.dataset.context);contextLayer.hidden=false;activateWindow(contextLayer);requestAnimationFrame(()=>document.querySelector("[data-context-title]").focus())}));
document.querySelector("[data-close-context]").addEventListener("click",()=>{contextLayer.hidden=true;contextLayer.dataset.windowActive="false";activateTopVisible(contextLayer);contextTrigger?.focus()});

let worldStateTimers=[];
function selectedWorldState(){const mode=document.querySelector("[data-mode].active")?.dataset.mode||"writing";return mode==="writing"?"idle":mode}
function setWorldState(state){const locale=world.dataset.locale||"hu";const label=(worldStateCopy[locale]||worldStateCopy.hu)[state]||state;world.dataset.worldState=state;document.querySelector("[data-world-state-label]").textContent=label;document.querySelector(".trademark-entity").setAttribute("aria-label",locale==="en"?`Quiet Intelligence folded light form, ${label.toLowerCase()} preview state`:`Quiet Intelligence hajtott fényforma, ${label.toLowerCase()} előnézeti állapot`)}
document.querySelectorAll("[data-mode]").forEach(button=>button.addEventListener("click",()=>{document.querySelectorAll("[data-mode]").forEach(item=>{item.classList.remove("active");item.setAttribute("aria-pressed","false")});button.classList.add("active");button.setAttribute("aria-pressed","true");worldStateTimers.forEach(clearTimeout);worldStateTimers=[];setWorldState(selectedWorldState());document.querySelector("[data-communication-status]").textContent=`${button.textContent} · vizuális PREVIEW`}));
document.querySelector("[data-compose]").addEventListener("submit",event=>{event.preventDefault();const input=event.currentTarget.querySelector("textarea");if(!input.value.trim())return;const history=document.querySelector("[data-history]");const copy=semanticCopy[world.dataset.locale];history.hidden=false;history.insertAdjacentHTML("beforeend",`<p><strong>${copy.you}</strong> ${escapeHtml(input.value.trim())}</p><p><strong>${copy.assistant}</strong> ${copy.response}</p>`);input.value="";worldStateTimers.forEach(clearTimeout);worldStateTimers=[];setWorldState("processing");worldStateTimers.push(setTimeout(()=>setWorldState("speaking"),700));worldStateTimers.push(setTimeout(()=>setWorldState(selectedWorldState()),1600))});
function escapeHtml(value){const span=document.createElement("span");span.textContent=value;return span.innerHTML}

const widgetRecall=document.querySelector("[data-widget-recall]");
const widgetHistory=document.querySelector("[data-widget-history]");
const widgetQuickMenu=document.querySelector("[data-widget-quick-menu]");
const widgetStatus=document.querySelector("[data-widget-status]");
const widgetToggle=document.querySelector("[data-widget-toggle]");
const widgetStorageKey="quiet-intelligence-widget-v13";
const widgetCopy={
  hu:{idle:"Nyugalom · helyi PREVIEW",working:"Feldolgozás · helyi PREVIEW",speaking:"Válasz · helyi PREVIEW",paused:"Szüneteltetve · PREVIEW",sleep:"Alvó mód · PREVIEW",ready:"A Widget helyi vizuális előnézetben készen áll.",response:"A kérés megjelent a helyi PREVIEW-adatútban. Core/Gateway nincs bekötve.",writing:"Írás",dictating:"Diktálás",conversation:"Beszélgetés",pin:"Mindig látható",history:"Előzmények",dockLeft:"Dokkolás balra",dockRight:"Dokkolás jobbra",pauseAction:"Szüneteltetés",sleepAction:"Alvó mód",hide:"Teljes elrejtés",close:"Widget bezárása",you:"Te",assistant:"ALL-is-One",quickMenu:"Widget gyorsmenü",modeGroup:"Kommunikációs mód",requestLabel:"Gyors kérés",sendLabel:"Kérés elküldése",openDashboard:"Dashboard visszanyitása",collapse:"Widget oldalra csukása",recall:"Quiet Intelligence Widget visszahozása"},
  en:{idle:"Idle · local PREVIEW",working:"Working · local PREVIEW",speaking:"Speaking · local PREVIEW",paused:"Paused · PREVIEW",sleep:"Sleep mode · PREVIEW",ready:"The Widget is ready in local visual preview.",response:"The request appeared on the local PREVIEW path. Core/Gateway is not connected.",writing:"Writing",dictating:"Dictation",conversation:"Conversation",pin:"Always visible",history:"History",dockLeft:"Dock left",dockRight:"Dock right",pauseAction:"Pause",sleepAction:"Sleep mode",hide:"Hide completely",close:"Close Widget",you:"You",assistant:"ALL-is-One",quickMenu:"Widget quick menu",modeGroup:"Communication mode",requestLabel:"Quick request",sendLabel:"Send request",openDashboard:"Reopen Dashboard",collapse:"Collapse Widget to the side",recall:"Restore Quiet Intelligence Widget"}
};
let widgetTimers=[];

function readWidgetState(){try{return JSON.parse(localStorage.getItem(widgetStorageKey)||"{}")||{}}catch{return {}}}
function writeWidgetState(patch){const next={...readWidgetState(),...patch};try{localStorage.setItem(widgetStorageKey,JSON.stringify(next))}catch{}return next}
function setWidgetStatus(state){widget.dataset.widgetState=state;widgetStatus.textContent=(widgetCopy[world.dataset.locale]||widgetCopy.hu)[state]}
function clearWidgetRestControls(){document.querySelector("[data-widget-action='pause']").setAttribute("aria-pressed","false");document.querySelector("[data-widget-action='sleep']").setAttribute("aria-pressed","false")}
function showWidget(){world.classList.add("widget-mode");widget.classList.remove("edge-only");widget.hidden=false;widgetRecall.hidden=true;widgetToggle.setAttribute("aria-expanded","true");activateWindow(widget);requestAnimationFrame(()=>document.querySelector("[data-widget-open]").focus())}
function hideWidgetCompletely(){widget.hidden=true;widget.dataset.windowActive="false";widgetRecall.hidden=false;widgetQuickMenu.hidden=true;document.querySelector("[data-widget-quick-toggle]").setAttribute("aria-expanded","false");activateTopVisible(widget)}
function reopenDashboard(){const pinned=widget.classList.contains("widget-pinned");world.classList.remove("widget-mode");widget.hidden=!pinned;widgetRecall.hidden=true;widgetToggle.setAttribute("aria-expanded",String(pinned));if(pinned)activateWindow(widget);else activateTopVisible(widget);widgetToggle.focus()}
function appendWidgetMessage(author,message){widgetHistory.insertAdjacentHTML("beforeend",`<p><strong>${escapeHtml(author)}</strong><span> ${escapeHtml(message)}</span></p>`);widgetHistory.hidden=false;widgetHistory.scrollTop=widgetHistory.scrollHeight}

widgetToggle.addEventListener("click",showWidget);
document.querySelector("[data-widget-open]").addEventListener("click",reopenDashboard);
document.querySelector("[data-widget-close]").addEventListener("click",()=>widget.classList.toggle("edge-only"));
widgetRecall.addEventListener("click",showWidget);
document.querySelector("[data-widget-quick-toggle]").addEventListener("click",event=>{const expanded=event.currentTarget.getAttribute("aria-expanded")!=="true";event.currentTarget.setAttribute("aria-expanded",String(expanded));widgetQuickMenu.hidden=!expanded});

document.querySelectorAll("[data-widget-mode]").forEach(button=>button.addEventListener("click",()=>{document.querySelectorAll("[data-widget-mode]").forEach(item=>{item.classList.toggle("active",item===button);item.setAttribute("aria-pressed",String(item===button))});clearWidgetRestControls();setWidgetStatus(button.dataset.widgetMode==="writing"?"idle":button.dataset.widgetMode==="dictating"?"working":"speaking")}));
document.querySelector("[data-widget-compose]").addEventListener("submit",event=>{event.preventDefault();const input=event.currentTarget.querySelector("input");const value=input.value.trim();if(!value||["paused","sleep"].includes(widget.dataset.widgetState))return;const copy=widgetCopy[world.dataset.locale]||widgetCopy.hu;appendWidgetMessage(copy.you,value);input.value="";widgetTimers.forEach(clearTimeout);widgetTimers=[];setWidgetStatus("working");widgetTimers.push(setTimeout(()=>{appendWidgetMessage(copy.assistant,copy.response);setWidgetStatus("speaking");widgetTimers.push(setTimeout(()=>setWidgetStatus("idle"),900))},650))});

document.querySelectorAll("[data-widget-action]").forEach(button=>button.addEventListener("click",()=>{
  const action=button.dataset.widgetAction;
  if(action==="pin"){const active=widget.classList.toggle("widget-pinned");button.setAttribute("aria-pressed",String(active));writeWidgetState({pinned:active})}
  if(action==="history"){const visible=!widgetHistory.hidden;widgetHistory.hidden=visible;button.setAttribute("aria-pressed",String(!visible))}
  if(action==="dock-left"||action==="dock-right"){const dock=action==="dock-left"?"left":"right";widget.dataset.widgetDock=dock;widget.classList.remove("edge-only");writeWidgetState({dock})}
  if(action==="pause"){const active=button.getAttribute("aria-pressed")!=="true";clearWidgetRestControls();button.setAttribute("aria-pressed",String(active));setWidgetStatus(active?"paused":"idle")}
  if(action==="sleep"){const active=button.getAttribute("aria-pressed")!=="true";clearWidgetRestControls();button.setAttribute("aria-pressed",String(active));setWidgetStatus(active?"sleep":"idle")}
  if(action==="hide"||action==="close")hideWidgetCompletely();
  if(!["pin","history"].includes(action)){widgetQuickMenu.hidden=true;document.querySelector("[data-widget-quick-toggle]").setAttribute("aria-expanded","false")}
}));

const widgetDragHandle=document.querySelector("[data-widget-drag-handle]");
widgetDragHandle.addEventListener("pointerdown",event=>{
  if(event.target.closest("button,input"))return;
  event.preventDefault();
  const rect=widget.getBoundingClientRect();
  const start={x:event.clientX,y:event.clientY,left:rect.left,top:rect.top};
  widget.style.setProperty("--widget-x",`${rect.left}px`);widget.style.setProperty("--widget-y",`${rect.top}px`);
  widget.dataset.widgetDock="free";widget.classList.remove("edge-only");
  const move=moveEvent=>{const left=Math.max(8,Math.min(window.innerWidth-widget.offsetWidth-8,start.left+moveEvent.clientX-start.x));const top=Math.max(8,Math.min(window.innerHeight-widget.offsetHeight-8,start.top+moveEvent.clientY-start.y));widget.style.setProperty("--widget-x",`${left}px`);widget.style.setProperty("--widget-y",`${top}px`)};
  const end=()=>{window.removeEventListener("pointermove",move,true);window.removeEventListener("pointerup",end,true);window.removeEventListener("pointercancel",end,true);writeWidgetState({dock:"free",x:widget.style.getPropertyValue("--widget-x"),y:widget.style.getPropertyValue("--widget-y")})};
  window.addEventListener("pointermove",move,true);window.addEventListener("pointerup",end,true);window.addEventListener("pointercancel",end,true);
});

const savedWidget=readWidgetState();
if(["left","right","free"].includes(savedWidget.dock))widget.dataset.widgetDock=savedWidget.dock;
if(savedWidget.x)widget.style.setProperty("--widget-x",savedWidget.x);
if(savedWidget.y)widget.style.setProperty("--widget-y",savedWidget.y);
if(savedWidget.pinned){widget.classList.add("widget-pinned");document.querySelector("[data-widget-action='pin']").setAttribute("aria-pressed","true")}
localizeWidget(world.dataset.locale);

function renderSearch(query=""){const target=document.querySelector("[data-search-results]");const normalized=query.toLocaleLowerCase(world.dataset.locale);target.innerHTML=Object.entries(workspaceNames()).filter(([,name])=>name.toLocaleLowerCase(world.dataset.locale).includes(normalized)).map(([id,name])=>`<button class="search-result" type="button" data-search-workspace="${id}">${name}<small> · PREVIEW</small></button>`).join("");target.querySelectorAll("button").forEach(button=>button.addEventListener("click",()=>{search.hidden=true;openWorkspace(button.dataset.searchWorkspace,document.querySelector("[data-search-open]"))}))}
function openSearch(){search.hidden=false;renderSearch();activateWindow(search);requestAnimationFrame(()=>document.querySelector("[data-search-input]").focus())}
function closeSearch(){search.hidden=true;search.dataset.windowActive="false";activateTopVisible(search);document.querySelector("[data-search-open]").focus()}
document.querySelector("[data-search-open]").addEventListener("click",openSearch);document.querySelector("[data-search-close]").addEventListener("click",closeSearch);document.querySelector("[data-search-input]").addEventListener("input",event=>renderSearch(event.target.value));
document.addEventListener("keydown",event=>{if((event.metaKey||event.ctrlKey)&&event.key.toLowerCase()==="k"){event.preventDefault();openSearch()}if(event.key==="Escape"){if(!search.hidden)closeSearch();else if(!contextLayer.hidden){contextLayer.hidden=true;contextLayer.dataset.windowActive="false";activateTopVisible(contextLayer);contextTrigger?.focus()}else if(world.dataset.workspace!=="none")closeWorkspace(false)}});

document.querySelector("[data-contrast-toggle]").addEventListener("click",event=>{const active=world.classList.toggle("high-contrast");event.currentTarget.setAttribute("aria-pressed",String(active))});
document.querySelector("[data-motion-toggle]").addEventListener("click",event=>{const active=world.classList.toggle("reduce-motion");event.currentTarget.setAttribute("aria-pressed",String(active))});
function localizeSupplement(locale){const copy=supplementCopy[locale];document.querySelector("[data-i18n='date']").textContent=locale==="en"?"Monday, August 10, 2026":"2026. augusztus 10., hétfő";document.querySelectorAll("[data-project]").forEach((node,index)=>{node.querySelector("small").textContent=copy.streamStatus[index];node.querySelector("em").textContent=copy.streamDetail[index]});document.querySelector(".project-stream").setAttribute("aria-label",copy.projects);document.querySelector(".project-progress").setAttribute("aria-label",copy.progress);document.querySelector("[data-project-state]").closest("dl").querySelector("div:last-child dd").textContent=copy.updatedNow;document.querySelector("[data-collapse-workspace]").setAttribute("aria-label",copy.collapseAria);document.querySelector("[data-close-workspace]").setAttribute("aria-label",copy.closeAria);const activeProject=document.querySelector("[data-project].active")?.dataset.project||"quiet";renderProject(activeProject)}
function localizeWidget(locale){const copy=widgetCopy[locale]||widgetCopy.hu;document.querySelectorAll("[data-widget-mode]").forEach(button=>button.textContent=copy[button.dataset.widgetMode]);document.querySelector("[data-widget-compose] input").placeholder=verticalCopy[locale].widgetPlaceholder;document.querySelector("[data-widget-ready]").textContent=` ${copy.ready}`;document.querySelector("[data-widget-quick-toggle]").setAttribute("aria-label",copy.quickMenu);document.querySelector("[data-widget-modes-label]").setAttribute("aria-label",copy.modeGroup);document.querySelector("[data-widget-request]").setAttribute("aria-label",copy.requestLabel);document.querySelector("[data-widget-send]").setAttribute("aria-label",copy.sendLabel);document.querySelector("[data-widget-open]").setAttribute("aria-label",copy.openDashboard);document.querySelector("[data-widget-close]").setAttribute("aria-label",copy.collapse);document.querySelector("[data-widget-recall]").setAttribute("aria-label",copy.recall);for(const [action,key] of [["pin","pin"],["history","history"],["dock-left","dockLeft"],["dock-right","dockRight"],["pause","pauseAction"],["sleep","sleepAction"],["hide","hide"],["close","close"]])document.querySelector(`[data-widget-action='${action}']`).textContent=copy[key];setWidgetStatus(widget.dataset.widgetState||"idle")}
function applySemanticLocale(locale){
  const copy=semanticCopy[locale]||semanticCopy.hu;
  document.querySelector(".skip-link").textContent=copy.skip;
  document.querySelector(".environment-header").setAttribute("aria-label",copy.environment);
  document.querySelector(".brand-trigger").setAttribute("aria-label",copy.brand);
  document.querySelector(".quiet-mode").setAttribute("aria-label",copy.currentView);
  document.querySelector(".connection-trigger > span:nth-of-type(2)").textContent=copy.local;
  document.querySelector(".window-intents").setAttribute("aria-label",copy.windowGroup);
  for(const [intent,label] of [["minimize",copy.minimize],["maximize",copy.maximize],["close",copy.windowClose]])document.querySelector(`[data-window-intent="${intent}"]`).setAttribute("aria-label",label);
  document.querySelector(".world-stage").setAttribute("aria-label",copy.visualSpace);
  document.querySelector(".state-trigger").setAttribute("aria-label",copy.openSystem);
  document.querySelector(".quiet-navigation").setAttribute("aria-label",copy.navigation);
  document.querySelector(".focus-whisper>p").textContent=copy.preview;
  document.querySelector("[data-workspace-origin]").textContent=copy.preview;
  document.querySelector("[data-edge-workspaces]").setAttribute("aria-label",copy.collapsed);
  document.querySelector("[data-communication]").setAttribute("aria-label",copy.communication);
  document.querySelector("[data-compose] button").setAttribute("aria-label",copy.send);
  document.querySelector(".context-layer>p").textContent=copy.contextPreview;
  document.querySelector("[data-intent-dialog] p").textContent=copy.intentPreview;
  document.querySelector("[data-intent-dialog] button").textContent=copy.intentClose;
  document.querySelector("[data-search-open]").setAttribute("aria-label",copy.searchOpen);
  document.querySelector("[data-search]").setAttribute("aria-label",copy.searchRegion);
  document.querySelector("[data-search-input]").setAttribute("aria-label",copy.searchInput);
  document.querySelector(".a11y-controls").setAttribute("aria-label",copy.a11y);
}
function applyLocale(locale){world.dataset.locale=locale;document.documentElement.lang=locale;applySemanticLocale(locale);const copy=uiCopy[locale];const vertical=verticalCopy[locale];const names=workspaceNames();document.querySelector(".quiet-mode").textContent=copy.quiet;document.querySelector("#focus-title").textContent=copy.ready;document.querySelector(".focus-whisper>span").textContent=copy.readyDetail;document.querySelector(".focus-whisper button").childNodes[0].textContent=`${copy.reveal} `;document.querySelector("[data-compose] label").textContent=copy.help;document.querySelector("#quiet-input").placeholder=copy.placeholder;document.querySelector("[data-compose] button").textContent=copy.send;document.querySelectorAll("[data-mode]").forEach(button=>button.textContent=copy[button.dataset.mode]);document.querySelector("[data-communication-status]").textContent=`${copy.writing} · ${locale==="en"?"local":"helyi"} PREVIEW`;document.querySelector("[data-search-open]").childNodes[0].textContent=`${copy.search} `;document.querySelector("[data-search-input]").placeholder=copy.searchPlaceholder;document.querySelector("[data-contrast-toggle]").textContent=copy.contrast;document.querySelector("[data-motion-toggle]").textContent=copy.motion;document.querySelector("[data-collapse-workspace]").textContent=copy.collapse;document.querySelector("[data-close-workspace]").textContent=copy.close;document.querySelector(".project-detail>p").textContent=vertical.current;document.querySelectorAll(".project-detail dt").forEach((item,index)=>item.textContent=[vertical.state,vertical.next,vertical.owner,vertical.dependency,vertical.updated][index]);document.querySelectorAll("[data-project-action]").forEach((item,index)=>item.textContent=[vertical.open,vertical.pause,vertical.activity][index]);document.querySelector("#task-flow-title").textContent=vertical.flow;document.querySelectorAll(".task-flow li").forEach((item,index)=>item.textContent=vertical.steps[index]);document.querySelector("[data-generic-kicker]").textContent=vertical.generic;document.querySelector("[data-return-projects]").textContent=vertical.genericButton;document.querySelector("[data-close-context]").setAttribute("aria-label",vertical.contextClose);document.querySelector("[data-search-close]").setAttribute("aria-label",vertical.searchClose);document.querySelectorAll("[data-open-workspace]").forEach(button=>{const span=button.querySelector("span");if(span&&names[button.dataset.openWorkspace])span.textContent=names[button.dataset.openWorkspace]});document.querySelector("[data-locale-toggle]").textContent=locale==="en"?"HU":"EN";localizeWidget(locale);setWorldState(world.dataset.worldState||"idle");if(world.dataset.workspace!=="none")openWorkspace(world.dataset.workspace,workspaceTrigger);syncWindowLayerSignals()}
document.querySelector("[data-locale-toggle]").addEventListener("click",()=>{const activeSurface=layeredSurfaces.find(surface=>surface.dataset.windowActive==="true");const locale=world.dataset.locale==="en"?"hu":"en";applyLocale(locale);localizeSupplement(locale);if(!contextLayer.hidden&&contextTrigger?.dataset.context)renderContext(contextTrigger.dataset.context);if(activeSurface&&surfaceIsVisible(activeSurface))activateWindow(activeSurface);else syncWindowLayerSignals()});
document.querySelectorAll("[data-window-intent]").forEach(button=>button.addEventListener("click",()=>{document.querySelector("[data-intent-title]").textContent=button.getAttribute("aria-label");document.querySelector("[data-intent-body]").textContent=semanticCopy[world.dataset.locale].windowIntent;dialog.showModal()}));
})();
