export type OrbitalLabelOffset = { x: number; y: number };

export const orbitalEntities = [
  { id: "agents", label: "Ügynökök", glyph: "✦", status: "PREVIEW", orbit: "outer", position: "agents", kind: "satellite", axis: "1" },
  { id: "ai", label: "MI-szolgáltatók", glyph: "MI", status: "PREVIEW", orbit: "outer", position: "ai", kind: "satellite", axis: "2" },
  { id: "skills", label: "Képességek", glyph: "⌘", status: "PREVIEW", orbit: "outer", position: "skills", kind: "satellite", axis: "3" },
  { id: "platform", label: "Rendszerkörnyezet", glyph: "◉", status: "LIVE", orbit: "outer", position: "platform", kind: "satellite", axis: "4" },
  { id: "devices", label: "Eszközök", glyph: "⌁", status: "VISION", orbit: "outer", position: "devices", kind: "satellite", axis: "5" },
  { id: "automation", label: "Automatizálás", glyph: "A", status: "PREVIEW", orbit: "outer", position: "automation", kind: "satellite", axis: "6" },
  { id: "connections", label: "Kapcsolatok", glyph: "K", status: "PREVIEW", orbit: "outer", position: "connections", kind: "satellite", axis: "7" },
] as const;

export const orbitalModelPaths = [
  "/models/orbital/satellites/interstellar.glb",
  "/models/orbital/satellites/simple-low-poly.glb",
  "/models/orbital/satellites/iss.glb",
] as const;

export const orbitalModelPlacements = [
  [-4.15, 1.78, -0.25], [-1.62, 2.62, -0.42], [-4.58, 0.02, 0.08],
  [-3.62, -2.13, -0.12], [-0.7, -2.63, -0.3], [2.84, -2.15, -0.18],
  [4.32, -0.2, -0.4],
] as const;

export const orbitalModelCameraTilts = [14, -22, 29, -17, 25, -11, 20] as const;
export const threeWingCameraTilts = [0, -48, 0, 37, 0, 0, -56] as const;
export const orbitalSpinSpeeds = [0.029, -0.041, 0.024, -0.035, 0.046, -0.027, 0.038] as const;
export const shuttleLongitudinalSpinSpeeds = [0.095, -0.078] as const;

export const defaultOrbitalLabelOffsets: Record<string, OrbitalLabelOffset> = {
  agents: { x: 52, y: 29 }, ai: { x: -1, y: -4 }, skills: { x: 72, y: 38 },
  platform: { x: 78, y: 57 }, devices: { x: 41, y: 28 },
  automation: { x: -106, y: 23 }, connections: { x: -74, y: 11 },
  storage: { x: -200, y: -51 }, core: { x: -149, y: -46 },
};

export const showOrbitalFleet = true;
export const showOrbitalShuttles = true;
