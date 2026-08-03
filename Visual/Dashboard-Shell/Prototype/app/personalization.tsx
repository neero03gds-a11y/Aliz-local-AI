"use client";

import { createContext, useContext, useEffect, useMemo, useState, type CSSProperties, type ReactNode } from "react";

export type PersonalizationSettings = {
  theme: "earth" | "deep-space" | "solar" | "aurora" | "high-contrast" | "custom";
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

export type SavedThemeProfile = {
  id: string;
  name: string;
  createdAt: string;
  updatedAt: string;
  settings: PersonalizationSettings;
};

export const defaultPersonalization: PersonalizationSettings = {
  theme: "earth", accent: "#39dffc", accentSecondary: "#eabf57", background: "#02070c", panel: "#06141c", text: "#eafaff",
  fontFamily: "system", fontScale: 1, fontWeight: "regular", lineHeight: 1.5, letterSpacing: 0,
  density: "compact", panelOpacity: 82, blur: 18, radius: 13, shadow: 52, backgroundGlow: 11,
  contrast: "normal", colorFilter: "none", reduceMotion: false, largeTargets: false, strongFocus: false, showShortcutHints: false, underlineLinks: false,
  showPanelBorders: true, showSidebarLabels: true, compactHeader: false, chatWidth: 66,
  orbitalBrightness: 100, orbitalSaturation: 100, showAmbientGlow: true,
  voiceHungarian: "Tünde", voiceEnglish: "Samantha", voiceRate: 175, voicePitch: 50, voiceVolume: 80,
  autoSpeakResponses: false, interruptOnUserSpeech: true, announceSystemActions: false,
};

export const themePresets: Record<PersonalizationSettings["theme"], Partial<PersonalizationSettings> & { label: string; description: string }> = {
  earth: { label: "ALL-is-One Föld", description: "Az ikon cián–arany–zöld világa", accent: "#39dffc", accentSecondary: "#eabf57", background: "#02070c", panel: "#06141c", text: "#eafaff", contrast: "normal" },
  "deep-space": { label: "Mélyűr", description: "Hűvös kék és ibolya", accent: "#70a7ff", accentSecondary: "#ad82ff", background: "#03030d", panel: "#0b1023", text: "#f0f4ff", contrast: "normal" },
  solar: { label: "Napgyűrű", description: "Meleg arany és borostyán", accent: "#ffc857", accentSecondary: "#ff8a3d", background: "#0d0802", panel: "#211507", text: "#fff7df", contrast: "normal" },
  aurora: { label: "Auróra", description: "Zöld és türkiz fények", accent: "#65f2b5", accentSecondary: "#38cfff", background: "#010b0b", panel: "#07201d", text: "#e9fff8", contrast: "normal" },
  "high-contrast": { label: "Nagy kontraszt", description: "Maximális olvashatóság", accent: "#00efff", accentSecondary: "#ffd84d", background: "#000000", panel: "#080808", text: "#ffffff", contrast: "high", panelOpacity: 98, blur: 0, showPanelBorders: true },
  custom: { label: "Saját téma", description: "Egyedi színek és felületek" },
};

const storageKey = "all-is-one-personalization-v1";
const profilesStorageKey = "all-is-one-theme-profiles-v1";

function normalize(value: Partial<PersonalizationSettings>): PersonalizationSettings {
  const merged = { ...defaultPersonalization, ...value };
  return {
    ...merged,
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
  profiles: SavedThemeProfile[];
  update: (patch: Partial<PersonalizationSettings>) => void;
  applyTheme: (theme: PersonalizationSettings["theme"]) => void;
  reset: () => void;
  replace: (settings: Partial<PersonalizationSettings>) => void;
  exportSettings: () => string;
  saveProfile: (name: string) => SavedThemeProfile;
  applyProfile: (id: string) => void;
  duplicateProfile: (id: string) => void;
  renameProfile: (id: string, name: string) => void;
  deleteProfile: (id: string) => void;
};

const PersonalizationContext = createContext<PersonalizationContextValue | null>(null);

export function PersonalizationProvider({ children }: { children: ReactNode }) {
  const [settings, setSettings] = useState(defaultPersonalization);
  const [profiles, setProfiles] = useState<SavedThemeProfile[]>([]);
  const [hydrated, setHydrated] = useState(false);
  useEffect(() => {
    const timer = window.setTimeout(() => {
      try { const stored = window.localStorage.getItem(storageKey); if (stored) setSettings(normalize(JSON.parse(stored))); } catch { window.localStorage.removeItem(storageKey); }
      try {
        const storedProfiles = JSON.parse(window.localStorage.getItem(profilesStorageKey) || "[]") as SavedThemeProfile[];
        setProfiles(storedProfiles.filter((profile) => profile.id && profile.name && profile.settings).map((profile) => ({ ...profile, settings: normalize(profile.settings) })));
      } catch { window.localStorage.removeItem(profilesStorageKey); }
      setHydrated(true);
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);
  useEffect(() => { if (hydrated) window.localStorage.setItem(storageKey, JSON.stringify(settings)); }, [hydrated, settings]);
  useEffect(() => { if (hydrated) window.localStorage.setItem(profilesStorageKey, JSON.stringify(profiles)); }, [hydrated, profiles]);
  const value = useMemo<PersonalizationContextValue>(() => ({
    settings,
    profiles,
    update: (patch) => setSettings((current) => {
      const changesTheme = ["accent", "accentSecondary", "background", "panel", "text"].some((key) => key in patch);
      return normalize({ ...current, ...patch, ...(patch.theme || !changesTheme ? {} : { theme: "custom" }) });
    }),
    applyTheme: (theme) => setSettings((current) => normalize({ ...current, ...themePresets[theme], theme })),
    reset: () => setSettings(defaultPersonalization),
    replace: (next) => setSettings(normalize(next)),
    exportSettings: () => JSON.stringify({ schema: "all-is-one.personalization.v1", settings }, null, 2),
    saveProfile: (name) => {
      const now = new Date().toISOString();
      const profile = { id: globalThis.crypto?.randomUUID?.() ?? `${Date.now()}`, name: name.trim(), createdAt: now, updatedAt: now, settings: normalize(settings) };
      setProfiles((current) => [profile, ...current]);
      return profile;
    },
    applyProfile: (id) => { const profile = profiles.find((item) => item.id === id); if (profile) setSettings(normalize(profile.settings)); },
    duplicateProfile: (id) => setProfiles((current) => { const source = current.find((item) => item.id === id); if (!source) return current; const now = new Date().toISOString(); return [{ ...source, id: globalThis.crypto?.randomUUID?.() ?? `${Date.now()}`, name: `${source.name} másolata`, createdAt: now, updatedAt: now, settings: normalize(source.settings) }, ...current]; }),
    renameProfile: (id, name) => setProfiles((current) => current.map((profile) => profile.id === id ? { ...profile, name: name.trim() || profile.name, updatedAt: new Date().toISOString() } : profile)),
    deleteProfile: (id) => setProfiles((current) => current.filter((profile) => profile.id !== id)),
  }), [profiles, settings]);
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
  const densityScale = settings.density === "compact" ? .9 : settings.density === "spacious" ? 1.15 : 1;
  const fontWeight = settings.fontWeight === "light" ? 380 : settings.fontWeight === "strong" ? 600 : 450;
  const classes = [
    `theme-${settings.theme}`, `density-${settings.density}`, `contrast-${settings.contrast}`, `filter-${settings.colorFilter}`,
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
