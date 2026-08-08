"use client";

import { createContext, useContext, useEffect, useMemo, useState, type CSSProperties, type ReactNode } from "react";

export type PersonalizationSettings = {
  theme: "timeline-universe" | "quiet-intelligence" | "earth" | "deep-space" | "solar" | "aurora" | "high-contrast" | "custom";
  accent: string;
  accentSecondary: string;
  background: string;
  panel: string;
  text: string;
  fontFamily: "system" | "humanist" | "mono" | "accessible";
  fontScale: number;
  fontWeight: "light" | "regular" | "strong";
  lineHeight: number;
  letterSpacing: number;
  density: "compact" | "comfortable" | "spacious";
  panelOpacity: number;
  blur: number;
  radius: number;
  shadow: number;
  backgroundGlow: number;
  contrast: "normal" | "high";
  colorFilter: "none" | "grayscale" | "protanopia" | "deuteranopia" | "tritanopia";
  reduceMotion: boolean;
  largeTargets: boolean;
  strongFocus: boolean;
  showShortcutHints: boolean;
  underlineLinks: boolean;
  showPanelBorders: boolean;
  showSidebarLabels: boolean;
  compactHeader: boolean;
  chatWidth: number;
  orbitalBrightness: number;
  orbitalSaturation: number;
  showAmbientGlow: boolean;
  voiceHungarian: string;
  voiceEnglish: string;
  voiceRate: number;
  voicePitch: number;
  voiceVolume: number;
  autoSpeakResponses: boolean;
  interruptOnUserSpeech: boolean;
  announceSystemActions: boolean;
};

export const defaultPersonalization: PersonalizationSettings = {
  theme: "timeline-universe", accent: "#41e5f5", accentSecondary: "#ffbd38", background: "#020a10", panel: "#07141d", text: "#e9f7fa",
  fontFamily: "system", fontScale: 1, fontWeight: "regular", lineHeight: 1.5, letterSpacing: 0,
  density: "compact", panelOpacity: 82, blur: 18, radius: 13, shadow: 52, backgroundGlow: 11,
  contrast: "normal", colorFilter: "none", reduceMotion: false, largeTargets: false, strongFocus: false, showShortcutHints: false, underlineLinks: false,
  showPanelBorders: true, showSidebarLabels: true, compactHeader: false, chatWidth: 66,
  orbitalBrightness: 100, orbitalSaturation: 100, showAmbientGlow: true,
  voiceHungarian: "Tünde (Premium)", voiceEnglish: "Samantha", voiceRate: 175, voicePitch: 50, voiceVolume: 80,
  autoSpeakResponses: false, interruptOnUserSpeech: true, announceSystemActions: false,
};

type ThemePreset = Partial<PersonalizationSettings> & {
  label: string;
  description: string;
  surface: "complete" | "palette-preview";
  selectable: boolean;
};

export const themePresets: Record<PersonalizationSettings["theme"], ThemePreset> = {
  "timeline-universe": { label: "Timeline Universe", description: "Teljes Dashboard-, menü-, ablak- és Widget-téma", surface: "complete", selectable: true, accent: "#41e5f5", accentSecondary: "#ffbd38", background: "#020a10", panel: "#07141d", text: "#e9f7fa", contrast: "normal" },
  "quiet-intelligence": { label: "Quiet Intelligence", description: "Teljes, nyugodt és fényvezérelt munkatér", surface: "complete", selectable: true, accent: "#57d9e5", accentSecondary: "#d5a64e", background: "#020303", panel: "#070909", text: "#eeeae2", contrast: "normal", panelOpacity: 78, blur: 24, radius: 22, shadow: 42, backgroundGlow: 8 },
  earth: { label: "ALL-is-One Föld", description: "Színprofil; a teljes felületi téma még tervezett", surface: "palette-preview", selectable: false, accent: "#39dffc", accentSecondary: "#eabf57", background: "#02070c", panel: "#06141c", text: "#eafaff", contrast: "normal" },
  "deep-space": { label: "Mélyűr", description: "Színprofil; a teljes felületi téma még tervezett", surface: "palette-preview", selectable: false, accent: "#70a7ff", accentSecondary: "#ad82ff", background: "#03030d", panel: "#0b1023", text: "#f0f4ff", contrast: "normal" },
  solar: { label: "Napgyűrű", description: "Színprofil; a teljes felületi téma még tervezett", surface: "palette-preview", selectable: false, accent: "#ffc857", accentSecondary: "#ff8a3d", background: "#0d0802", panel: "#211507", text: "#fff7df", contrast: "normal" },
  aurora: { label: "Auróra", description: "Színprofil; a teljes felületi téma még tervezett", surface: "palette-preview", selectable: false, accent: "#65f2b5", accentSecondary: "#38cfff", background: "#010b0b", panel: "#07201d", text: "#e9fff8", contrast: "normal" },
  "high-contrast": { label: "Nagy kontraszt", description: "Akadálymentesítési profil; nem önálló teljes téma", surface: "palette-preview", selectable: false, accent: "#00efff", accentSecondary: "#ffd84d", background: "#000000", panel: "#080808", text: "#ffffff", contrast: "high", panelOpacity: 98, blur: 0, showPanelBorders: true },
  custom: { label: "Saját színprofil", description: "Az aktív teljes témán alkalmazott egyedi beállítások", surface: "palette-preview", selectable: false },
};

export function effectiveTheme(theme: PersonalizationSettings["theme"]): "timeline-universe" | "quiet-intelligence" {
  return themePresets[theme].selectable && themePresets[theme].surface === "complete"
    ? theme as "timeline-universe" | "quiet-intelligence"
    : "timeline-universe";
}

const storageKey = "all-is-one-personalization-v1";

function normalize(value: Partial<PersonalizationSettings>): PersonalizationSettings {
  const merged = { ...defaultPersonalization, ...value };
  return {
    ...merged, theme: effectiveTheme(merged.theme),
    fontScale: Math.min(1.5, Math.max(.8, Number(merged.fontScale))), lineHeight: Math.min(2, Math.max(1.2, Number(merged.lineHeight))),
    letterSpacing: Math.min(.12, Math.max(-.02, Number(merged.letterSpacing))), panelOpacity: Math.min(100, Math.max(35, Number(merged.panelOpacity))),
    blur: Math.min(32, Math.max(0, Number(merged.blur))), radius: Math.min(28, Math.max(0, Number(merged.radius))), shadow: Math.min(100, Math.max(0, Number(merged.shadow))),
    backgroundGlow: Math.min(40, Math.max(0, Number(merged.backgroundGlow))), chatWidth: Math.min(100, Math.max(38, Number(merged.chatWidth))),
    orbitalBrightness: Math.min(150, Math.max(50, Number(merged.orbitalBrightness))), orbitalSaturation: Math.min(180, Math.max(0, Number(merged.orbitalSaturation))),
    voiceRate: Math.min(260, Math.max(80, Number(merged.voiceRate))), voicePitch: Math.min(100, Math.max(0, Number(merged.voicePitch))),
    voiceVolume: Math.min(100, Math.max(0, Number(merged.voiceVolume))),
  };
}

type PersonalizationContextValue = {
  settings: PersonalizationSettings;
  update: (patch: Partial<PersonalizationSettings>) => void;
  applyTheme: (theme: PersonalizationSettings["theme"]) => void;
  reset: () => void;
  replace: (settings: Partial<PersonalizationSettings>) => void;
  exportSettings: () => string;
};

const PersonalizationContext = createContext<PersonalizationContextValue | null>(null);

export function PersonalizationProvider({ children }: { children: ReactNode }) {
  const [settings, setSettings] = useState(defaultPersonalization);
  const [hydrated, setHydrated] = useState(false);
  useEffect(() => {
    const timer = window.setTimeout(() => {
      try { const stored = window.localStorage.getItem(storageKey); if (stored) setSettings(normalize(JSON.parse(stored))); } catch { window.localStorage.removeItem(storageKey); }
      setHydrated(true);
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);
  useEffect(() => { if (hydrated) window.localStorage.setItem(storageKey, JSON.stringify(settings)); }, [hydrated, settings]);
  const value = useMemo<PersonalizationContextValue>(() => ({
    settings,
    update: (patch) => setSettings((current) => normalize({ ...current, ...patch })),
    applyTheme: (theme) => setSettings((current) => {
      const preset = themePresets[theme];
      return preset.selectable && preset.surface === "complete"
        ? normalize({ ...current, ...preset, theme })
        : current;
    }),
    reset: () => setSettings(defaultPersonalization),
    replace: (next) => setSettings(normalize(next)),
    exportSettings: () => JSON.stringify({ schema: "all-is-one.personalization.v1", settings }, null, 2),
  }), [settings]);
  return <PersonalizationContext.Provider value={value}>{children}</PersonalizationContext.Provider>;
}

export function usePersonalization() {
  const value = useContext(PersonalizationContext);
  if (!value) throw new Error("A személyre szabási környezet nem érhető el.");
  return value;
}

const fonts = {
  system: "Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
  humanist: "Avenir Next, Avenir, Candara, ui-sans-serif, sans-serif",
  mono: "SFMono-Regular, Menlo, Monaco, Consolas, monospace",
  accessible: "Atkinson Hyperlegible, Verdana, Tahoma, sans-serif",
};

export function personalizationPresentation(settings: PersonalizationSettings): { className: string; style: CSSProperties } {
  const activeTheme = effectiveTheme(settings.theme);
  const densityScale = settings.density === "compact" ? .9 : settings.density === "spacious" ? 1.15 : 1;
  const fontWeight = settings.fontWeight === "light" ? 380 : settings.fontWeight === "strong" ? 600 : 450;
  const classes = [
    `theme-${activeTheme}`, `density-${settings.density}`, `contrast-${settings.contrast}`, `filter-${settings.colorFilter}`,
    settings.reduceMotion ? "personalization-reduce-motion" : "", settings.largeTargets ? "personalization-large-targets" : "",
    settings.strongFocus ? "personalization-strong-focus" : "", settings.showShortcutHints ? "personalization-shortcut-hints" : "", settings.underlineLinks ? "personalization-underline-links" : "",
    settings.showPanelBorders ? "" : "personalization-borderless", settings.showSidebarLabels ? "" : "personalization-hide-sidebar-labels",
    settings.compactHeader ? "personalization-compact-header" : "", settings.showAmbientGlow ? "" : "personalization-no-glow",
  ].filter(Boolean).join(" ");
  const style = {
    "--shell-bg": settings.background, "--shell-panel-custom": settings.panel, "--shell-text": settings.text,
    "--shell-cyan": settings.accent, "--shell-gold": settings.accentSecondary, "--personal-font": fonts[settings.fontFamily],
    "--personal-font-scale": settings.fontScale, "--personal-font-weight": fontWeight, "--personal-line-height": settings.lineHeight,
    "--personal-letter-spacing": `${settings.letterSpacing}em`, "--personal-density": densityScale, "--personal-panel-opacity": settings.panelOpacity / 100,
    "--personal-blur": `${settings.blur}px`, "--personal-radius": `${settings.radius}px`, "--personal-shadow": settings.shadow / 100,
    "--personal-panel-opacity-percent": `${settings.panelOpacity}%`, "--personal-bg-glow-percent": `${settings.backgroundGlow}%`, "--personal-chat-width": `${settings.chatWidth}%`,
    "--personal-orbit-brightness": settings.orbitalBrightness / 100, "--personal-orbit-saturation": settings.orbitalSaturation / 100,
  } as CSSProperties;
  return { className: classes, style };
}
