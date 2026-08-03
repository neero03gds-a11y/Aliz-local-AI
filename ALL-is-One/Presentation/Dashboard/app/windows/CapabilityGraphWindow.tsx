"use client";

import { useEffect, useMemo, useState } from "react";
import { activeDashboardGateway, type DashboardCapabilityGraph, type DashboardCapabilityGraphNode } from "../dashboard-contract";
import type { Locale } from "../localization";
import "./capability-graph.css";

type GraphTab = "capability" | "knowledge" | "memory";
type ViewNode = DashboardCapabilityGraphNode & { x: number; y: number };

const text = (locale: Locale, hu: string, en: string) => locale === "hu-HU" ? hu : en;

const previewNodes: Record<Exclude<GraphTab, "capability">, ViewNode[]> = {
  knowledge: [
    { node_id: "knowledge:system", label: "ALL-is-One", node_type: "system", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 50, y: 48 },
    { node_id: "knowledge:architecture", label: "Rendszerarchitektúra", node_type: "knowledge", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 28, y: 31 },
    { node_id: "knowledge:handoff", label: "Dashboard handoff", node_type: "knowledge", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 70, y: 68 },
  ],
  memory: [
    { node_id: "memory:system", label: "ALL-is-One", node_type: "system", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 50, y: 48 },
    { node_id: "memory:preferences", label: "Felületi preferenciák", node_type: "memory", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 27, y: 32 },
    { node_id: "memory:decisions", label: "Jóváhagyott döntések", node_type: "memory", status: "planned", source: "PREVIEW fixture", confidence: 0, x: 72, y: 66 },
  ],
};

function positionNodes(nodes: DashboardCapabilityGraphNode[]): ViewNode[] {
  const ordered = [...nodes].sort((a, b) => a.node_id.localeCompare(b.node_id));
  const systemIndex = ordered.findIndex((node) => node.node_type === "system");
  return ordered.map((node, index) => {
    if (index === systemIndex) return { ...node, x: 50, y: 50 };
    const slot = index > systemIndex && systemIndex >= 0 ? index - 1 : index;
    const count = Math.max(1, ordered.length - (systemIndex >= 0 ? 1 : 0));
    const angle = (Math.PI * 2 * slot) / count - Math.PI / 2;
    return { ...node, x: 50 + Math.cos(angle) * 36, y: 50 + Math.sin(angle) * 36 };
  });
}

export function CapabilityGraphWindow({ locale }: { locale: Locale }) {
  const tabs = [{ id: "capability", hu: "Képességek", en: "Capabilities" }, { id: "knowledge", hu: "Tudás", en: "Knowledge" }, { id: "memory", hu: "Memória", en: "Memory" }] as const;
  const [tab, setTab] = useState<GraphTab>("capability");
  const [graph, setGraph] = useState<DashboardCapabilityGraph | null>(null);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [typeFilter, setTypeFilter] = useState("all");
  const [stateFilter, setStateFilter] = useState("all");
  const [zoom, setZoom] = useState(1);
  const [selectedId, setSelectedId] = useState("");

  useEffect(() => {
    let active = true;
    void activeDashboardGateway().getCapabilityGraph().then((snapshot) => {
      if (!active) return;
      setGraph(snapshot);
      setSelectedId(snapshot.nodes.find((node) => node.node_type === "system")?.node_id || snapshot.nodes[0]?.node_id || "");
      setError("");
    }).catch((reason: unknown) => {
      if (!active) return;
      setError(reason instanceof Error ? reason.message : text(locale, "A képességháló nem érhető el.", "The capability graph is unavailable."));
    });
    return () => { active = false; };
  }, [locale]);

  const nodes = useMemo(() => tab === "capability" ? positionNodes(graph?.nodes || []) : previewNodes[tab], [graph, tab]);
  const types = ["all", ...new Set(nodes.map((node) => node.node_type))];
  const states = ["all", ...new Set(nodes.map((node) => node.status))];
  const visible = nodes.filter((node) => (typeFilter === "all" || node.node_type === typeFilter) && (stateFilter === "all" || node.status === stateFilter) && node.label.toLocaleLowerCase(locale).includes(query.toLocaleLowerCase(locale)));
  const selected = nodes.find((node) => node.node_id === selectedId) || visible[0] || nodes[0];
  const live = tab === "capability" && graph?.origin === "live";
  const dependencies = selected && graph && tab === "capability" ? graph.edges.filter((edge) => edge.source_id === selected.node_id || edge.target_id === selected.node_id) : [];
  const selectTab = (next: GraphTab) => { setTab(next); setTypeFilter("all"); setStateFilter("all"); setSelectedId(""); };

  return <div className="preview-window-content capability-graph-window">
    <div className="pw-surface-header"><div><p>{text(locale, "MEMÓRIA ÉS TUDÁS", "MEMORY AND KNOWLEDGE")}</p><h2>{text(locale, "Kapcsolati térkép", "Relationship map")}</h2><span>{text(locale, "Hiteles képességháló, elkülönített tudás- és memóriaterv", "Verified capability graph with separate knowledge and memory plans")}</span></div><b>{live ? "LIVE" : "PREVIEW"}</b></div>
    <div className={`pw-preview-warning ${live ? "is-live" : ""}`} role="status">◇ <strong>{live ? text(locale, "LIVE — Core által hitelesített snapshot", "LIVE — Core-verified snapshot") : text(locale, "PREVIEW — nem élő rendszeradat", "PREVIEW — not live system data")}</strong><span>{live ? `${graph?.snapshot_id || ""} · ${graph?.nodes.length || 0} node · ${graph?.edges.length || 0} edge` : error || text(locale, "A Tudás és Memória lap még felületi minta.", "Knowledge and Memory are still interface samples.")}</span></div>
    <nav aria-label={text(locale, "Hálótípus", "Graph type")} className="pw-tabs graph-tabs">{tabs.map((item) => <button aria-pressed={tab === item.id} key={item.id} onClick={() => selectTab(item.id)} type="button">{text(locale, item.hu, item.en)}</button>)}</nav>
    <div className="pw-graph-toolbar"><label className="pw-inline-search"><span>⌕</span><input aria-label={text(locale, "Csomópont keresése", "Search nodes")} onChange={(event) => setQuery(event.target.value)} placeholder={text(locale, "Keresés a hálóban…", "Search the graph…")} value={query} /></label><label><span>{text(locale, "Típus", "Type")}</span><select onChange={(event) => setTypeFilter(event.target.value)} value={typeFilter}>{types.map((type) => <option key={type} value={type}>{type === "all" ? text(locale, "Minden típus", "All types") : type}</option>)}</select></label><label><span>{text(locale, "Állapot", "State")}</span><select onChange={(event) => setStateFilter(event.target.value)} value={stateFilter}>{states.map((state) => <option key={state} value={state}>{state === "all" ? text(locale, "Minden állapot", "All states") : state}</option>)}</select></label><div className="pw-graph-zoom"><button onClick={() => setZoom((value) => Math.max(.75, value - .25))} type="button">−</button><output>{Math.round(zoom * 100)}%</output><button onClick={() => setZoom((value) => Math.min(1.5, value + .25))} type="button">＋</button><button onClick={() => setZoom(1)} type="button">◎ {text(locale, "Középre", "Center")}</button></div></div>
    <div className="pw-graph-layout"><section className="pw-graph-stage"><div className="pw-graph-canvas" style={{ transform: `scale(${zoom})` }}>{visible.map((node) => <button aria-pressed={selected?.node_id === node.node_id} className={`pw-graph-node type-${node.node_type} state-${node.status}`} key={node.node_id} onClick={() => setSelectedId(node.node_id)} style={{ left: `${node.x}%`, top: `${node.y}%` }} type="button"><i>{node.node_type === "system" ? "◎" : node.status === "missing" ? "!" : "◇"}</i><span>{node.label}</span><small>{node.capability_level == null ? node.node_type : `CL${node.capability_level}`} · {node.status}</small></button>)}</div><div className="pw-graph-mobile-list">{visible.map((node) => <button key={node.node_id} onClick={() => setSelectedId(node.node_id)} type="button"><i className={`state-${node.status}`}>◇</i><span><strong>{node.label}</strong><small>{node.node_type} · {node.status}</small></span><b>›</b></button>)}</div></section>{selected && <aside aria-live="polite" className="pw-graph-detail"><header><small>{live ? "CORE SNAPSHOT" : "PREVIEW"}</small><h3>{selected.label}</h3><em className={`state-${selected.status}`}>{selected.status}</em></header><dl><div><dt>{text(locale, "Típus", "Type")}</dt><dd>{selected.node_type}</dd></div><div><dt>Capability Level</dt><dd>{selected.capability_level == null ? "—" : `CL${selected.capability_level}`}</dd></div><div><dt>{text(locale, "Platform", "Platform")}</dt><dd>{selected.platform || "—"}</dd></div><div><dt>{text(locale, "Eredet", "Origin")}</dt><dd>{selected.source}</dd></div><div><dt>{text(locale, "Bizonyosság", "Confidence")}</dt><dd>{Math.round(selected.confidence * 100)}%</dd></div><div><dt>{text(locale, "Kockázat", "Risk")}</dt><dd>{selected.risk || "—"}</dd></div></dl><section><strong>{text(locale, "Kapcsolatok", "Connections")}</strong>{dependencies.length ? <ul>{dependencies.map((edge) => <li key={`${edge.source_id}:${edge.target_id}:${edge.edge_type}`}>{edge.edge_type}: {edge.source_id === selected.node_id ? edge.target_id : edge.source_id}</li>)}</ul> : <p>{text(locale, "Nincs jelzett kapcsolat.", "No listed connection.")}</p>}</section></aside>}</div>
  </div>;
}
