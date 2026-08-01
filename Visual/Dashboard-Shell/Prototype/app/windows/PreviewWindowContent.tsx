"use client";

import { useMemo, useState } from "react";
import "./preview-windows.css";

type Props = { surfaceId: string; onOpenApprovalReview: () => void };

const approvals = [
  { id: "A-1042", title: "Távoli AI-szolgáltató használata", risk: "Közepes", route: "Helyi → távoli", state: "Függő" },
  { id: "A-1039", title: "Naptárbejegyzés módosítása", risk: "Alacsony", route: "Helyi", state: "Függő" },
  { id: "A-1034", title: "Diagnosztikai jelentés exportja", risk: "Közepes", route: "Helyi", state: "Jóváhagyott" },
] as const;

export function PreviewWindowContent({ surfaceId, onOpenApprovalReview }: Props) {
  if (surfaceId === "overview" || surfaceId === "system") return <SystemOverview />;
  if (surfaceId === "security") return <SecurityCenter onReview={onOpenApprovalReview} />;
  if (surfaceId === "approvals") return <ApprovalCenter onReview={onOpenApprovalReview} />;
  if (surfaceId === "conversation") return <CommunicationWindow />;
  if (surfaceId === "tasks") return <TaskCenter />;
  if (surfaceId === "knowledge") return <KnowledgeStorage />;
  if (surfaceId === "providers") return <ProviderCenter />;
  if (surfaceId === "capabilities") return <CapabilityCenter />;
  if (surfaceId === "integrations") return <IntegrationCenter />;
  if (surfaceId === "platform") return <PlatformDevice />;
  if (surfaceId === "monitors") return <MonitorCenter />;
  if (surfaceId === "activity") return <ActivityTimeline />;
  if (surfaceId === "owner") return <OwnerSession />;
  if (surfaceId === "settings") return <SettingsWindow />;
  return <GenericPreview surfaceId={surfaceId} />;
}

function SurfaceHeader({ eyebrow, title, detail }: { eyebrow: string; title: string; detail: string }) {
  return <div className="pw-surface-header"><div><p>{eyebrow}</p><h2>{title}</h2><span>{detail}</span></div><b>PREVIEW</b></div>;
}

function SystemOverview() {
  const [paused, setPaused] = useState(false);
  return <div className="preview-window-content">
    <SurfaceHeader detail="Helyi mintaállapot · frissítve most" eyebrow="RENDSZERKÉP" title="Minden alapvető szolgáltatás elérhető" />
    <section className="pw-status-hero"><div className="pw-core-orb"><i /><span>◎</span></div><div><small>KÖZPONTI MAG</small><strong>{paused ? "Szüneteltetve" : "Készen áll"}</strong><p>{paused ? "A PREVIEW folyamatok helyben megálltak." : "A munkamenet aktív, az adatút helyi."}</p></div><button onClick={() => setPaused((value) => !value)} type="button">{paused ? "Folytatás" : "Szüneteltetés"}</button></section>
    <div className="pw-metric-grid"><Metric label="Runtime" note="Stabil" value="Aktív" /><Metric label="Assurance" note="Tulajdonosi munkamenet" value="Ellenőrzött" /><Metric label="Adatút" note="Nincs külső továbbítás" value="Helyi" /><Metric label="Provider" note="Készenléti állapot" value="1 helyi · 2 távoli" /></div>
    <div className="pw-two-column"><section className="pw-card"><header><strong>Aktív folyamatok</strong><span>3</span></header><Row icon="◌" title="Dashboard Shell fejlesztés" meta="Folyamatban · 68%" progress={68} /><Row icon="◎" title="Rendszerfigyelés" meta="Folyamatos · helyi" progress={92} /><Row icon="◇" title="Jóváhagyási várólista" meta="2 függő döntés" progress={35} /></section><section className="pw-card"><header><strong>Legutóbbi események</strong><span>MA</span></header><Event color="green" text="A helyi munkamenet elindult" time="09:42" /><Event color="cyan" text="Dashboard-elrendezés betöltve" time="09:43" /><Event color="gold" text="Új jóváhagyási kérés érkezett" time="09:51" /></section></div>
  </div>;
}

function Metric({ label, value, note }: { label: string; value: string; note: string }) { return <article className="pw-metric"><small>{label}</small><strong>{value}</strong><span>{note}</span></article>; }
function Row({ icon, title, meta, progress }: { icon: string; title: string; meta: string; progress: number }) { return <article className="pw-list-row"><span>{icon}</span><div><strong>{title}</strong><small>{meta}</small><i><b style={{ width: `${progress}%` }} /></i></div></article>; }
function Event({ color, text, time }: { color: string; text: string; time: string }) { return <article className="pw-event"><i className={color} /><div><strong>{text}</strong><small>PREVIEW esemény</small></div><time>{time}</time></article>; }

function SecurityCenter({ onReview }: { onReview: () => void }) {
  const tabs = ["Áttekintés", "Jóváhagyások", "Jogosultságok", "Munkamenet", "Adatküldés", "Integritás"];
  const [tab, setTab] = useState(tabs[0]);
  const [lockdown, setLockdown] = useState(false);
  return <div className="preview-window-content">
    <SurfaceHeader detail="Policy és Trust vizuális állapotgép" eyebrow="BIZTONSÁGI GYŰRŰ" title="Biztonsági központ" />
    <nav aria-label="Biztonsági lapok" className="pw-tabs">{tabs.map((item) => <button aria-pressed={tab === item} key={item} onClick={() => setTab(item)} type="button">{item}</button>)}</nav>
    {tab === "Áttekintés" ? <><section className="pw-security-score"><div><span>92</span><small>/ 100</small></div><div><small>TRUST ÁLLAPOT</small><strong>Magas biztonsági szint</strong><p>Az alapvető policy-k aktívak. Két döntés felhasználói ellenőrzésre vár.</p></div></section><div className="pw-control-list"><Toggle label="Helyi adatfeldolgozás előnyben" note="Távoli adatút csak jóváhagyással" initial /><Toggle label="Érzékeny tartalom maszkolása" note="Személyes és hitelesítési adatok" initial /><Toggle label="Friss hitelesítés magas kockázatnál" note="Platformhatáron történő ellenőrzés" initial /><Toggle label="Korlátozott mód" note="Minden külső művelet letiltásának előnézete" onChange={setLockdown} value={lockdown} /></div></> : <SecurityTab tab={tab} onReview={onReview} />}
  </div>;
}

function Toggle({ label, note, initial = false, value, onChange }: { label: string; note: string; initial?: boolean; value?: boolean; onChange?: (value: boolean) => void }) {
  const [local, setLocal] = useState(initial); const active = value ?? local;
  return <article><div><strong>{label}</strong><small>{note}</small></div><button aria-pressed={active} onClick={() => { setLocal(!active); onChange?.(!active); }} type="button"><i /></button></article>;
}
function SecurityTab({ tab, onReview }: { tab: string; onReview: () => void }) {
  const descriptions: Record<string, string> = { Jóváhagyások: "Két kérelem vár egyedi felhasználói döntésre.", Jogosultságok: "A tulajdonosi szerepkör 8 helyi képességet érhet el.", Munkamenet: "A munkamenet helyi, aktív és ellenőrzött.", Adatküldés: "A távoli adatút alapértelmezetten döntéshez kötött.", Integritás: "A felületi és konfigurációs ellenőrzések rendben vannak." };
  return <section className="pw-detail-state"><span>{tab === "Jóváhagyások" ? "◇" : tab === "Integritás" ? "✓" : "◎"}</span><h3>{tab}</h3><p>{descriptions[tab]}</p><div><small>EREDETI ÁLLAPOT</small><strong>PREVIEW · ellenőrzött minta</strong></div>{tab === "Jóváhagyások" && <button onClick={onReview} type="button">Review megnyitása</button>}</section>;
}

function ApprovalCenter({ onReview }: { onReview: () => void }) {
  const [filter, setFilter] = useState("Függő");
  const visible = filter === "Mind" ? approvals : approvals.filter((item) => item.state === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Egyedi döntések · tömeges high-risk művelet nélkül" eyebrow="DÖNTÉSI PONT" title="Jóváhagyási központ" /><div className="pw-filter-row">{["Függő", "Jóváhagyott", "Elutasított", "Lejárt", "Mind"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}{item === "Függő" && <b>2</b>}</button>)}</div><section className="pw-approval-list">{visible.length ? visible.map((item) => <article key={item.id}><span>◇</span><div><small>{item.id} · {item.state.toUpperCase()}</small><strong>{item.title}</strong><p><em>{item.risk} kockázat</em><i>{item.route}</i></p></div><button onClick={onReview} type="button">Részletek</button></article>) : <div className="pw-empty"><span>✓</span><strong>Nincs elem ebben a nézetben</strong><p>A kiválasztott PREVIEW állapot jelenleg üres.</p></div>}</section></div>;
}

function CommunicationWindow() {
  const [mode, setMode] = useState("Írás"); const [diagnostics, setDiagnostics] = useState(false); const [draft, setDraft] = useState("");
  const [items, setItems] = useState(["A Dashboard szerkezeti ellenőrzése elkészült.", "Folytassuk a funkcióablakok vizuális kidolgozásával."]);
  return <div className="preview-window-content communication-window"><SurfaceHeader detail="Helyi beszélgetési előnézet" eyebrow="KOMMUNIKÁCIÓ" title="Beszélgetés" /><div className="pw-conversation-toolbar"><div>{["Írás", "Diktálás", "Beszélgetés"].map((item) => <button aria-pressed={mode === item} key={item} onClick={() => setMode(item)} type="button">{item}</button>)}</div><button aria-pressed={diagnostics} onClick={() => setDiagnostics((value) => !value)} type="button">⌁ Diagnosztika</button></div><section className="pw-thread"><article className="human"><span>G</span><div><small>GÁBOR · HELYI</small><p>{items[0]}</p></div></article><article className="ai"><span>✦</span><div><small>ALL-is-One · PREVIEW</small><p>{items[1]}</p><footer><button type="button">↺ Újrapróbálás</button><button type="button">⊘ Megszakítás</button></footer></div></article>{items.slice(2).map((text, index) => <article className="human" key={`${text}-${index}`}><span>G</span><div><small>GÁBOR · HELYI</small><p>{text}</p></div></article>)}</section>{diagnostics && <aside className="pw-diagnostics"><div><small>Provider</small><strong>Helyi PREVIEW adapter</strong></div><div><small>Modell</small><strong>Felületi minta</strong></div><div><small>Adatút</small><strong>Csak böngészőmemória</strong></div><div><small>Kontextus</small><strong>Dashboard Shell</strong></div></aside>}<footer className="pw-compose"><textarea aria-label="Üzenet" onChange={(event) => setDraft(event.target.value)} placeholder={`${mode} mód · írj egy helyi próbaüzenetet…`} value={draft} /><button disabled={!draft.trim()} onClick={() => { setItems((current) => [...current, draft.trim()]); setDraft(""); }} type="button">Küldés ↑</button></footer></div>;
}

function TaskCenter() {
  const seed = [
    { id: "T-208", title: "Dashboard funkcióablakok kidolgozása", state: "Aktív", progress: 68, detail: "8 lépésből 5 elkészült" },
    { id: "T-204", title: "Orbitális Scene Slot előkészítése", state: "Szüneteltetett", progress: 35, detail: "Vizuális jóváhagyásra vár" },
    { id: "T-197", title: "Lokalizációs katalógus ellenőrzése", state: "Befejezett", progress: 100, detail: "hu-HU és en-US" },
  ];
  const [filter, setFilter] = useState("Mind"); const [tasks, setTasks] = useState(seed); const [selected, setSelected] = useState(seed[0].id);
  const visible = filter === "Mind" ? tasks : tasks.filter((task) => task.state === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Helyi feladatállapot · automatizálás nélkül" eyebrow="FELADATOK" title="Feladatközpont" /><div className="pw-filter-row">{["Mind", "Aktív", "Szüneteltetett", "Befejezett"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}<button className="pw-add-button" onClick={() => setTasks((current) => [{ id: `T-${210 + current.length}`, title: "Új helyi PREVIEW feladat", state: "Aktív", progress: 0, detail: "Még nincs megkezdve" }, ...current])} type="button">＋ Új feladat</button></div><div className="pw-master-detail"><section className="pw-master-list">{visible.map((task) => <button aria-pressed={selected === task.id} key={task.id} onClick={() => setSelected(task.id)} type="button"><span>{task.state === "Befejezett" ? "✓" : task.state === "Aktív" ? "◌" : "Ⅱ"}</span><div><small>{task.id} · {task.state.toUpperCase()}</small><strong>{task.title}</strong><i><b style={{ width: `${task.progress}%` }} /></i></div><em>{task.progress}%</em></button>)}</section><TaskDetail task={tasks.find((task) => task.id === selected) ?? tasks[0]} onToggle={() => setTasks((current) => current.map((task) => task.id === selected ? { ...task, state: task.state === "Aktív" ? "Szüneteltetett" : "Aktív" } : task))} /></div></div>;
}
function TaskDetail({ task, onToggle }: { task: { id: string; title: string; state: string; progress: number; detail: string }; onToggle: () => void }) { return <aside className="pw-detail-panel"><small>KIVÁLASZTOTT FELADAT</small><h3>{task.title}</h3><p>{task.detail}</p><dl><div><dt>Állapot</dt><dd>{task.state}</dd></div><div><dt>Eredet</dt><dd>PREVIEW</dd></div><div><dt>Adatút</dt><dd>Helyi</dd></div></dl><ol><li className="done">Követelmények áttekintése</li><li className="done">Felületi szerkezet</li><li>Interakciók ellenőrzése</li><li>Vizuális átvétel</li></ol><button onClick={onToggle} type="button">{task.state === "Aktív" ? "Szüneteltetés" : "Folytatás"}</button></aside>; }

function KnowledgeStorage() {
  const tabs = ["Kontextus", "Memória", "Tudás", "Dokumentumok", "Tárhely", "Mentés"];
  const [tab, setTab] = useState("Memória"); const [query, setQuery] = useState("");
  const records = [
    { icon: "◫", title: "Dashboard vizuális döntések", meta: "Tulajdonos: Gábor · helyi", tag: "Munka" },
    { icon: "◇", title: "Biztonsági és adatút-preferenciák", meta: "Érzékeny · megtartás: tartós", tag: "Védett" },
    { icon: "◎", title: "ALL-is-One rendszerarchitektúra", meta: "Projekt tudás · ellenőrzött", tag: "Tudás" },
    { icon: "▤", title: "Dashboard Shell handoff", meta: "Dokumentum · frissítve ma", tag: "Forrás" },
  ].filter((item) => item.title.toLocaleLowerCase("hu-HU").includes(query.toLocaleLowerCase("hu-HU")));
  return <div className="preview-window-content"><SurfaceHeader detail="Forrás, tulajdonos, megőrzés és érzékenység" eyebrow="MEMÓRIA ÉS TÁRHELY" title="Tudásközpont" /><nav className="pw-tabs">{tabs.map((item) => <button aria-pressed={tab === item} key={item} onClick={() => setTab(item)} type="button">{item}</button>)}</nav><div className="pw-knowledge-summary"><Metric label="Helyi rekordok" note="4 PREVIEW elem" value="128" /><Metric label="Dokumentumok" note="2 frissítve ma" value="36" /><Metric label="Tárhely" note="620 GB / 1 TB" value="62%" /></div><label className="pw-inline-search"><span>⌕</span><input onChange={(event) => setQuery(event.target.value)} placeholder={`${tab} keresése…`} value={query} /></label><section className="pw-record-list">{records.map((item) => <article key={item.title}><span>{item.icon}</span><div><strong>{item.title}</strong><small>{item.meta}</small></div><em>{item.tag}</em><button type="button">›</button></article>)}</section></div>;
}

function ProviderCenter() {
  const [selected, setSelected] = useState("Helyi modell"); const [remoteAllowed, setRemoteAllowed] = useState(false);
  const providers = [{ name: "Helyi modell", type: "HELYI", status: "Elérhető", latency: "38 ms", color: "green" }, { name: "OpenAI", type: "TÁVOLI", status: "Készenlét", latency: "—", color: "cyan" }, { name: "Másodlagos provider", type: "TÁVOLI", status: "Korlátozott", latency: "—", color: "gold" }];
  const current = providers.find((item) => item.name === selected)!;
  return <div className="preview-window-content"><SurfaceHeader detail="Titkok és API-kulcsok megjelenítése nélkül" eyebrow="AI-SZOLGÁLTATÓK" title="Providerközpont" /><div className="pw-master-detail provider-layout"><section className="pw-provider-list">{providers.map((item) => <button aria-pressed={selected === item.name} key={item.name} onClick={() => setSelected(item.name)} type="button"><i className={item.color} /><div><strong>{item.name}</strong><small>{item.type} · {item.status}</small></div><span>›</span></button>)}</section><aside className="pw-detail-panel"><small>KIVÁLASZTOTT PROVIDER</small><h3>{current.name}</h3><p>{current.type === "HELYI" ? "A feldolgozás az eszközön marad." : "Távoli adatút; minden érzékeny tartalom döntéshez kötött."}</p><dl><div><dt>Elérhetőség</dt><dd>{current.status}</dd></div><div><dt>Válaszidő</dt><dd>{current.latency}</dd></div><div><dt>Adatút</dt><dd>{current.type === "HELYI" ? "Helyi" : "Távoli"}</dd></div></dl>{current.type === "TÁVOLI" && <Toggle label="PREVIEW használat engedélyezése" note="Nem indít valódi kapcsolatot" onChange={setRemoteAllowed} value={remoteAllowed} />}<button type="button">Alapértelmezett előnézet</button></aside></div></div>;
}

function CapabilityCenter() {
  const [filter, setFilter] = useState("Mind");
  const nodes = [{ icon: "✦", title: "Kommunikáció", level: "Érett", state: "Elérhető", deps: "Helyi UI · Provider" }, { icon: "⌘", title: "Alkalmazásvezérlés", level: "Fejlődő", state: "Korlátozott", deps: "Platform · Policy" }, { icon: "◫", title: "Dokumentumkezelés", level: "Érett", state: "Elérhető", deps: "Skill · Tárhely" }, { icon: "◎", title: "Önálló automatizálás", level: "Tervezett", state: "Hiányzó", deps: "Review · Scheduler" }];
  const visible = filter === "Mind" ? nodes : nodes.filter((node) => node.state === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Capability Tree · önmódosítás nélkül" eyebrow="KÉPESSÉGEK" title="Képességközpont" /><div className="pw-filter-row">{["Mind", "Elérhető", "Korlátozott", "Hiányzó"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}</div><section className="pw-capability-tree">{visible.map((node, index) => <article key={node.title}><span>{node.icon}</span><div><small>0{index + 1} · {node.level.toUpperCase()}</small><strong>{node.title}</strong><p>{node.deps}</p></div><em className={node.state.toLowerCase()}>{node.state}</em><button type="button">Részletek</button></article>)}</section></div>;
}

function IntegrationCenter() {
  const [filter, setFilter] = useState("Mind"); const [visibleOnly, setVisibleOnly] = useState(true);
  const apps = [{ icon: "⌘", title: "macOS rendszeradapter", state: "Kezelhető", permission: "Platformengedély" }, { icon: "▤", title: "Fájlok és dokumentumok", state: "Kezelhető", permission: "Kijelölt fájlok" }, { icon: "◉", title: "Böngésző", state: "Észlelt", permission: "Látható vezérlés" }, { icon: "◇", title: "Ismeretlen alkalmazás", state: "Nem támogatott", permission: "Nincs adapter" }];
  const filtered = filter === "Mind" ? apps : apps.filter((app) => app.state === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Platformadapterek és Skill-kapcsolatok" eyebrow="INTEGRÁCIÓK" title="Program- és integrációközpont" /><div className="pw-filter-row">{["Mind", "Kezelhető", "Észlelt", "Nem támogatott"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}</div><section className="pw-integration-grid">{filtered.map((app) => <article key={app.title}><header><span>{app.icon}</span><em className={app.state === "Kezelhető" ? "ready" : ""}>{app.state}</em></header><strong>{app.title}</strong><p>{app.permission}</p><div><small>Megnyitás csak látható PREVIEW-javaslatként</small><button disabled={!visibleOnly || app.state === "Nem támogatott"} type="button">Megmutatás</button></div></article>)}</section><footer className="pw-window-footer"><Toggle label="Csak látható műveleti javaslatok" note="Háttérben történő programindítás tiltva" onChange={setVisibleOnly} value={visibleOnly} /></footer></div>;
}

function PlatformDevice() {
  const [tab, setTab] = useState("Eszközök"); const [connected, setConnected] = useState(true);
  return <div className="preview-window-content"><SurfaceHeader detail="Aktuális OS, adapter és helyi képességek" eyebrow="PLATFORM" title="Platform és eszközök" /><nav className="pw-tabs">{["Eszközök", "Engedélyek", "Natív képességek", "Kapcsolatok"].map((item) => <button aria-pressed={tab === item} key={item} onClick={() => setTab(item)} type="button">{item}</button>)}</nav>{tab === "Eszközök" ? <><section className="pw-device-hero"><span>⌘</span><div><small>AKTUÁLIS HELYI ESZKÖZ</small><strong>Gábor Mac rendszere</strong><p>macOS · Apple Silicon · helyi tulajdonosi munkamenet</p></div><em>ELÉRHETŐ</em></section><div className="pw-metric-grid"><Metric label="Platformadapter" value="macOS" note="PREVIEW" /><Metric label="Utolsó észlelés" value="Most" note="Helyi" /><Metric label="Kapcsolat" value={connected ? "Aktív" : "Leválasztva"} note="Ellenőrzött minta" /><Metric label="Távoli eszközök" value="0" note="Nincs párosítva" /></div><section className="pw-card"><header><strong>Eszközkapcsolat</strong><span>HELYI</span></header><Toggle label="Helyi platformadapter" note="Felületi PREVIEW-kapcsolat" onChange={setConnected} value={connected} /><Toggle label="Értesítések elérése" note="Rendszerszintű engedély szükséges" initial /><Toggle label="Kisegítő lehetőségek" note="Látható alkalmazásvezérléshez" /></section></> : <PlatformTab tab={tab} />}</div>;
}
function PlatformTab({ tab }: { tab: string }) { const rows = tab === "Engedélyek" ? [["Értesítések", "Engedélyezett"], ["Mikrofon", "Kérésre"], ["Kisegítő lehetőségek", "Korlátozott"], ["Fájlok", "Kijelölt elemek"]] : tab === "Natív képességek" ? [["Ablakkezelés", "Elérhető"], ["Értesítések", "Elérhető"], ["Folyamatfigyelés", "Elérhető"], ["Távoli vezérlés", "Nem elérhető"]] : [["Helyi adapter", "Aktív"], ["Távoli eszköz", "Nincs párosítva"], ["Utolsó visszavonás", "Nincs esemény"]]; return <section className="pw-state-table">{rows.map(([name, value]) => <article key={name}><span>◎</span><strong>{name}</strong><em>{value}</em><button type="button">Részletek</button></article>)}</section>; }

function MonitorCenter() {
  const [range, setRange] = useState("Most"); const [widgets, setWidgets] = useState<string[]>([]);
  const monitors = [{ name: "CPU", value: "28%", detail: "2,4 GHz · 8 mag", progress: 28 }, { name: "Memória", value: "46%", detail: "7,3 / 16 GB", progress: 46 }, { name: "Tárhely", value: "62%", detail: "620 GB / 1 TB", progress: 62 }, { name: "Hálózat", value: "1,8 MB/s", detail: "Helyi adatforgalom", progress: 18 }, { name: "Akkumulátor", value: "84%", detail: "Töltés alatt", progress: 84 }, { name: "Hőmérséklet", value: "Ismeretlen", detail: "Nincs elérhető szenzor", progress: 0 }];
  return <div className="preview-window-content"><SurfaceHeader detail="Minden érték forrás- és frissítési jelöléssel" eyebrow="RENDSZERFIGYELÉS" title="Monitorok" /><div className="pw-filter-row">{["Most", "1 óra", "24 óra"].map((item) => <button aria-pressed={range === item} key={item} onClick={() => setRange(item)} type="button">{item}</button>)}</div><section className="pw-monitor-grid">{monitors.map((item) => <article key={item.name}><header><small>{item.name}</small><button aria-pressed={widgets.includes(item.name)} onClick={() => setWidgets((current) => current.includes(item.name) ? current.filter((name) => name !== item.name) : [...current, item.name])} title="Monitorwidget" type="button">◫</button></header><strong>{item.value}</strong><p>{item.detail}</p><i><b style={{ width: `${item.progress}%` }} /></i><footer>PREVIEW · frissítve most</footer></article>)}</section>{widgets.length > 0 && <div className="pw-widget-strip"><small>LEVÁLASZTOTT MONITORWIDGETEK</small>{widgets.map((name) => <span key={name}>◫ {name}<button onClick={() => setWidgets((current) => current.filter((item) => item !== name))} type="button">×</button></span>)}</div>}</div>;
}

function ActivityTimeline() {
  const [filter, setFilter] = useState("Mind"); const events = [{ type: "Rendszer", icon: "◎", title: "A helyi munkamenet elindult", detail: "Tulajdonosi kontextus ellenőrizve", time: "09:42" }, { type: "Feladat", icon: "✓", title: "Funkcióablak-batch frissült", detail: "Kapcsolódó feladat: T-208", time: "10:18" }, { type: "Jóváhagyás", icon: "◇", title: "Új döntési kérés", detail: "Közepes kockázat · távoli adatút", time: "10:31" }, { type: "Provider", icon: "✦", title: "Helyi provider készen áll", detail: "38 ms válaszidő", time: "10:44" }]; const visible = filter === "Mind" ? events : events.filter((item) => item.type === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Tartalomminimalizált helyi auditnézet" eyebrow="AKTIVITÁS" title="Esemény-idővonal" /><div className="pw-filter-row">{["Mind", "Rendszer", "Feladat", "Jóváhagyás", "Provider"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}</div><section className="pw-timeline">{visible.map((event) => <article key={event.title}><time>{event.time}</time><span>{event.icon}</span><div><small>{event.type.toUpperCase()} · PREVIEW</small><strong>{event.title}</strong><p>{event.detail}</p></div><button type="button">Megnyitás</button></article>)}</section><footer className="pw-audit-note">A beszélgetésszöveg és a hang tartalma nem kerül automatikusan az auditnézetbe.</footer></div>;
}

function OwnerSession() {
  const [state, setState] = useState("Aktív");
  return <div className="preview-window-content"><SurfaceHeader detail="Helyi profil és hitelesítési kontextus" eyebrow="TULAJDONOS" title="Felhasználó és munkamenet" /><section className="pw-owner-hero"><span>G</span><div><small>HELYI TULAJDONOS</small><h2>Gábor</h2><p>Elsődleges tulajdonosi profil · magyar nyelv</p></div><em>{state.toUpperCase()}</em></section><div className="pw-two-column"><section className="pw-card"><header><strong>Azonosság és szerepkör</strong><span>ELLENŐRZÖTT</span></header><div className="pw-info-list"><p><span>Szerepkör</span><strong>Tulajdonos</strong></p><p><span>OS-munkamenet</span><strong>Helyi</strong></p><p><span>Hangutasítás</span><strong>Jóváhagyással</strong></p><p><span>Utolsó ellenőrzés</span><strong>Most</strong></p></div></section><section className="pw-card"><header><strong>Munkamenet állapota</strong><span>PREVIEW</span></header><div className="pw-session-options">{["Aktív", "Szüneteltetett", "Korlátozott"].map((item) => <button aria-pressed={state === item} key={item} onClick={() => setState(item)} type="button"><i />{item}<small>{item === "Aktív" ? "Teljes helyi felület" : item === "Szüneteltetett" ? "Folyamatok megállítva" : "Külső műveletek tiltva"}</small></button>)}</div></section></div><p className="pw-privacy-note">Jelszó, biometrikus adat és hitelesítési titok nem jelenik meg és nem kerül tárolásra.</p></div>;
}

function SettingsWindow() {
  const categories = ["Megjelenés", "Dashboard és ablakok", "Nyelv", "Hang és beszéd", "AI-szolgáltatók", "Képességek", "Biztonság", "Értesítések", "Diagnosztika", "Import és alaphelyzet"];
  const [category, setCategory] = useState("Megjelenés"); const [accent, setAccent] = useState("Cián"); const [density, setDensity] = useState("Kompakt");
  return <div className="preview-window-content settings-window"><SurfaceHeader detail="Azonnali helyi előnézet · visszavonható módosítások" eyebrow="BEÁLLÍTÁSOK" title="Személyes és rendszerbeállítások" /><div className="pw-settings-layout"><nav>{categories.map((item) => <button aria-pressed={category === item} key={item} onClick={() => setCategory(item)} type="button"><span>{item === "Megjelenés" ? "◐" : item === "Biztonság" ? "◇" : item === "Nyelv" ? "文" : "›"}</span>{item}</button>)}</nav><section><header><div><small>AKTUÁLIS KATEGÓRIA</small><h3>{category}</h3></div><button onClick={() => { setAccent("Cián"); setDensity("Kompakt"); }} type="button">Alapérték</button></header>{category === "Megjelenés" ? <><SettingChoice label="Kiemelőszín" options={["Cián", "Arany", "Zöld"]} setValue={setAccent} value={accent} /><SettingChoice label="Felületi sűrűség" options={["Kompakt", "Kényelmes", "Tágas"]} setValue={setDensity} value={density} /><Toggle label="Áttetsző felületek" note="Az ikonvilághoz igazított üveghatás" initial /><Toggle label="Mozgások csökkentése" note="Rendszerbeállítás követése" /></> : <SettingsCategory name={category} />}</section></div><footer className="pw-settings-footer"><span>A módosítások csak a helyi PREVIEW állapotot érintik.</span><button type="button">Visszavonás</button><button type="button">Előnézet alkalmazása</button></footer></div>;
}
function SettingChoice({ label, options, value, setValue }: { label: string; options: string[]; value: string; setValue: (value: string) => void }) { return <div className="pw-setting-choice"><strong>{label}</strong><div>{options.map((item) => <button aria-pressed={value === item} key={item} onClick={() => setValue(item)} type="button">{item}</button>)}</div></div>; }
function SettingsCategory({ name }: { name: string }) { return <div className="pw-settings-category"><Toggle label={`${name} helyi PREVIEW-beállítása`} note="Azonnali vizuális visszajelzés" initial /><Toggle label="Rendszer alapérték követése" note="Felhasználói felülbírálás nélkül" /><div><small>ÁLLAPOT</small><strong>Helyben módosítható · valós rendszerhatás nélkül</strong></div></div>; }

function GenericPreview({ surfaceId }: { surfaceId: string }) {
  const title = useMemo(() => surfaceId.charAt(0).toUpperCase() + surfaceId.slice(1), [surfaceId]);
  return <div className="preview-window-content"><SurfaceHeader detail="A részletes funkciófelület a következő batch része" eyebrow="FUNKCIÓABLAK" title={title} /><div className="pw-detail-state"><span>◫</span><h3>Előkészített felületi hely</h3><p>Az ablak mozgatása, méretezése, dokkolása és mentése már működik.</p><div><small>EREDITEMODELL</small><strong>PREVIEW</strong></div></div></div>;
}
