"use client";

import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent as ReactPointerEvent } from "react";
import Image from "next/image";
import { CinematicEarthVisual } from "../../components/orbital/CinematicEarthVisual";
import { createDashboardIntent, previewDashboardGateway } from "../dashboard-contract";
import { messages, type Locale, type MessageKey } from "../localization";
import { PersonalizationProvider, personalizationPresentation, usePersonalization } from "../personalization";
import { navigationKeys, previewMetrics } from "../state/preview-data";
import { DashboardWidget } from "../widget/DashboardWidget";
import { PreviewWindowContent } from "../windows/PreviewWindowContent";
import "./shell.css";

type ViewMode = "static" | "orbital";
type ChatMode = "write" | "dictate" | "talk";
type PreviewMessage = { id: string; origin: "human" | "ai" | "system"; text: string; status?: "streaming" | "ready" };
type ResizeMode = "move" | "n" | "e" | "s" | "w" | "ne" | "se" | "sw" | "nw";
type DockMode = "none" | "left" | "right" | "top-left" | "top-right" | "bottom-left" | "bottom-right";
type ShellWindow = {
  id: string; title: string; x: number; y: number; width: number; height: number; minimized: boolean; maximized: boolean;
  dock: DockMode; z: number; previousGeometry?: { x: number; y: number; width: number; height: number };
};

const navIcons: Record<(typeof navigationKeys)[number], string> = {
  overview: "⌂", conversation: "◌", tasks: "✓", approvals: "◇", system: "◎", knowledge: "◫", providers: "✦",
  capabilities: "✧", integrations: "⌘", platform: "▱", monitors: "▥", activity: "⌁", owner: "●", settings: "⚙",
};
const shellText = (locale: Locale, hu: string, en: string) => locale === "hu-HU" ? hu : en;

function useFocusBoundary(active: boolean, selector: string) {
  const returnFocusRef = useRef<HTMLElement | null>(null);
  useEffect(() => {
    if (!active) return;
    returnFocusRef.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    const container = document.querySelector<HTMLElement>(selector);
    if (!container) return;
    const focusableSelector = 'button:not([disabled]), input:not([disabled]), textarea:not([disabled]), select:not([disabled]), [href], [tabindex]:not([tabindex="-1"])';
    const focusables = Array.from(container.querySelectorAll<HTMLElement>(focusableSelector));
    window.setTimeout(() => focusables[0]?.focus(), 0);
    const containFocus = (event: KeyboardEvent) => {
      if (event.key !== "Tab") return;
      const current = Array.from(container.querySelectorAll<HTMLElement>(focusableSelector)).filter((item) => !item.hidden);
      if (!current.length) { event.preventDefault(); container.focus(); return; }
      const first = current[0]; const last = current[current.length - 1];
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
    };
    container.addEventListener("keydown", containFocus);
    return () => { container.removeEventListener("keydown", containFocus); window.setTimeout(() => returnFocusRef.current?.focus(), 0); };
  }, [active, selector]);
}

export function DashboardShell() {
  return <PersonalizationProvider><PersonalizedDashboardShell /></PersonalizationProvider>;
}

function PersonalizedDashboardShell() {
  const { settings } = usePersonalization();
  const presentation = personalizationPresentation(settings);
  const [locale, setLocale] = useState<Locale>("hu-HU");
  const [view, setView] = useState<ViewMode>("static");
  const [sidebarMode, setSidebarMode] = useState<"open" | "compact">("open");
  const [activeNav, setActiveNav] = useState<(typeof navigationKeys)[number]>("overview");
  const [chatMode, setChatMode] = useState<ChatMode>("write");
  const [chatOpen, setChatOpen] = useState(true);
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState<PreviewMessage[]>([
    { id: "welcome", origin: "ai", text: "Jó napot, Gábor! A Dashboard előnézeti munkamenete készen áll.", status: "ready" },
  ]);
  const [commandPaletteOpen, setCommandPaletteOpen] = useState(false);
  const [commandQuery, setCommandQuery] = useState("");
  const [notificationCenterOpen, setNotificationCenterOpen] = useState(false);
  const [approvalReviewOpen, setApprovalReviewOpen] = useState(false);
  const [announcement, setAnnouncement] = useState("");
  const [windows, setWindows] = useState<ShellWindow[]>([]);
  const [windowSequence, setWindowSequence] = useState(10);
  const [snapTarget, setSnapTarget] = useState<Exclude<DockMode, "none"> | "maximize" | null>(null);
  const [shelfMenu, setShelfMenu] = useState<string | null>(null);
  const [userMenuOpen, setUserMenuOpen] = useState(false);
  const [windowMenuOpen, setWindowMenuOpen] = useState(false);
  const [widgetVisible, setWidgetVisible] = useState(false);
  const [dashboardCollapsed, setDashboardCollapsed] = useState(false);
  const [resetConfirm, setResetConfirm] = useState(false);
  useFocusBoundary(commandPaletteOpen, ".command-palette");
  useFocusBoundary(resetConfirm, ".reset-modal");
  useFocusBoundary(approvalReviewOpen, ".approval-review-modal");
  useFocusBoundary(userMenuOpen, ".user-hub-menu");
  useFocusBoundary(windowMenuOpen, ".window-global-menu");
  useFocusBoundary(notificationCenterOpen, ".notification-center");
  const windowAction = useRef<{ id: string; mode: ResizeMode; startX: number; startY: number; x: number; y: number; width: number; height: number } | null>(null);
  const layoutHydrated = useRef(false);
  const copy = useMemo(() => messages(locale), [locale]);
  const chatLineCount = Math.min(10, Math.max(1, message.split("\n").reduce((total, line) => total + Math.max(1, Math.ceil(line.length / 68)), 0)));
  const chatStyle = { "--orbital-chat-height": `${112 + (chatLineCount - 1) * 22}px` } as CSSProperties;

  useEffect(() => {
    const timer = window.setTimeout(() => { if (window.matchMedia("(max-width: 860px)").matches) setSidebarMode("compact"); }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  const fitGeometry = (item: ShellWindow) => {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    const nextWidth = Math.min(Math.max(320, item.width), Math.max(320, width - 16));
    const nextHeight = Math.min(Math.max(220, item.height), Math.max(220, height - 16));
    return { ...item, width: nextWidth, height: nextHeight, x: Math.max(8, Math.min(item.x, width - nextWidth - 8)), y: Math.max(8, Math.min(item.y, height - nextHeight - 8)) };
  };

  useEffect(() => {
    const timer = window.setTimeout(() => {
      try {
        const stored = window.localStorage.getItem("all-is-one-shell-layout-v1");
        if (stored) {
          const parsed = (JSON.parse(stored) as Partial<ShellWindow>[]).filter((item) => item.id && item.title).map((item, index) => ({
            id: item.id!, title: item.title!, x: Number.isFinite(item.x) ? item.x! : 58 + index * 34, y: Number.isFinite(item.y) ? item.y! : 46 + index * 30,
            width: Number.isFinite(item.width) ? item.width! : 470, height: Number.isFinite(item.height) ? item.height! : 320,
            minimized: Boolean(item.minimized), maximized: Boolean(item.maximized), dock: item.dock ?? "none", z: Number.isFinite(item.z) ? item.z! : 10 + index,
            previousGeometry: item.previousGeometry,
          }));
          setWindows(parsed.map((item) => fitGeometry(item)));
        }
      } catch {
        window.localStorage.removeItem("all-is-one-shell-layout-v1");
      } finally {
        layoutHydrated.current = true;
      }
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  useEffect(() => {
    if (!layoutHydrated.current) return;
    window.localStorage.setItem("all-is-one-shell-layout-v1", JSON.stringify(windows));
  }, [windows]);

  useEffect(() => {
    const onPointerMove = (event: PointerEvent) => {
      const action = windowAction.current;
      if (!action) return;
      const dx = event.clientX - action.startX;
      const dy = event.clientY - action.startY;
      if (action.mode === "move") {
        const corner = 84;
        if (event.clientX < corner && event.clientY < 120) setSnapTarget("top-left");
        else if (event.clientX > window.innerWidth - corner && event.clientY < 120) setSnapTarget("top-right");
        else if (event.clientX < corner && event.clientY > window.innerHeight - corner) setSnapTarget("bottom-left");
        else if (event.clientX > window.innerWidth - corner && event.clientY > window.innerHeight - corner) setSnapTarget("bottom-right");
        else if (event.clientX < 30) setSnapTarget("left");
        else if (event.clientX > window.innerWidth - 30) setSnapTarget("right");
        else if (event.clientY < 88) setSnapTarget("maximize");
        else setSnapTarget(null);
      }
      setWindows((current) => current.map((item) => {
        if (item.id !== action.id) return item;
        let { x, y, width, height } = action;
        if (action.mode === "move") return fitGeometry({ ...item, x: x + dx, y: y + dy, dock: "none", maximized: false });
        if (action.mode.includes("e")) width = Math.max(320, width + dx);
        if (action.mode.includes("s")) height = Math.max(220, height + dy);
        if (action.mode.includes("w")) { const change = Math.min(dx, width - 320); x += change; width -= change; }
        if (action.mode.includes("n")) { const change = Math.min(dy, height - 220); y += change; height -= change; }
        return fitGeometry({ ...item, x, y, width, height, dock: "none", maximized: false });
      }));
    };
    const onPointerUp = (event: PointerEvent) => {
      const action = windowAction.current;
      if (!action) return;
      windowAction.current = null;
      setSnapTarget(null);
      if (action.mode !== "move") return;
      const corner = 84;
      if (event.clientX < corner && event.clientY < 120) dockWindow(action.id, "top-left");
      else if (event.clientX > window.innerWidth - corner && event.clientY < 120) dockWindow(action.id, "top-right");
      else if (event.clientX < corner && event.clientY > window.innerHeight - corner) dockWindow(action.id, "bottom-left");
      else if (event.clientX > window.innerWidth - corner && event.clientY > window.innerHeight - corner) dockWindow(action.id, "bottom-right");
      else if (event.clientX < 30) dockWindow(action.id, "left");
      else if (event.clientX > window.innerWidth - 30) dockWindow(action.id, "right");
      else if (event.clientY < 88) toggleMaximize(action.id, true);
    };
    const onResize = () => setWindows((current) => current.map((item) => fitGeometry(item)));
    window.addEventListener("pointermove", onPointerMove);
    window.addEventListener("pointerup", onPointerUp);
    window.addEventListener("resize", onResize);
    return () => { window.removeEventListener("pointermove", onPointerMove); window.removeEventListener("pointerup", onPointerUp); window.removeEventListener("resize", onResize); };
  }, []);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setCommandPaletteOpen(true);
        window.setTimeout(() => document.getElementById("command-input")?.focus(), 0);
      }
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "l") {
        event.preventDefault();
        setChatOpen(true);
        window.setTimeout(() => document.getElementById("chat-input")?.focus(), 0);
      }
      if ((event.metaKey || event.ctrlKey) && event.shiftKey && event.key.toLowerCase() === "a") { event.preventDefault(); setApprovalReviewOpen(true); }
      if (event.key === "Escape") { setUserMenuOpen(false); setWindowMenuOpen(false); setShelfMenu(null); setResetConfirm(false); setCommandPaletteOpen(false); setNotificationCenterOpen(false); setApprovalReviewOpen(false); }
      const navigationSelector = userMenuOpen ? ".user-hub-menu" : windowMenuOpen ? ".window-global-menu" : shelfMenu ? ".shelf-menu" : commandPaletteOpen ? ".command-palette" : null;
      if (navigationSelector && ["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key)) {
        const container = document.querySelector<HTMLElement>(navigationSelector);
        const controls = container ? Array.from(container.querySelectorAll<HTMLElement>('button:not([disabled]), input:not([disabled])')).filter((item) => !item.hidden) : [];
        if (controls.length) {
          event.preventDefault();
          const currentIndex = controls.indexOf(document.activeElement as HTMLElement);
          const nextIndex = event.key === "Home" ? 0 : event.key === "End" ? controls.length - 1 : event.key === "ArrowDown" ? (currentIndex + 1 + controls.length) % controls.length : (currentIndex - 1 + controls.length) % controls.length;
          controls[nextIndex].focus();
          return;
        }
      }
      const active = [...windows].sort((a, b) => b.z - a.z).find((item) => !item.minimized);
      if (!active) return;
      const commandKey = event.metaKey || event.ctrlKey;
      if (commandKey && event.key.toLowerCase() === "m") { event.preventDefault(); setWindows((current) => current.map((item) => item.id === active.id ? { ...item, minimized: true } : item)); }
      if (commandKey && event.shiftKey && event.key.toLowerCase() === "f") { event.preventDefault(); toggleMaximize(active.id); }
      if (commandKey && event.key.toLowerCase() === "w") { event.preventDefault(); setWindows((current) => current.filter((item) => item.id !== active.id)); }
      if (commandKey && event.altKey && ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].includes(event.key)) {
        event.preventDefault();
        if (event.key === "ArrowLeft") dockWindow(active.id, "left");
        else if (event.key === "ArrowRight") dockWindow(active.id, "right");
        else if (event.key === "ArrowUp") toggleMaximize(active.id, true);
        else restoreGeometry(active.id);
        setAnnouncement(shellText(locale, "Az aktív ablak billentyűzettel átrendezve.", "The active window was rearranged with the keyboard."));
        return;
      }
      if (event.altKey && ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].includes(event.key)) {
        event.preventDefault();
        const step = 16;
        setWindows((current) => current.map((item) => {
          if (item.id !== active.id || item.maximized || item.dock !== "none") return item;
          if (event.shiftKey) {
            const width = Math.max(320, item.width + (event.key === "ArrowRight" ? step : event.key === "ArrowLeft" ? -step : 0));
            const height = Math.max(220, item.height + (event.key === "ArrowDown" ? step : event.key === "ArrowUp" ? -step : 0));
            return fitGeometry({ ...item, width, height });
          }
          return fitGeometry({ ...item, x: item.x + (event.key === "ArrowRight" ? step : event.key === "ArrowLeft" ? -step : 0), y: item.y + (event.key === "ArrowDown" ? step : event.key === "ArrowUp" ? -step : 0) });
        }));
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [windows, userMenuOpen, windowMenuOpen, shelfMenu, commandPaletteOpen, locale]);

  const submitMessage = async () => {
    const trimmed = message.trim();
    if (!trimmed) return;
    await previewDashboardGateway.sendIntent(createDashboardIntent("communication.message.submit", "communication", { message: trimmed, mode: chatMode }));
    setChatHistory((current) => [...current, { id: `human-${Date.now()}`, origin: "human", text: trimmed, status: "ready" }, { id: `ai-${Date.now()}`, origin: "ai", text: "PREVIEW válasz: az üzenetet rögzítettem a helyi felületi állapotban. Valós művelet nem indult.", status: "ready" }]);
    setMessage("");
    setAnnouncement(locale === "hu-HU" ? "Az előnézeti üzenet elküldve." : "Preview message sent.");
  };

  const openSurface = (id: string, title: string) => {
    setWindowSequence((value) => value + 1);
    setAnnouncement(shellText(locale, `${title} ablak megnyitva vagy előtérbe hozva.`, `${title} window opened or brought to front.`));
    setWindows((current) => {
      const existing = current.find((item) => item.id === id);
      if (existing) return current.map((item) => item.id === id ? { ...item, minimized: false, z: windowSequence + 1 } : item);
      const preferredSize = id === "settings" ? { width: 820, height: 680 } : { width: 590, height: 480 };
      return [...current, { id, title, x: 58 + current.length * 34, y: 46 + current.length * 30, ...preferredSize, minimized: false, maximized: false, dock: "none", z: windowSequence + 1 }];
    });
  };

  const openWindow = (key: (typeof navigationKeys)[number]) => openSurface(key, copy[key as MessageKey]);

  const beginWindowAction = (event: ReactPointerEvent, item: ShellWindow, mode: ResizeMode) => {
    if (item.maximized || item.dock !== "none") return;
    event.preventDefault();
    event.stopPropagation();
    setWindowSequence((value) => value + 1);
    setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, z: windowSequence + 1 } : entry));
    windowAction.current = { id: item.id, mode, startX: event.clientX, startY: event.clientY, x: item.x, y: item.y, width: item.width, height: item.height };
  };

  function toggleMaximize(id: string, force = false) {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    setWindows((current) => current.map((item) => {
      if (item.id !== id) return item;
      if (item.maximized && !force && item.previousGeometry) return { ...item, ...item.previousGeometry, maximized: false, dock: "none", previousGeometry: undefined };
      if (force && item.maximized) return item;
      return { ...item, previousGeometry: { x: item.x, y: item.y, width: item.width, height: item.height }, x: 8, y: 8, width: width - 16, height: height - 16, maximized: true, dock: "none" };
    }));
  }

  function dockWindow(id: string, dock: Exclude<DockMode, "none">) {
    const layer = document.querySelector<HTMLElement>(".window-layer");
    const width = layer?.clientWidth ?? window.innerWidth;
    const height = layer?.clientHeight ?? window.innerHeight - 64;
    const isLeft = dock.includes("left");
    const isRight = dock.includes("right");
    const isQuarter = dock.includes("top") || dock.includes("bottom");
    setWindows((current) => current.map((item) => item.id === id ? {
      ...item,
      previousGeometry: item.dock === "none" && !item.maximized ? { x: item.x, y: item.y, width: item.width, height: item.height } : item.previousGeometry,
      x: isLeft ? 8 : isRight ? width / 2 + 4 : item.x,
      y: dock.includes("bottom") ? height / 2 + 4 : 8,
      width: width / 2 - 12,
      height: isQuarter ? height / 2 - 12 : height - 16,
      dock, maximized: false,
    } : item));
  }

  const restoreGeometry = (id: string) => setWindows((current) => current.map((item) => item.id === id && item.previousGeometry ? { ...item, ...item.previousGeometry, dock: "none", maximized: false, previousGeometry: undefined } : item));
  const resetLayout = () => {
    window.localStorage.removeItem("all-is-one-shell-layout-v1");
    setWindows([]);
    setResetConfirm(false);
    setUserMenuOpen(false);
    setWindowMenuOpen(false);
    setAnnouncement(shellText(locale, "Az ablakelrendezés alaphelyzetbe állt.", "The window layout has been reset."));
  };

  return (
    <main className={`dashboard-shell sidebar-${sidebarMode} view-${view} ${dashboardCollapsed ? "widget-only" : ""} ${presentation.className}`} style={presentation.style}>
      <a className="skip-link" href="#main-workspace">{copy.workspace}</a>
      <header className="global-header">
        <div className="brand-block">
          <button aria-label={copy.sidebarToggle} className="icon-button sidebar-toggle" onClick={() => setSidebarMode((value) => value === "open" ? "compact" : "open")} type="button">☰</button>
          <div className="user-hub">
            <button aria-expanded={userMenuOpen} aria-haspopup="menu" className="user-hub-button" onClick={() => setUserMenuOpen((value) => !value)} type="button"><span>G</span><b>Gábor</b><small>⌄</small></button>
            {userMenuOpen && <section className="user-hub-menu" role="menu">
              <header><span>G</span><div><strong>Gábor</strong><small>{copy.sessionActive} · {copy.dataLocal}</small></div><i /></header>
              <div className="user-menu-group"><p>{shellText(locale, "SZEMÉLYES", "PERSONAL")}</p><button onClick={() => { setUserMenuOpen(false); openWindow("owner"); }} role="menuitem" type="button"><span>●</span><div><strong>{copy.owner}</strong><small>{shellText(locale, "Profil, azonosság és munkamenet", "Profile, identity and session")}</small></div><b>›</b></button><button onClick={() => setLocale((value) => value === "hu-HU" ? "en-US" : "hu-HU")} role="menuitem" type="button"><span>文</span><div><strong>{copy.language}</strong><small>{locale}</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openWindow("settings"); }} role="menuitem" type="button"><span>◐</span><div><strong>{shellText(locale, "Megjelenés és felület", "Appearance and interface")}</strong><small>{shellText(locale, "Téma, betűméret és Dashboard", "Theme, font size and Dashboard")}</small></div><b>›</b></button></div>
              <div className="user-menu-group"><p>{shellText(locale, "RENDSZER", "SYSTEM")}</p><button onClick={() => { setUserMenuOpen(false); openWindow("settings"); }} role="menuitem" type="button"><span>⚙</span><div><strong>{copy.settings}</strong><small>{shellText(locale, "Rendszer, hang és szolgáltatók", "System, audio and providers")}</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openSurface("security", shellText(locale, "Biztonsági központ", "Security center")); }} role="menuitem" type="button"><span>◇</span><div><strong>{shellText(locale, "Biztonság és adatvédelem", "Security and privacy")}</strong><small>{shellText(locale, "Engedélyek és adatút", "Permissions and data route")}</small></div><b>›</b></button><button onClick={() => { setUserMenuOpen(false); openWindow("system"); }} role="menuitem" type="button"><span>◎</span><div><strong>{shellText(locale, "Rendszer és diagnosztika", "System and diagnostics")}</strong><small>{shellText(locale, "Állapot, naplók és környezet", "Status, logs and environment")}</small></div><b>›</b></button></div>
              <footer><button onClick={() => setResetConfirm(true)} type="button">{shellText(locale, "Elrendezés alaphelyzetbe állítása", "Reset layout")}</button><span>{copy.preview}</span></footer>
            </section>}
          </div>
          <div><strong aria-label={copy.appName} className="brand-wordmark"><span>ALL</span><span>-is-</span><span>One</span></strong><small>{copy.theme}</small></div>
          <span className="origin-badge">{copy.preview}</span>
        </div>
        <div aria-label="Nézet" className="view-switch" role="group">
          <button aria-pressed={view === "static"} onClick={() => setView("static")} type="button">▦ <span>{copy.viewStatic}</span></button>
          <button aria-pressed={view === "orbital"} onClick={() => setView("orbital")} type="button">◎ <span>{copy.viewOrbital}</span></button>
        </div>
        <div className="core-status" title={`${copy.sessionActive} · ${copy.dataLocal}`}><i /><span><strong>{copy.coreReady}</strong><small>{copy.sessionActive} · {copy.dataLocal}</small></span></div>
        <label className="command-field" data-shortcut={shellText(locale, "Parancspaletta · ⌘/Ctrl K", "Command palette · ⌘/Ctrl K")}><span>⌕</span><input id="command-input" aria-keyshortcuts="Meta+K Control+K" aria-label={copy.command} onChange={(event) => { setCommandQuery(event.target.value); setCommandPaletteOpen(true); }} onFocus={() => setCommandPaletteOpen(true)} placeholder={copy.command} value={commandQuery} /><kbd>⌘ K</kbd></label>
        <div className="header-actions">
          {!chatOpen && <button aria-keyshortcuts="Meta+L Control+L" aria-label={copy.expandChat} className="chat-reopen-button" data-shortcut={shellText(locale, "Chat megnyitása · ⌘/Ctrl L", "Open chat · ⌘/Ctrl L")} onClick={() => setChatOpen(true)} title={copy.expandChat} type="button"><span>◌</span><b>Chat</b></button>}
          <button aria-label={shellText(locale, "Dashboard összecsukása Widget nézetbe", "Collapse Dashboard to Widget view")} aria-pressed={dashboardCollapsed} className="widget-launcher" onClick={() => { setWidgetVisible(true); setDashboardCollapsed(true); }} type="button"><Image alt="" height={20} src="/all-is-one-icon.png" unoptimized width={20} /><span>Widget</span></button>
          <div className="window-menu-wrap"><button aria-expanded={windowMenuOpen} aria-haspopup="menu" className="window-center-button" onClick={() => setWindowMenuOpen((value) => !value)} title={shellText(locale, "Ablakkezelés", "Window management")} type="button"><span>□</span><b>{shellText(locale, "Ablakok", "Windows")}</b></button>{windowMenuOpen && <div className="window-global-menu" role="menu"><p>{shellText(locale, "ABLAKKEZELÉS", "WINDOW MANAGEMENT")}</p><button onClick={() => { setWindows((current) => current.map((item) => ({ ...item, minimized: false }))); setWindowMenuOpen(false); setAnnouncement(shellText(locale, "Minden ablak megjelent.", "All windows are visible.")); }} role="menuitem" type="button"><span>□</span><div><strong>{shellText(locale, "Minden ablak megjelenítése", "Show all windows")}</strong><small>{shellText(locale, "Minimalizált panelek visszaállítása", "Restore minimized panels")}</small></div></button><button onClick={() => { setWindows((current) => current.map((item) => ({ ...item, minimized: true }))); setWindowMenuOpen(false); setAnnouncement(shellText(locale, "Minden ablak az Ablakpolcra került.", "All windows moved to the Window Shelf.")); }} role="menuitem" type="button"><span>−</span><div><strong>{shellText(locale, "Minden ablak elrejtése", "Hide all windows")}</strong><small>{shellText(locale, "Panelek áthelyezése az Ablakpolcra", "Move panels to the Window Shelf")}</small></div></button><button onClick={() => { setWindowMenuOpen(false); setResetConfirm(true); }} role="menuitem" type="button"><span>↺</span><div><strong>{shellText(locale, "Elrendezés alaphelyzetbe állítása", "Reset layout")}</strong><small>{shellText(locale, "Mentett geometria és nyitott ablakok törlése", "Clear saved geometry and open windows")}</small></div></button></div>}</div>
          <button aria-keyshortcuts="Meta+Shift+A Control+Shift+A" className="header-action approval-action" data-shortcut={shellText(locale, "Jóváhagyások · ⌘/Ctrl ⇧ A", "Approvals · ⌘/Ctrl ⇧ A")} onClick={() => setApprovalReviewOpen(true)} title={copy.approvals} type="button"><span>◇</span><b>2</b></button>
          <button aria-expanded={notificationCenterOpen} className="header-action" onClick={() => setNotificationCenterOpen((value) => !value)} title={copy.notifications} type="button"><span>♢</span><i /></button>
          <button className="connection-pill" title={copy.connection} type="button"><i /> <span>{copy.connection}</span></button>
        </div>
      </header>

      {commandPaletteOpen && <div className="command-palette-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) setCommandPaletteOpen(false); }}><section aria-label={shellText(locale, "Parancspaletta", "Command palette")} className="command-palette" role="dialog"><header><span>⌕</span><input aria-label={shellText(locale, "Parancs keresése", "Search commands")} autoFocus onChange={(event) => setCommandQuery(event.target.value)} placeholder={shellText(locale, "Felület vagy parancs keresése…", "Search interfaces or commands…")} value={commandQuery} /><kbd>ESC</kbd></header><p>{shellText(locale, "FELÜLETEK", "INTERFACES")}</p><div>{navigationKeys.filter((key) => copy[key as MessageKey].toLocaleLowerCase(locale).includes(commandQuery.toLocaleLowerCase(locale))).map((key) => <button key={key} onClick={() => { openWindow(key); setActiveNav(key); setCommandPaletteOpen(false); setCommandQuery(""); }} type="button"><span>{navIcons[key]}</span><div><strong>{copy[key as MessageKey]}</strong><small>{shellText(locale, "Megnyitás lebegő ELŐNÉZET ablakban", "Open in a floating PREVIEW window")}</small></div><kbd>↵</kbd></button>)}</div><footer><span>↑↓ {shellText(locale, "navigáció", "navigate")}</span><span>↵ {shellText(locale, "megnyitás", "open")}</span><span>ESC {shellText(locale, "bezárás", "close")}</span></footer></section></div>}

      {notificationCenterOpen && <aside aria-label={copy.notifications} className="notification-center"><header><div><p className="eyebrow">{shellText(locale, "HELYI KÖZPONT", "LOCAL CENTER")}</p><h2>{copy.notifications}</h2></div><button aria-label={shellText(locale, "Bezárás", "Close")} onClick={() => setNotificationCenterOpen(false)} type="button">×</button></header><div className="notification-filter"><button aria-pressed="true" type="button">{shellText(locale, "Mind", "All")}</button><button type="button">{shellText(locale, "Rendszer", "System")}</button><button type="button">{shellText(locale, "Feladatok", "Tasks")}</button></div><article className="unread"><span>◇</span><div><strong>{shellText(locale, "Két jóváhagyás vár döntésre", "Two approvals await a decision")}</strong><p>{shellText(locale, "Ellenőrizd a célokat, a kockázatot és az adatútvonalat.", "Review the goals, risk and data route.")}</p><small>PREVIEW · {shellText(locale, "most", "now")}</small></div><button onClick={() => { setApprovalReviewOpen(true); setNotificationCenterOpen(false); }} type="button">{shellText(locale, "Megnyitás", "Open")}</button></article><article><span>✓</span><div><strong>{shellText(locale, "A helyi diagnosztika elkészült", "Local diagnostics completed")}</strong><p>{shellText(locale, "A felületi ellenőrzés nem talált kritikus hibát.", "The interface check found no critical errors.")}</p><small>PREVIEW · {shellText(locale, "12 perce", "12 minutes ago")}</small></div></article><article><span>◎</span><div><strong>{shellText(locale, "A rendszer készen áll", "The system is ready")}</strong><p>{shellText(locale, "A munkamenet aktív, az adatút helyi.", "The session is active and the data route is local.")}</p><small>PREVIEW · {shellText(locale, "28 perce", "28 minutes ago")}</small></div></article><footer><button onClick={() => { openWindow("activity"); setNotificationCenterOpen(false); }} type="button">{shellText(locale, "Teljes aktivitás megnyitása", "Open full activity")}</button></footer></aside>}

      <aside className="global-sidebar" aria-label={copy.navigation}>
        <div className="sidebar-section-label">{copy.favorites}</div>
        <nav>
          {navigationKeys.filter((key) => key !== "owner" && key !== "settings").map((key, index) => (
            <button aria-current={activeNav === key ? "page" : undefined} aria-label={copy[key as MessageKey]} className={activeNav === key ? "active" : ""} key={key} onClick={() => { setActiveNav(key); openWindow(key); }} title={copy[key as MessageKey]} type="button">
              <span>{navIcons[key]}</span><b>{copy[key as MessageKey]}</b>{key === "approvals" && <em>2</em>}{index === 0 && <i />}
            </button>
          ))}
        </nav>
        <div className="sidebar-footer">
          <button onClick={() => setLocale((value) => value === "hu-HU" ? "en-US" : "hu-HU")} title={copy.language} type="button"><span>文</span><b>{locale}</b></button>
          <small>Shell · Batch A</small>
        </div>
      </aside>

      <section className="main-workspace" id="main-workspace" tabIndex={-1}>
        {view === "static" ? <StaticWorkspace copy={copy} /> : <OrbitalSceneSlot copy={copy} />}
      </section>

      <section className="window-layer" aria-label={shellText(locale, "Megnyitott ablakok", "Open windows")}>
        {windows.filter((item) => !item.minimized).map((item) => <article className={`shell-window surface-${item.id} ${item.maximized ? "maximized" : ""} dock-${item.dock}`} key={item.id} style={{ left: item.x, top: item.y, width: item.width, height: item.height, zIndex: item.z }} onPointerDown={() => { setWindowSequence((value) => value + 1); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, z: windowSequence + 1 } : entry)); }}>
          <header onDoubleClick={() => toggleMaximize(item.id)} onPointerDown={(event) => beginWindowAction(event, item, "move")}>
            <span>{navIcons[item.id as keyof typeof navIcons]}</span><div><strong>{item.title}</strong><small>{copy.preview} · {copy.updated}</small></div>
            <button aria-label={item.dock === "none" ? shellText(locale, "Dokkolás", "Dock") : shellText(locale, "Dokkolás feloldása", "Undock")} onClick={(event) => { event.stopPropagation(); if (item.dock === "none") dockWindow(item.id, "right"); else restoreGeometry(item.id); }} onPointerDown={(event) => event.stopPropagation()} type="button">◫</button>
            <button aria-keyshortcuts="Meta+M Control+M" aria-label={shellText(locale, "Minimalizálás", "Minimize")} data-shortcut={shellText(locale, "Minimalizálás · ⌘/Ctrl M", "Minimize · ⌘/Ctrl M")} onClick={(event) => { event.stopPropagation(); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: true } : entry)); }} onPointerDown={(event) => event.stopPropagation()} type="button">−</button>
            <button aria-keyshortcuts="Meta+Shift+F Control+Shift+F" aria-label={item.maximized ? shellText(locale, "Visszaállítás", "Restore") : shellText(locale, "Maximalizálás", "Maximize")} data-shortcut={shellText(locale, "Maximalizálás · ⌘/Ctrl ⇧ F", "Maximize · ⌘/Ctrl ⇧ F")} onClick={(event) => { event.stopPropagation(); toggleMaximize(item.id); }} onPointerDown={(event) => event.stopPropagation()} type="button">{item.maximized ? "❐" : "□"}</button>
            <button aria-keyshortcuts="Meta+W Control+W" aria-label={shellText(locale, "Bezárás", "Close")} data-shortcut={shellText(locale, "Bezárás · ⌘/Ctrl W", "Close · ⌘/Ctrl W")} onClick={(event) => { event.stopPropagation(); setWindows((current) => current.filter((entry) => entry.id !== item.id)); }} onPointerDown={(event) => event.stopPropagation()} type="button">×</button>
          </header>
          <div className="shell-window-content"><PreviewWindowContent locale={locale} onOpenApprovalReview={() => setApprovalReviewOpen(true)} surfaceId={item.id} /></div>
          {(["n", "e", "s", "w", "ne", "se", "sw", "nw"] as ResizeMode[]).map((mode) => <i aria-hidden="true" className={`resize-handle resize-${mode}`} key={mode} onPointerDown={(event) => beginWindowAction(event, item, mode)} />)}
        </article>)}
      </section>

      {widgetVisible && <DashboardWidget onClose={() => { setWidgetVisible(false); setDashboardCollapsed(false); }} onOpenDashboard={() => { setView("static"); setDashboardCollapsed(false); setWidgetVisible(false); }} />}

      {snapTarget && <div aria-hidden="true" className={`snap-preview snap-${snapTarget}`}><span /></div>}

      {windows.some((item) => item.minimized) && <div className="window-shelf">{windows.filter((item) => item.minimized).map((item) => <div className="shelf-item" key={item.id}>
        <button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); setAnnouncement(shellText(locale, `${item.title} ablak visszaállt.`, `${item.title} window restored.`)); }} type="button"><span>{navIcons[item.id as keyof typeof navIcons]}</span>{item.title}</button>
        <button aria-expanded={shelfMenu === item.id} aria-label={shellText(locale, `${item.title} műveletei`, `${item.title} actions`)} className="shelf-menu-toggle" onClick={() => setShelfMenu((current) => current === item.id ? null : item.id)} type="button">•••</button>
        {shelfMenu === item.id && <div className="shelf-menu" role="menu"><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); }} role="menuitem" type="button">{shellText(locale, "Visszaállítás", "Restore")}</button><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); dockWindow(item.id, "left"); }} role="menuitem" type="button">{shellText(locale, "Dokkolás balra", "Dock left")}</button><button onClick={() => { setShelfMenu(null); setWindows((current) => current.map((entry) => entry.id === item.id ? { ...entry, minimized: false } : entry)); dockWindow(item.id, "right"); }} role="menuitem" type="button">{shellText(locale, "Dokkolás jobbra", "Dock right")}</button><button className="danger" onClick={() => { setShelfMenu(null); setWindows((current) => current.filter((entry) => entry.id !== item.id)); }} role="menuitem" type="button">{shellText(locale, "Bezárás", "Close")}</button></div>}
      </div>)}</div>}

      {resetConfirm && <div className="reset-modal-backdrop"><section aria-labelledby="reset-layout-title" aria-modal="true" className="reset-modal" role="dialog"><span>↺</span><p className="eyebrow">{shellText(locale, "HELYI ELRENDEZÉS", "LOCAL LAYOUT")}</p><h2 id="reset-layout-title">{shellText(locale, "Ablakelrendezés alaphelyzetbe állítása?", "Reset window layout?")}</h2><p>{shellText(locale, "Minden nyitott ablak bezárul, a mentett helyek és méretek törlődnek. Rendszer- vagy személyes adat nem változik.", "All open windows will close and saved positions and sizes will be cleared. System and personal data remain unchanged.")}</p><div><button autoFocus onClick={() => setResetConfirm(false)} type="button">{shellText(locale, "Mégse", "Cancel")}</button><button className="primary" onClick={resetLayout} type="button">{shellText(locale, "Alaphelyzetbe állítás", "Reset")}</button></div></section></div>}

      {approvalReviewOpen && <div className="reset-modal-backdrop"><section aria-labelledby="approval-review-title" aria-modal="true" className="approval-review-modal" role="dialog"><header><span>◇</span><div><p className="eyebrow">{shellText(locale, "JÓVÁHAGYÁSI ÁTTEKINTÉS · ELŐNÉZET", "APPROVAL REVIEW · PREVIEW")}</p><h2 id="approval-review-title">{shellText(locale, "Távoli szolgáltató használata", "Use remote provider")}</h2></div></header><div className="approval-risk"><span>{shellText(locale, "KÖZEPES KOCKÁZAT", "MEDIUM RISK")}</span><strong>{shellText(locale, "Felhasználói döntés szükséges", "User decision required")}</strong></div><dl><div><dt>{shellText(locale, "Cél", "Purpose")}</dt><dd>{shellText(locale, "Dokumentum tartalmi összefoglalása", "Summarize document content")}</dd></div><div><dt>{shellText(locale, "Adatút", "Data route")}</dt><dd>{shellText(locale, "Helyi → távoli AI-szolgáltató", "Local → remote AI provider")}</dd></div><div><dt>{shellText(locale, "Hatókör", "Scope")}</dt><dd>{shellText(locale, "Egy kijelölt dokumentum, egyszeri hozzáférés", "One selected document, one-time access")}</dd></div><div><dt>{shellText(locale, "Megőrzés", "Retention")}</dt><dd>{shellText(locale, "Nincs tartós távoli tárolás jelezve", "No persistent remote storage indicated")}</dd></div></dl><p className="approval-note">{shellText(locale, "Ez egy felületi ELŐNÉZET. A gombok nem engedélyeznek és nem indítanak valós műveletet.", "This is an interface PREVIEW. The buttons do not authorize or start real actions.")}</p><footer><button autoFocus onClick={() => setApprovalReviewOpen(false)} type="button">{shellText(locale, "Elutasítás", "Reject")}</button><button onClick={() => { setApprovalReviewOpen(false); setAnnouncement(shellText(locale, "Az ELŐNÉZET jóváhagyási döntése helyben rögzítve.", "The PREVIEW approval decision was recorded locally.")); }} type="button">{shellText(locale, "Jóváhagyás előnézete", "Preview approval")}</button></footer></section></div>}

      {chatOpen && <section className="communication-dock open" aria-label={copy.conversation} style={chatStyle}>
        <div className="chat-status-row">
          <span><i /> {copy.chatContext}</span><span>{copy.chatModel}</span><span>● {copy.dataLocal}</span>
          <button aria-label={chatOpen ? copy.collapseChat : copy.expandChat} onClick={() => setChatOpen((value) => !value)} type="button">{chatOpen ? "⌄" : "⌃"}</button>
        </div>
        {chatOpen && <><div className="chat-preview-history">{chatHistory.slice(-3).map((item) => <article className={`origin-${item.origin}`} key={item.id}><span>{item.origin === "human" ? "G" : item.origin === "ai" ? "✦" : "◎"}</span><div><small>{item.origin === "human" ? "GÁBOR" : item.origin === "ai" ? "ALL-is-One · PREVIEW" : "RENDSZER"}</small><p>{item.text}</p></div></article>)}</div><div className="chat-compose">
          <div className="chat-modes" role="group" aria-label={copy.conversation}>
            {(["write", "dictate", "talk"] as ChatMode[]).map((mode) => <button aria-pressed={chatMode === mode} key={mode} onClick={() => setChatMode(mode)} type="button">{mode === "write" ? "⌨" : mode === "dictate" ? "◉" : "◌"} {copy[mode]}</button>)}
          </div>
          <label><textarea id="chat-input" onChange={(event) => setMessage(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); void submitMessage(); } }} placeholder={copy.chatPlaceholder} rows={view === "orbital" ? chatLineCount : 1} value={message} /><span>⌘ ↵</span></label>
          <button className="send-button" disabled={!message.trim()} onClick={() => void submitMessage()} type="button"><span>{copy.send}</span> ↑</button>
        </div></>}
      </section>}
      <div aria-live="polite" className="sr-only">{announcement}</div>
    </main>
  );
}

function StaticWorkspace({ copy }: { copy: Record<MessageKey, string> }) {
  return <div className="static-dashboard">
    <section className="workspace-primary">
      <article className="hero-card panel">
        <div className="hero-copy"><p className="eyebrow">{copy.focus} · {copy.preview}</p><h1>{copy.welcome}</h1><p>{copy.welcomeDetail}</p><div className="hero-actions"><button type="button">{copy.reviewApprovals}<span>2</span></button><button type="button">{copy.openSystem} →</button></div></div>
        <div aria-label="ALL-is-One Föld és biztonsági gyűrű 3D előnézete" className="hero-earth-model" role="img"><CinematicEarthVisual state="working" widgetScale /></div>
      </article>
      <section className="summary-strip" aria-label={copy.systemSummary}>
        {[["◎", copy.runtime, copy.runtimeValue], ["✦", copy.provider, copy.providerValue], ["◇", copy.assurance, copy.assuranceValue]].map(([icon, label, value]) => <article className="panel" key={label}><span>{icon}</span><div><small>{label}</small><strong>{value}</strong><em>{copy.updated}</em></div></article>)}
      </section>
      <section className="task-panel panel"><header><div><p className="eyebrow">{copy.workspace}</p><h2>{copy.currentTasks}</h2></div><button type="button">{copy.viewAll} →</button></header><div className="task-list"><article><i className="task-progress">64%</i><div><strong>{copy.taskOne}</strong><small>{copy.taskOneState} · Batch A</small><span><b style={{ width: "64%" }} /></span></div><em>⋯</em></article><article><i className="task-orbital">◎</i><div><strong>{copy.taskTwo}</strong><small>{copy.taskTwoState}</small><span><b style={{ width: "38%" }} /></span></div><em>⋯</em></article></div></section>
    </section>
    <aside className="workspace-rail">
      <section className="decision-panel panel"><header><div><p className="eyebrow">{copy.approvals}</p><h2>{copy.pendingDecisions}</h2></div><span>2</span></header>{[copy.approvalOne, copy.approvalTwo].map((item, index) => <article key={item}><div><i>{index ? "✦" : "◇"}</i><span><strong>{item}</strong><small>{copy.riskMedium} · {copy.preview}</small></span></div><button type="button">{copy.inspect}</button></article>)}</section>
      <section className="monitor-panel panel"><header><p className="eyebrow">{copy.monitors}</p><span>● {copy.preview}</span></header>{previewMetrics.map((metric) => <article key={metric.id}><div><span>{metric.label}<small>{metric.detail}</small></span><strong>{metric.value}</strong></div><i><b style={{ width: `${metric.progress}%` }} /></i></article>)}</section>
      <section className="activity-panel panel"><header><p className="eyebrow">{copy.recentActivity}</p><button type="button">→</button></header><ol><li><i /><div><span>{copy.activityOne}</span><small>2 perce</small></div></li><li><i /><div><span>{copy.activityTwo}</span><small>12 perce</small></div></li></ol></section>
    </aside>
  </div>;
}

function OrbitalSceneSlot({ copy }: { copy: Record<MessageKey, string> }) {
  return <section className="orbital-scene-slot" aria-label={copy.sceneReady}>
    <header><span className="origin-badge">{copy.preview}</span><div><p className="eyebrow">SCENE SLOT · READY</p><h1>{copy.sceneReady}</h1><p>{copy.sceneDetail}</p></div></header>
  </section>;
}
