"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import type { Locale } from "../localization";
import "./timeline-universe.css";

export type TimelineWidgetState = "idle" | "working" | "speaking";

export function TimelineWidgetVisual({ state }: { state: TimelineWidgetState }) {
  return <span aria-hidden="true" className={`timeline-widget-visual timeline-widget-${state}`}>
    <i className="timeline-widget-axis" />
    <i className="timeline-widget-orbit orbit-one" />
    <i className="timeline-widget-orbit orbit-two" />
    <i className="timeline-widget-node node-past" />
    <i className="timeline-widget-node node-future" />
    <i className="timeline-widget-now" />
  </span>;
}

type ContextPanel = "clock" | "calendar" | "weather" | "location";

export function TimelineContextUtilities({ locale }: { locale: Locale }) {
  const [active, setActive] = useState<ContextPanel | null>(null);
  const [now, setNow] = useState(() => new Date());
  const returnFocus = useRef<HTMLButtonElement | null>(null);
  const hu = locale === "hu-HU";
  useEffect(() => {
    const timer = window.setInterval(() => setNow(new Date()), 30_000);
    return () => window.clearInterval(timer);
  }, []);
  useEffect(() => {
    if (!active) return;
    const close = (event: KeyboardEvent) => {
      if (event.key === "Escape") { setActive(null); window.setTimeout(() => returnFocus.current?.focus(), 0); }
    };
    window.addEventListener("keydown", close);
    return () => window.removeEventListener("keydown", close);
  }, [active]);
  const time = useMemo(() => new Intl.DateTimeFormat(locale, { hour: "2-digit", minute: "2-digit" }).format(now), [locale, now]);
  const date = useMemo(() => new Intl.DateTimeFormat(locale, { month: "short", day: "numeric" }).format(now), [locale, now]);
  const buttons: Array<{ id: ContextPanel; icon: string; primary: string; secondary: string }> = [
    { id: "clock", icon: "◷", primary: time, secondary: hu ? "Helyi idő" : "Local time" },
    { id: "calendar", icon: "▣", primary: date, secondary: hu ? "Naptár" : "Calendar" },
    { id: "weather", icon: "☁", primary: "—", secondary: hu ? "Nincs adat" : "No data" },
    { id: "location", icon: "⌖", primary: "—", secondary: hu ? "Nincs forrás" : "No source" },
  ];
  const detail = active === "clock"
    ? { title: hu ? "Helyi idő" : "Local time", body: `${time} · ${Intl.DateTimeFormat().resolvedOptions().timeZone}` }
    : active === "calendar"
      ? { title: hu ? "Naptár" : "Calendar", body: hu ? "A vizuális belépési pont kész. Az élő eseményadat a jóváhagyott Calendar Gatewayhez csatlakozik." : "The visual entry point is ready. Live events connect through the approved Calendar Gateway." }
      : active === "weather"
        ? { title: hu ? "Időjárás" : "Weather", body: hu ? "Nincs hitelesített időjárási adatforrás beállítva." : "No verified weather source is configured." }
        : { title: hu ? "Hely" : "Location", body: hu ? "Nincs hitelesített helyforrás beállítva." : "No verified location source is configured." };
  return <div className="timeline-context-wrap">
    <div aria-label={hu ? "Környezeti információk" : "Environment information"} className="timeline-context-strip" role="group">
      {buttons.map((button) => <button aria-expanded={active === button.id} key={button.id} onClick={(event) => { returnFocus.current = event.currentTarget; setActive((value) => value === button.id ? null : button.id); }} type="button"><span>{button.icon}</span><strong>{button.primary}</strong><small>{button.secondary}</small></button>)}
    </div>
    {active && <section aria-live="polite" className="timeline-context-panel"><div><strong>{detail.title}</strong><p>{detail.body}</p></div><button aria-label={hu ? "Bezárás" : "Close"} onClick={() => { setActive(null); returnFocus.current?.focus(); }} type="button">×</button></section>}
  </div>;
}
