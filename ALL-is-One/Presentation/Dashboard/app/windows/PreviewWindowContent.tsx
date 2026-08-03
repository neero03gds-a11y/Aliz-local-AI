"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { activeDashboardGateway, type DashboardMacOSActionCatalog, type DashboardProviderOption, type DashboardSnapshot, type DashboardTask, type DashboardTaskStatus } from "../dashboard-contract";
import { themePresets, usePersonalization, type PersonalizationSettings } from "../personalization";
import { availableProviders, providerRoute, resolveProviderPreference, saveProviderPreference } from "../provider-preference";
import "./preview-windows.css";

type Props = { surfaceId: string; onOpenApprovalReview: () => void };

export function PreviewWindowContent({ surfaceId, onOpenApprovalReview }: Props) {
  const [snapshot, setSnapshot] = useState<DashboardSnapshot | null>(null);
  const [snapshotError, setSnapshotError] = useState<string | null>(null);
  useEffect(() => {
    let active = true;
    const refresh = () => void activeDashboardGateway().getSnapshot().then((value) => {
      if (!active) return;
      setSnapshot(value);
      setSnapshotError(null);
    }).catch((error: unknown) => {
      if (active) setSnapshotError(error instanceof Error ? error.message : "Az élő Core-állapot nem érhető el.");
    });
    refresh();
    const timer = window.setInterval(refresh, 10_000);
    return () => { active = false; window.clearInterval(timer); };
  }, []);
  return <div className="dashboard-wired-surface"><LiveDomainSummary error={snapshotError} snapshot={snapshot} surfaceId={surfaceId} /><PreviewWindowRoute onOpenApprovalReview={onOpenApprovalReview} snapshot={snapshot} surfaceId={surfaceId} /></div>;
}

function PreviewWindowRoute({ surfaceId, onOpenApprovalReview, snapshot }: Props & { snapshot: DashboardSnapshot | null }) {
  if (surfaceId === "overview" || surfaceId === "system") return <SystemOverview />;
  if (surfaceId === "security") return <SecurityCenter onReview={onOpenApprovalReview} />;
  if (surfaceId === "approvals") return <ApprovalCenter onReview={onOpenApprovalReview} snapshot={snapshot} />;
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

const domainForSurface: Record<string, string> = {
  overview: "system", system: "system", security: "security", approvals: "proposals",
  conversation: "communication", tasks: "tasks", knowledge: "storage", providers: "ai",
  capabilities: "skills", integrations: "integrations", platform: "platform", monitors: "monitors",
  activity: "activity", owner: "owner_session", settings: "system",
};

function LiveDomainSummary({ snapshot, surfaceId, error }: { snapshot: DashboardSnapshot | null; surfaceId: string; error: string | null }) {
  const domain = snapshot?.domains.find((item) => item.id === (domainForSurface[surfaceId] || surfaceId));
  if (error) return <aside className="pw-live-domain error"><b>CORE-KAPCSOLAT</b><span>{error}</span></aside>;
  if (!snapshot) return <aside className="pw-live-domain loading"><b>CORE-KAPCSOLAT</b><span>Élő állapot betöltése…</span></aside>;
  if (!domain) return <aside className="pw-live-domain preview"><b>PREVIEW TERÜLET</b><span>Ehhez a felülethez még nincs önálló Core-domain.</span></aside>;
  const facts = Object.entries(domain.details).slice(0, 4);
  return <aside className={`pw-live-domain origin-${domain.origin}`}>
    <header><b>{domain.origin === "live" ? "ÉLŐ CORE-ADAT" : domain.origin_label || domain.origin.toUpperCase()}</b><strong>{domain.label}</strong><em>{domain.status_label || domain.status}</em></header>
    {facts.length > 0 && <div>{facts.map(([key, value]) => <p key={key}><span>{humanizeKey(key)}</span><strong>{displayFact(value)}</strong></p>)}</div>}
    <footer>Forrás: {domain.source} · Frissítve: {new Date(domain.observed_at || snapshot.generated_at).toLocaleTimeString("hu-HU")}</footer>
  </aside>;
}

function humanizeKey(value: string) { return value.replaceAll("_", " "); }
function displayFact(value: unknown): string {
  if (value === null || value === undefined) return "—";
  if (typeof value === "boolean") return value ? "Igen" : "Nem";
  if (typeof value === "string" || typeof value === "number") return String(value);
  if (Array.isArray(value)) return value.length ? value.slice(0, 4).map((item) => {
    if (typeof item !== "object" || item === null) return String(item);
    const record = item as Record<string, unknown>;
    return String(record.title || record.label || record.id || record.task_id || "elem");
  }).join(", ") + (value.length > 4 ? ` +${value.length - 4}` : "") : "Nincs";
  if (typeof value === "object") return Object.entries(value as Record<string, unknown>).map(([key, item]) => `${humanizeKey(key)}: ${typeof item === "object" ? "…" : String(item)}`).join(" · ");
  return String(value);
}

function SurfaceHeader({ eyebrow, title, detail }: { eyebrow: string; title: string; detail: string }) {
  return <div className="pw-surface-header"><div><p>{eyebrow}</p><h2>{title}</h2><span>{detail}</span></div><b>PREVIEW</b></div>;
}

function SystemOverview() {
  const [paused, setPaused] = useState(false);
  const [sessionNotice, setSessionNotice] = useState("");
  const changeSession = async () => {
    const next = !paused;
    const result = await activeDashboardGateway().setSession(next);
    if (result.accepted) setPaused(next);
    setSessionNotice(result.human_message || result.reason || "A munkamenet állapota nem változott.");
  };
  return <div className="preview-window-content">
    <SurfaceHeader detail="Helyi mintaállapot · frissítve most" eyebrow="RENDSZERKÉP" title="Minden alapvető szolgáltatás elérhető" />
    <section className="pw-status-hero"><div className="pw-core-orb"><i /><span>◎</span></div><div><small>KÖZPONTI MAG</small><strong>{paused ? "Szüneteltetve" : "Készen áll"}</strong><p>{sessionNotice || (paused ? "Az ALL-is-One helyi munkamenete szünetel." : "A munkamenet aktív, az adatút helyi.")}</p></div><button onClick={() => void changeSession()} type="button">{paused ? "Folytatás" : "Szüneteltetés"}</button></section>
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

function ApprovalCenter({ onReview, snapshot }: { onReview: () => void; snapshot: DashboardSnapshot | null }) {
  const [filter, setFilter] = useState("Függő");
  const domain = snapshot?.domains.find((item) => item.id === "proposals");
  const liveItems = Array.isArray(domain?.details.items) ? domain.details.items as Record<string, unknown>[] : [];
  const visible = filter === "Mind" || filter === "Függő" ? liveItems : [];
  return <div className="preview-window-content"><SurfaceHeader detail="Egyedi döntések · tömeges high-risk művelet nélkül" eyebrow="DÖNTÉSI PONT" title="Jóváhagyási központ" /><div className="pw-filter-row">{["Függő", "Jóváhagyott", "Elutasított", "Lejárt", "Mind"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}{item === "Függő" && <b>{liveItems.length}</b>}</button>)}</div><section className="pw-approval-list">{visible.length ? visible.map((item) => <article key={String(item.decision_id)}><span>◇</span><div><small>{String(item.decision_id)} · {String(item.status_label || item.status).toUpperCase()}</small><strong>{String(item.action)} · {String(item.capability)}</strong><p><em>{String(item.risk_label || item.risk)} kockázat</em><i>{String(item.policy_level)}</i></p></div><button onClick={onReview} type="button">Részletek</button></article>) : <div className="pw-empty"><span>✓</span><strong>Nincs elem ebben a nézetben</strong><p>A Core jelenlegi döntési listája ebben az állapotban üres.</p></div>}</section></div>;
}

function CommunicationWindow() {
  const [mode, setMode] = useState("Írás"); const [diagnostics, setDiagnostics] = useState(false); const [draft, setDraft] = useState("");
  const [items, setItems] = useState(["A Dashboard szerkezeti ellenőrzése elkészült.", "Folytassuk a funkcióablakok vizuális kidolgozásával."]);
  return <div className="preview-window-content communication-window"><SurfaceHeader detail="Helyi beszélgetési előnézet" eyebrow="KOMMUNIKÁCIÓ" title="Beszélgetés" /><div className="pw-conversation-toolbar"><div>{["Írás", "Diktálás", "Beszélgetés"].map((item) => <button aria-pressed={mode === item} key={item} onClick={() => setMode(item)} type="button">{item}</button>)}</div><button aria-pressed={diagnostics} onClick={() => setDiagnostics((value) => !value)} type="button">⌁ Diagnosztika</button></div><section className="pw-thread"><article className="human"><span>G</span><div><small>GÁBOR · HELYI</small><p>{items[0]}</p></div></article><article className="ai"><span>✦</span><div><small>ALL-is-One · PREVIEW</small><p>{items[1]}</p><footer><button type="button">↺ Újrapróbálás</button><button type="button">⊘ Megszakítás</button></footer></div></article>{items.slice(2).map((text, index) => <article className="human" key={`${text}-${index}`}><span>G</span><div><small>GÁBOR · HELYI</small><p>{text}</p></div></article>)}</section>{diagnostics && <aside className="pw-diagnostics"><div><small>Provider</small><strong>Helyi PREVIEW adapter</strong></div><div><small>Modell</small><strong>Felületi minta</strong></div><div><small>Adatút</small><strong>Csak böngészőmemória</strong></div><div><small>Kontextus</small><strong>Dashboard Shell</strong></div></aside>}<footer className="pw-compose"><textarea aria-label="Üzenet" onChange={(event) => setDraft(event.target.value)} placeholder={`${mode} mód · írj egy helyi próbaüzenetet…`} value={draft} /><button disabled={!draft.trim()} onClick={() => { setItems((current) => [...current, draft.trim()]); setDraft(""); }} type="button">Küldés ↑</button></footer></div>;
}

function TaskCenter() {
  const [filter, setFilter] = useState("Mind"); const [tasks, setTasks] = useState<DashboardTask[]>([]); const [selected, setSelected] = useState(""); const [title, setTitle] = useState(""); const [notice, setNotice] = useState("Helyi feladatok betöltése…");
  const refresh = () => void activeDashboardGateway().listTasks().then((items) => { setTasks(items); setSelected((current) => current || items[0]?.task_id || ""); setNotice(items.length ? "Élő Core-feladatok." : "Még nincs helyi feladat."); }).catch((error: unknown) => setNotice(error instanceof Error ? error.message : "A feladatok nem érhetők el."));
  useEffect(refresh, []);
  const labels: Record<string, string> = { planned: "Tervezett", active: "Aktív", paused: "Szüneteltetett", completed: "Befejezett", cancelled: "Törölt" };
  const visible = filter === "Mind" ? tasks : tasks.filter((task) => labels[task.status] === filter);
  const create = async () => { const value = title.trim(); if (!value) return; try { await activeDashboardGateway().createTask(value); setTitle(""); refresh(); } catch (error) { setNotice(error instanceof Error ? error.message : "A feladat nem hozható létre."); } };
  const transition = async (task: DashboardTask, status: DashboardTaskStatus) => { try { await activeDashboardGateway().transitionTask(task.task_id, status); refresh(); } catch (error) { setNotice(error instanceof Error ? error.message : "Az állapot nem módosítható."); } };
  const current = tasks.find((task) => task.task_id === selected);
  return <div className="preview-window-content"><SurfaceHeader detail="Helyi Core-feladatállapot · automatizálás nélkül" eyebrow="FELADATOK" title="Feladatközpont" /><div className="pw-filter-row">{["Mind", "Tervezett", "Aktív", "Szüneteltetett", "Befejezett"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}</div><div className="pw-task-create"><input aria-label="Új feladat címe" onChange={(event) => setTitle(event.target.value)} placeholder="Új helyi feladat…" value={title} /><button disabled={!title.trim()} onClick={() => void create()} type="button">＋ Létrehozás</button></div><p aria-live="polite" className="pw-provider-status">{notice}</p><div className="pw-master-detail"><section className="pw-master-list">{visible.map((task) => <button aria-pressed={selected === task.task_id} key={task.task_id} onClick={() => setSelected(task.task_id)} type="button"><span>{task.status === "completed" ? "✓" : task.status === "active" ? "◌" : "Ⅱ"}</span><div><small>{task.task_id} · {(task.status_label || labels[task.status]).toUpperCase()}</small><strong>{task.title}</strong></div></button>)}</section>{current && <TaskDetail task={current} onTransition={(status) => void transition(current, status)} />}</div></div>;
}
function TaskDetail({ task, onTransition }: { task: DashboardTask; onTransition: (status: DashboardTaskStatus) => void }) { return <aside className="pw-detail-panel"><small>KIVÁLASZTOTT CORE-FELADAT</small><h3>{task.title}</h3><p>Forrás: {task.source}</p><dl><div><dt>Állapot</dt><dd>{task.status_label || task.status}</dd></div><div><dt>Eredet</dt><dd>CORE</dd></div><div><dt>Frissítve</dt><dd>{new Date(task.updated_at).toLocaleString("hu-HU")}</dd></div></dl>{task.steps.length > 0 && <ol>{task.steps.map((step) => <li key={step}>{step}</li>)}</ol>}<div className="pw-task-actions"><button disabled={task.status === "active"} onClick={() => onTransition("active")} type="button">Folytatás</button><button disabled={task.status === "paused"} onClick={() => onTransition("paused")} type="button">Szüneteltetés</button><button disabled={task.status === "completed"} onClick={() => onTransition("completed")} type="button">Befejezés</button></div></aside>; }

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
  const [providers, setProviders] = useState<DashboardProviderOption[]>([]);
  const [providerId, setProviderId] = useState("");
  const [model, setModel] = useState("");
  const [saved, setSaved] = useState<{ provider_id: string; model: string } | null>(null);
  const [status, setStatus] = useState("A providerlista betöltése…");
  useEffect(() => {
    let active = true;
    void activeDashboardGateway().listProviders().then((options) => {
      if (!active) return;
      const available = availableProviders(options);
      setProviders(options);
      const preference = resolveProviderPreference(options);
      if (preference) { setProviderId(preference.provider_id); setModel(preference.model); setSaved(preference); setStatus("Az alapértelmezett provider és modell helyi profilból betöltve."); }
      else setStatus(available.length ? "Válassz alapértelmezett providert és modellt." : "Jelenleg nincs választható provider.");
    }).catch(() => { if (active) setStatus("A providerlista most nem érhető el."); });
    return () => { active = false; };
  }, []);
  const available = availableProviders(providers);
  const current = providers.find((item) => item.provider_id === providerId) ?? available[0];
  const selectProvider = (next: string) => { const option = providers.find((item) => item.provider_id === next); setProviderId(next); setModel(option?.models[0] ?? ""); setStatus("A választás még nincs mentve."); };
  const saveDefault = () => { if (!providerId || !model) return; const preference = { provider_id: providerId, model }; saveProviderPreference(preference); setSaved(preference); setStatus("Alapértelmezett provider és modell tartósan mentve."); };
  return <div className="preview-window-content"><SurfaceHeader detail="Az alapértelmezett AI-útvonal egyetlen kezelési helye · titkok nélkül" eyebrow="AI PROVIDEREK" title="Provider- és modellbeállítás" /><div className="pw-master-detail provider-layout"><section className="pw-provider-list">{providers.map((item) => <button aria-disabled={item.status !== "available"} aria-pressed={providerId === item.provider_id} disabled={item.status !== "available" || !item.models.length} key={item.provider_id} onClick={() => selectProvider(item.provider_id)} type="button"><i className={item.status === "available" ? item.data_route === "local" ? "green" : "cyan" : "gold"} /><div><strong>{item.provider_id}</strong><small>{item.data_route === "local" ? "HELYI" : item.data_route === "remote" ? "TÁVOLI" : "ISMERETLEN"} · {item.status}</small></div><span>{saved?.provider_id === item.provider_id ? "ALAP" : "›"}</span></button>)}{providers.length === 0 && <p className="pw-provider-empty">Nincs betöltött provider.</p>}</section><aside className="pw-detail-panel provider-preference-panel"><small>ALAPÉRTELMEZETT AI PROVIDER</small><h3>{current?.provider_id ?? "Nincs elérhető provider"}</h3><p>{current?.data_route === "local" ? "A feldolgozás az eszközön marad." : current?.data_route === "remote" ? "Távoli adatút; az érzékeny tartalom továbbítása továbbra is külön jóváhagyáshoz kötött." : "Az adatút nem állapítható meg."}</p>{current && <><label><span>Alapértelmezett modell</span><select aria-label="Alapértelmezett AI modell" onChange={(event) => { setModel(event.target.value); setStatus("A választás még nincs mentve."); }} value={model}>{current.models.map((name) => <option key={name} value={name}>{name}</option>)}</select></label><dl><div><dt>Provider</dt><dd>{current.provider_id}</dd></div><div><dt>Modell</dt><dd>{model || "—"}</dd></div><div><dt>Adatút</dt><dd>{providerRoute(providers, current.provider_id) === "local" ? "Helyi" : "Távoli"}</dd></div></dl><button disabled={!model || (saved?.provider_id === providerId && saved?.model === model)} onClick={saveDefault} type="button">Beállítás alapértelmezettként</button></>}<p aria-live="polite" className="pw-provider-status">{status}</p></aside></div></div>;
}

function CapabilityCenter() {
  const [filter, setFilter] = useState("Mind");
  const nodes = [{ icon: "✦", title: "Kommunikáció", level: "Érett", state: "Elérhető", deps: "Helyi UI · Provider" }, { icon: "⌘", title: "Alkalmazásvezérlés", level: "Fejlődő", state: "Korlátozott", deps: "Platform · Policy" }, { icon: "◫", title: "Dokumentumkezelés", level: "Érett", state: "Elérhető", deps: "Skill · Tárhely" }, { icon: "◎", title: "Önálló automatizálás", level: "Tervezett", state: "Hiányzó", deps: "Review · Scheduler" }];
  const visible = filter === "Mind" ? nodes : nodes.filter((node) => node.state === filter);
  return <div className="preview-window-content"><SurfaceHeader detail="Capability Tree · önmódosítás nélkül" eyebrow="KÉPESSÉGEK" title="Képességközpont" /><div className="pw-filter-row">{["Mind", "Elérhető", "Korlátozott", "Hiányzó"].map((item) => <button aria-pressed={filter === item} key={item} onClick={() => setFilter(item)} type="button">{item}</button>)}</div><section className="pw-capability-tree">{visible.map((node, index) => <article key={node.title}><span>{node.icon}</span><div><small>0{index + 1} · {node.level.toUpperCase()}</small><strong>{node.title}</strong><p>{node.deps}</p></div><em className={node.state.toLowerCase()}>{node.state}</em><button type="button">Részletek</button></article>)}</section></div>;
}

function IntegrationCenter() {
  const { settings } = usePersonalization();
  const [catalog, setCatalog] = useState<DashboardMacOSActionCatalog | null>(null);
  const [action, setAction] = useState("macos.finder.reveal"); const [targetPath, setTargetPath] = useState(""); const [applicationPath, setApplicationPath] = useState(""); const [decisionId, setDecisionId] = useState(""); const [notice, setNotice] = useState("A macOS műveleti katalógus betöltése…");
  useEffect(() => { void activeDashboardGateway().listMacOSActions().then((value) => { setCatalog(value); setAction(value.actions[0]?.id || ""); setApplicationPath(value.applications[0]?.path || ""); setNotice(value.owner_context.human_message); }).catch((error: unknown) => setNotice(error instanceof Error ? error.message : "A katalógus nem érhető el.")); }, []);
  const propose = async () => { try { const result = await activeDashboardGateway().proposeMacOSAction({ action, ...(targetPath.trim() ? { target_path: targetPath.trim() } : {}), ...(applicationPath ? { application_path: applicationPath } : {}) }); setDecisionId(result.decision_id || ""); setNotice(result.human_message); } catch (error) { setNotice(error instanceof Error ? error.message : "A javaslat nem készíthető el."); } };
  const approve = async () => { if (!decisionId) return; try { const result = await activeDashboardGateway().approveMacOSAction(decisionId); setNotice(result.human_message); setDecisionId(""); if (settings.announceSystemActions && result.status === "executed") await activeDashboardGateway().readResponse("A jóváhagyott rendszer-művelet befejeződött.", { voiceName: settings.voiceHungarian, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume }); } catch (error) { setNotice(error instanceof Error ? error.message : "A művelet nem hagyható jóvá."); } };
  const needsTarget = action !== "macos.application.open";
  return <div className="preview-window-content"><SurfaceHeader detail="Core → Policy → Review → Integration" eyebrow="INTEGRÁCIÓK" title="macOS látható műveleti központ" /><p aria-live="polite" className="pw-provider-status">{notice}</p><div className="pw-action-review-form"><label><span>Művelet</span><select onChange={(event) => { setAction(event.target.value); setDecisionId(""); }} value={action}>{catalog?.actions.map((item) => <option key={item.id} value={item.id}>{item.label}</option>)}</select></label>{needsTarget && <label><span>Cél teljes útvonala</span><input onChange={(event) => { setTargetPath(event.target.value); setDecisionId(""); }} placeholder="/Users/…/Dokumentum vagy mappa" value={targetPath} /></label>}{action !== "macos.finder.reveal" && <label><span>Alkalmazás</span><select onChange={(event) => { setApplicationPath(event.target.value); setDecisionId(""); }} value={applicationPath}>{catalog?.applications.map((item) => <option key={item.path} value={item.path}>{item.name}</option>)}</select></label>}<div><button disabled={!action || (needsTarget && !targetPath.trim())} onClick={() => void propose()} type="button">1. Javaslat áttekintése</button><button disabled={!decisionId} onClick={() => void approve()} type="button">2. Egyedi jóváhagyás és indítás</button></div>{decisionId && <small>Függő döntés: {decisionId}. A művelet még nem indult el.</small>}</div><footer className="pw-window-footer"><strong>Biztonsági határ</strong><span>A Dashboard csak javaslatot kér. A Core minden jóváhagyásnál újra ellenőrzi a tulajdonosi munkamenetet, és egyszer használható engedélyt ad.</span></footer></div>;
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
  const changeState = async (next: string) => {
    if (next === "Korlátozott") return;
    const result = await activeDashboardGateway().setSession(next === "Szüneteltetett");
    if (result.accepted) setState(next);
  };
  return <div className="preview-window-content"><SurfaceHeader detail="Helyi profil és hitelesítési kontextus" eyebrow="TULAJDONOS" title="Felhasználó és munkamenet" /><section className="pw-owner-hero"><span>G</span><div><small>HELYI TULAJDONOS</small><h2>Gábor</h2><p>Elsődleges tulajdonosi profil · magyar nyelv</p></div><em>{state.toUpperCase()}</em></section><div className="pw-two-column"><section className="pw-card"><header><strong>Azonosság és szerepkör</strong><span>ELLENŐRZÖTT</span></header><div className="pw-info-list"><p><span>Szerepkör</span><strong>Tulajdonos</strong></p><p><span>OS-munkamenet</span><strong>Helyi</strong></p><p><span>Hangutasítás</span><strong>Jóváhagyással</strong></p><p><span>Utolsó ellenőrzés</span><strong>Most</strong></p></div></section><section className="pw-card"><header><strong>Munkamenet állapota</strong><span>CORE</span></header><div className="pw-session-options">{["Aktív", "Szüneteltetett", "Korlátozott"].map((item) => <button aria-pressed={state === item} disabled={item === "Korlátozott"} key={item} onClick={() => void changeState(item)} type="button"><i />{item}<small>{item === "Aktív" ? "Teljes helyi felület" : item === "Szüneteltetett" ? "Folyamatok megállítva" : "Későbbi policy-kapcsolat"}</small></button>)}</div></section></div><p className="pw-privacy-note">Jelszó, biometrikus adat és hitelesítési titok nem jelenik meg és nem kerül tárolásra.</p></div>;
}

function SettingsWindow() {
  const categories = ["Témák", "Színek", "Tipográfia", "Felületek", "Elrendezés", "Orbitális nézet", "Hang és beszéd", "Akadálymentesség", "Import és export"] as const;
  const icons: Record<(typeof categories)[number], string> = { Témák: "◐", Színek: "✦", Tipográfia: "Aa", Felületek: "▱", Elrendezés: "▦", "Orbitális nézet": "◎", "Hang és beszéd": "◉", Akadálymentesség: "◇", "Import és export": "⇄" };
  const [category, setCategory] = useState<(typeof categories)[number]>("Témák");
  const [notice, setNotice] = useState("A változások automatikusan a helyi profilba mentődnek.");
  const { settings, update, applyTheme, reset, replace, exportSettings } = usePersonalization();
  const openingSettings = useRef(settings);
  const resetAll = () => { reset(); setNotice("Az ALL-is-One Föld alapértékei visszaálltak."); };
  return <div className="preview-window-content settings-window"><SurfaceHeader detail="Azonnali előnézet · helyi mentés · bármikor visszaállítható" eyebrow="SZEMÉLYRE SZABÁS" title="A Dashboard legyen teljesen a tiéd" /><div className="pw-settings-layout"><nav aria-label="Személyre szabási kategóriák">{categories.map((item) => <button aria-pressed={category === item} key={item} onClick={() => setCategory(item)} type="button"><span>{icons[item]}</span>{item}</button>)}</nav><section><header><div><small>AKTUÁLIS KATEGÓRIA</small><h3>{category}</h3></div><button onClick={resetAll} type="button">Minden alapértékre</button></header>
    {category === "Témák" && <ThemeSettings settings={settings} applyTheme={applyTheme} />}
    {category === "Színek" && <ColorSettings settings={settings} update={update} />}
    {category === "Tipográfia" && <TypographySettings settings={settings} update={update} />}
    {category === "Felületek" && <SurfaceSettings settings={settings} update={update} />}
    {category === "Elrendezés" && <LayoutSettings settings={settings} update={update} />}
    {category === "Orbitális nézet" && <OrbitalSettings settings={settings} update={update} />}
    {category === "Hang és beszéd" && <VoiceSettings setNotice={setNotice} settings={settings} update={update} />}
    {category === "Akadálymentesség" && <AccessibilitySettings settings={settings} update={update} />}
    {category === "Import és export" && <TransferSettings exportSettings={exportSettings} replace={replace} setNotice={setNotice} />}
  </section></div><footer className="pw-settings-footer"><span aria-live="polite">{notice}</span><button onClick={() => { replace(openingSettings.current); setNotice("A megnyitás óta végzett módosítások visszavonva."); }} type="button">Visszavonás</button><button onClick={() => setNotice("A személyes megjelenés mentve a helyi profilba.")} type="button">Mentés kész</button></footer></div>;
}
type UpdatePersonalization = (patch: Partial<PersonalizationSettings>) => void;
function ThemeSettings({ settings, applyTheme }: { settings: PersonalizationSettings; applyTheme: (theme: PersonalizationSettings["theme"]) => void }) { return <div className="pw-theme-grid">{Object.entries(themePresets).map(([id, theme]) => <button aria-pressed={settings.theme === id} key={id} onClick={() => applyTheme(id as PersonalizationSettings["theme"])} style={{ "--theme-accent": theme.accent ?? settings.accent, "--theme-bg": theme.background ?? settings.background }} type="button"><i /><strong>{theme.label}</strong><small>{theme.description}</small><span>{settings.theme === id ? "AKTÍV" : "KIVÁLASZTÁS"}</span></button>)}</div>; }
function ColorSettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><ColorControl label="Elsődleges kiemelőszín" value={settings.accent} onChange={(accent) => update({ accent })} /><ColorControl label="Másodlagos kiemelőszín" value={settings.accentSecondary} onChange={(accentSecondary) => update({ accentSecondary })} /><ColorControl label="Háttérszín" value={settings.background} onChange={(background) => update({ background })} /><ColorControl label="Panelszín" value={settings.panel} onChange={(panel) => update({ panel })} /><ColorControl label="Szövegszín" value={settings.text} onChange={(text) => update({ text })} /><RangeControl label="Háttérfény intenzitása" min={0} max={40} suffix="%" value={settings.backgroundGlow} onChange={(backgroundGlow) => update({ backgroundGlow })} /></div>; }
function TypographySettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><SettingChoice label="Betűcsalád" options={[{ id: "system", label: "Rendszer" }, { id: "humanist", label: "Humanista" }, { id: "mono", label: "Monospace" }, { id: "accessible", label: "Jól olvasható" }]} setValue={(fontFamily) => update({ fontFamily: fontFamily as PersonalizationSettings["fontFamily"] })} value={settings.fontFamily} /><SettingChoice label="Betűvastagság" options={[{ id: "light", label: "Könnyű" }, { id: "regular", label: "Normál" }, { id: "strong", label: "Erős" }]} setValue={(fontWeight) => update({ fontWeight: fontWeight as PersonalizationSettings["fontWeight"] })} value={settings.fontWeight} /><RangeControl label="Betűméret" min={80} max={150} suffix="%" value={Math.round(settings.fontScale * 100)} onChange={(value) => update({ fontScale: value / 100 })} /><RangeControl label="Sormagasság" min={120} max={200} suffix="%" value={Math.round(settings.lineHeight * 100)} onChange={(value) => update({ lineHeight: value / 100 })} /><RangeControl label="Betűköz" min={-2} max={12} suffix="%" value={Math.round(settings.letterSpacing * 100)} onChange={(value) => update({ letterSpacing: value / 100 })} /><p className="pw-type-preview"><small>ÉLŐ BETŰMINTA</small><strong>ALL-is-One — Jó napot, Gábor!</strong><span>Az áttekinthető felület segít a fontos döntésekre figyelni.</span></p></div>; }
function SurfaceSettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><SettingChoice label="Felületi sűrűség" options={[{ id: "compact", label: "Kompakt" }, { id: "comfortable", label: "Kényelmes" }, { id: "spacious", label: "Tágas" }]} setValue={(density) => update({ density: density as PersonalizationSettings["density"] })} value={settings.density} /><RangeControl label="Panel áttetszősége" min={35} max={100} suffix="%" value={settings.panelOpacity} onChange={(panelOpacity) => update({ panelOpacity })} /><RangeControl label="Háttérelmosás" min={0} max={32} suffix=" px" value={settings.blur} onChange={(blur) => update({ blur })} /><RangeControl label="Lekerekítés" min={0} max={28} suffix=" px" value={settings.radius} onChange={(radius) => update({ radius })} /><RangeControl label="Árnyék erőssége" min={0} max={100} suffix="%" value={settings.shadow} onChange={(shadow) => update({ shadow })} /><ControlledToggle label="Panelkeretek" note="Az ablakok és kártyák körvonalai" value={settings.showPanelBorders} onChange={(showPanelBorders) => update({ showPanelBorders })} /></div>; }
function LayoutSettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><ControlledToggle label="Oldalsáv feliratai" note="Kikapcsolva csak az ikonok maradnak" value={settings.showSidebarLabels} onChange={(showSidebarLabels) => update({ showSidebarLabels })} /><ControlledToggle label="Kompakt fejléc" note="Kevesebb helyet foglaló globális fejléc" value={settings.compactHeader} onChange={(compactHeader) => update({ compactHeader })} /><RangeControl label="Chat szélessége" min={38} max={100} suffix="%" value={settings.chatWidth} onChange={(chatWidth) => update({ chatWidth })} /><div className="pw-settings-note"><small>ABLAKELRENDEZÉS</small><strong>A mozgatás, átméretezés és dokkolás külön, automatikusan mentődik.</strong></div></div>; }
function OrbitalSettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><RangeControl label="Orbitális világ fényereje" min={50} max={150} suffix="%" value={settings.orbitalBrightness} onChange={(orbitalBrightness) => update({ orbitalBrightness })} /><RangeControl label="Orbitális világ színtelítettsége" min={0} max={180} suffix="%" value={settings.orbitalSaturation} onChange={(orbitalSaturation) => update({ orbitalSaturation })} /><ControlledToggle label="Környezeti fényudvar" note="A Föld és a biztonsági gyűrű körüli ragyogás" value={settings.showAmbientGlow} onChange={(showAmbientGlow) => update({ showAmbientGlow })} /><div className="pw-settings-note"><small>3D TARTALOM</small><strong>A kamera és az objektumok elrendezése nem változik, csak a megjelenítés.</strong></div></div>; }
function VoiceSettings({ settings, update, setNotice }: { settings: PersonalizationSettings; update: UpdatePersonalization; setNotice: (notice: string) => void }) {
  const [voices, setVoices] = useState<{ name: string; locale: string }[]>([]);
  useEffect(() => { void activeDashboardGateway().getSpeechCatalog().then((catalog) => { setVoices(catalog.voices); setNotice(catalog.voices.length ? `${catalog.voices.length} helyi rendszerhang érhető el.` : "Nem található helyi rendszerhang."); }).catch((error: unknown) => setNotice(error instanceof Error ? error.message : "A helyi hanglista nem érhető el.")); }, [setNotice]);
  const hungarianVoices = voices.filter((voice) => voice.locale.toLowerCase().startsWith("hu"));
  const englishVoices = voices.filter((voice) => voice.locale.toLowerCase().startsWith("en"));
  const preview = async (language: "hu" | "en") => { const voiceName = language === "hu" ? settings.voiceHungarian : settings.voiceEnglish; const text = language === "hu" ? "Szia, Gábor! Ez az ALL-is-One kiválasztott magyar hangja." : "Hello, Gábor! This is the selected ALL-is-One English voice."; try { const result = await activeDashboardGateway().readResponse(text, { voiceName, rate: settings.voiceRate, pitch: settings.voicePitch, volume: settings.voiceVolume }); setNotice(result.human_message); } catch (error) { setNotice(error instanceof Error ? error.message : "A hangminta nem játszható le."); } };
  const options = (items: { name: string; locale: string }[], fallback: string) => (items.length ? items : [{ name: fallback, locale: "" }]).map((voice) => <option key={voice.name} value={voice.name}>{voice.name}</option>);
  return <div className="pw-setting-stack pw-voice-settings"><div className="pw-voice-grid"><label><span><strong>Magyar válaszhang</strong><small>macOS · hu-HU · élő adapter</small></span><select aria-label="Magyar válaszhang" onChange={(event) => update({ voiceHungarian: event.target.value })} value={settings.voiceHungarian}>{options(hungarianVoices, settings.voiceHungarian)}</select><button onClick={() => void preview("hu")} type="button">▶ Hangminta</button></label><label><span><strong>Angol válaszhang</strong><small>macOS · en · élő adapter</small></span><select aria-label="Angol válaszhang" onChange={(event) => update({ voiceEnglish: event.target.value })} value={settings.voiceEnglish}>{options(englishVoices, settings.voiceEnglish)}</select><button onClick={() => void preview("en")} type="button">▶ Hangminta</button></label></div><button onClick={() => void activeDashboardGateway().stopResponse().then((result) => setNotice(result.human_message)).catch((error: unknown) => setNotice(error instanceof Error ? error.message : "A felolvasás nem állítható le."))} type="button">■ Aktív felolvasás leállítása</button><RangeControl label="Beszédsebesség" min={80} max={260} suffix=" szó/perc" value={settings.voiceRate} onChange={(voiceRate) => update({ voiceRate })} /><RangeControl label="Hangmagasság" min={0} max={100} suffix="%" value={settings.voicePitch} onChange={(voicePitch) => update({ voicePitch })} /><RangeControl label="Válaszhangerő" min={0} max={100} suffix="%" value={settings.voiceVolume} onChange={(voiceVolume) => update({ voiceVolume })} /><ControlledToggle label="Válaszok automatikus felolvasása" note="Írott és diktált üzenetek válaszai; a beszélgetési mód mindig hangos" value={settings.autoSpeakResponses} onChange={(autoSpeakResponses) => update({ autoSpeakResponses })} /><ControlledToggle label="Megszakítás saját beszédnél" note="A következő natív duplex adapterkapu használja; jelenleg válasz közben a mikrofon biztonságosan szünetel" value={settings.interruptOnUserSpeech} onChange={(interruptOnUserSpeech) => update({ interruptOnUserSpeech })} /><ControlledToggle label="Rendszerműveletek bemondása" note="Csak állapot és jóváhagyási eredmény, érzékeny tartalom nélkül" value={settings.announceSystemActions} onChange={(announceSystemActions) => update({ announceSystemActions })} /><div className="pw-settings-note"><small>MACOS HANGADAPTER · ALPHA</small><strong>A hanglista, a hangminta, a kiválasztott hang, a sebesség, a hangmagasság és a hangerő az élő Core Gatewayen keresztül érvényesül. A felolvasás már külön leállítható; a saját beszéddel történő automatikus megszakításhoz még visszhangszűrt duplex adapter szükséges.</strong></div></div>;
}
function AccessibilitySettings({ settings, update }: { settings: PersonalizationSettings; update: UpdatePersonalization }) { return <div className="pw-setting-stack"><SettingChoice label="Kontraszt" options={[{ id: "normal", label: "Normál" }, { id: "high", label: "Nagy" }]} setValue={(contrast) => update({ contrast: contrast as PersonalizationSettings["contrast"] })} value={settings.contrast} /><SettingChoice label="Színérzékelési szűrő" options={[{ id: "none", label: "Nincs" }, { id: "grayscale", label: "Szürkeárnyalat" }, { id: "protanopia", label: "Protanópia" }, { id: "deuteranopia", label: "Deuteranópia" }, { id: "tritanopia", label: "Tritanópia" }]} setValue={(colorFilter) => update({ colorFilter: colorFilter as PersonalizationSettings["colorFilter"] })} value={settings.colorFilter} /><ControlledToggle label="Mozgások csökkentése" note="Animációk és átmenetek minimalizálása" value={settings.reduceMotion} onChange={(reduceMotion) => update({ reduceMotion })} /><ControlledToggle label="Nagyobb kattintási célok" note="Legalább 44 képpontos vezérlők" value={settings.largeTargets} onChange={(largeTargets) => update({ largeTargets })} /><ControlledToggle label="Erős fókuszjelzés" note="Vastag, jól látható billentyűzetfókusz" value={settings.strongFocus} onChange={(strongFocus) => update({ strongFocus })} /><ControlledToggle label="Billentyűsúgó rámutatáskor" note="Rámutatáskor vagy fókuszálva megjelenik a gyorsbillentyű" value={settings.showShortcutHints} onChange={(showShortcutHints) => update({ showShortcutHints })} /><ControlledToggle label="Hivatkozások aláhúzása" note="A színtől független felismerhetőségért" value={settings.underlineLinks} onChange={(underlineLinks) => update({ underlineLinks })} /></div>; }
function TransferSettings({ exportSettings, replace, setNotice }: { exportSettings: () => string; replace: (settings: Partial<PersonalizationSettings>) => void; setNotice: (notice: string) => void }) { const [value, setValue] = useState(""); const doExport = async () => { const exported = exportSettings(); setValue(exported); try { await navigator.clipboard.writeText(exported); setNotice("A témaprofil a vágólapra került."); } catch { setNotice("A témaprofil megjelent a másolható mezőben."); } }; const doImport = () => { try { const parsed = JSON.parse(value); replace(parsed.settings ?? parsed); setNotice("A témaprofil sikeresen importálva."); } catch { setNotice("Az importált témaprofil nem érvényes JSON."); } }; return <div className="pw-transfer"><p>A profil nem tartalmaz jelszót, beszélgetést vagy rendszeradatot; csak vizuális beállításokat.</p><textarea aria-label="Témaprofil JSON" onChange={(event) => setValue(event.target.value)} placeholder="Ide illeszthető vagy innen másolható a témaprofil…" value={value} /><div><button onClick={() => void doExport()} type="button">Exportálás és másolás</button><button disabled={!value.trim()} onClick={doImport} type="button">Importálás</button></div></div>; }
function SettingChoice({ label, options, value, setValue }: { label: string; options: { id: string; label: string }[]; value: string; setValue: (value: string) => void }) { return <div className="pw-setting-choice"><strong>{label}</strong><div>{options.map((item) => <button aria-pressed={value === item.id} key={item.id} onClick={() => setValue(item.id)} type="button">{item.label}</button>)}</div></div>; }
function ColorControl({ label, value, onChange }: { label: string; value: string; onChange: (value: string) => void }) { return <label className="pw-color-control"><span><strong>{label}</strong><small>{value.toUpperCase()}</small></span><input aria-label={label} onChange={(event) => onChange(event.target.value)} type="color" value={value} /></label>; }
function RangeControl({ label, min, max, value, suffix, onChange }: { label: string; min: number; max: number; value: number; suffix: string; onChange: (value: number) => void }) { return <label className="pw-range-control"><span><strong>{label}</strong><output>{value}{suffix}</output></span><input max={max} min={min} onChange={(event) => onChange(Number(event.target.value))} type="range" value={value} /></label>; }
function ControlledToggle({ label, note, value, onChange }: { label: string; note: string; value: boolean; onChange: (value: boolean) => void }) { return <article className="pw-controlled-toggle"><div><strong>{label}</strong><small>{note}</small></div><button aria-pressed={value} onClick={() => onChange(!value)} type="button"><i /></button></article>; }

function GenericPreview({ surfaceId }: { surfaceId: string }) {
  const title = useMemo(() => surfaceId.charAt(0).toUpperCase() + surfaceId.slice(1), [surfaceId]);
  return <div className="preview-window-content"><SurfaceHeader detail="A részletes funkciófelület a következő batch része" eyebrow="FUNKCIÓABLAK" title={title} /><div className="pw-detail-state"><span>◫</span><h3>Előkészített felületi hely</h3><p>Az ablak mozgatása, méretezése, dokkolása és mentése már működik.</p><div><small>EREDITEMODELL</small><strong>PREVIEW</strong></div></div></div>;
}
