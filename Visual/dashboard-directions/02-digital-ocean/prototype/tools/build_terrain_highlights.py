from pathlib import Path
from PIL import Image, ImageFilter
import math

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "digital-ocean-dashboard-approved.png"
OUT = ROOT / "assets" / "terrain-highlights"
OUT.mkdir(parents=True, exist_ok=True)

AREAS = {
    "tasks": (0.163, 0.295, 0.105, 0.125),
    "memory": (0.605, 0.292, 0.115, 0.135),
    "core": (0.440, 0.470, 0.190, 0.225),
    "relations": (0.084, 0.510, 0.100, 0.120),
    "capabilities": (0.840, 0.460, 0.110, 0.130),
    "ai": (0.235, 0.670, 0.120, 0.140),
    "system": (0.545, 0.690, 0.110, 0.130),
    "automation": (0.820, 0.690, 0.120, 0.140),
}

source = Image.open(SOURCE).convert("RGB")
w, h = source.size
pixels = source.load()

for name, (cx, cy, rx, ry) in AREAS.items():
    alpha = Image.new("L", (w, h), 0)
    ap = alpha.load()
    for y in range(max(0, int((cy - ry) * h)), min(h, int((cy + ry) * h))):
        ny = (y / h - cy) / ry
        for x in range(max(0, int((cx - rx) * w)), min(w, int((cx + rx) * w))):
            nx = (x / w - cx) / rx
            radius = math.sqrt(nx * nx + ny * ny)
            if radius >= 1:
                continue
            r, g, b = pixels[x, y]
            luminance = (0.20 * r + 0.62 * g + 0.18 * b) / 255
            cyan_green = max(g, b) / 255
            terrain = max(0.0, luminance - 0.105) * 4.8 + max(0.0, cyan_green - 0.22) * 0.55
            feather = min(1.0, max(0.0, (1.0 - radius) * 7.0))
            value = int(255 * min(0.82, terrain) * feather)
            if value > 13:
                ap[x, y] = value
    alpha = alpha.filter(ImageFilter.GaussianBlur(0.65))
    glow = source.copy().convert("RGBA")
    glow.putalpha(alpha)
    glow.save(OUT / f"{name}.png", optimize=True)
