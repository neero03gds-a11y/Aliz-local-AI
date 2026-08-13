import bpy
import csv
import math
import struct
import sys
from pathlib import Path

args = sys.argv[sys.argv.index("--") + 1:]
if len(args) != 3:
    raise SystemExit("usage: blender --background --python extractor.py -- concept.png field.bin slit.csv")

source, field_path, slit_path = map(Path, args)
image = bpy.data.images.load(str(source), check_existing=False)
width, height = image.size
raw = list(image.pixels[:])

def pixel(x, y):
    i = (y * width + x) * 4
    return tuple(max(0, min(255, round(raw[i + c] * 255))) for c in range(3))

def luma(rgb):
    r, g, b = rgb
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

crop_x0, crop_x1 = 0, min(width, 850)
crop_y0, crop_y1 = min(height, 245), min(height, 720)
step = 1

xs = list(range(75, min(505, crop_x1 - 1) + 1))
y0, y1 = 455, min(height - 1, 675)
states = y1 - y0 + 1
negative = -1.0e30
previous = [negative] * states
parents = [[-1] * states for _ in xs]

def path_score(x, y):
    r, g, b = pixel(x, y)
    return luma((r, g, b)) * 1.75 + max(0.0, r - b) * 0.15 + max(0.0, g - r * 0.78) * 0.04

for state in range(states):
    y = y0 + state
    previous[state] = path_score(xs[0], y) - abs(y - 500) * 0.20

for column in range(1, len(xs)):
    current = [negative] * states
    x = xs[column]
    for state in range(states):
        best, best_parent = negative, -1
        for parent in range(max(0, state - 5), min(states - 1, state + 5) + 1):
            delta = abs(state - parent)
            candidate = previous[parent] - delta * delta * 1.30
            if candidate > best:
                best, best_parent = candidate, parent
        current[state] = best + path_score(x, y0 + state)
        parents[column][state] = best_parent
    previous = current

state = max(range(states), key=previous.__getitem__)
traced = []
for column in range(len(xs) - 1, -1, -1):
    traced.append((xs[column], y0 + state))
    if column:
        state = parents[column][state]
traced.reverse()

slit = []
for i, (x, _) in enumerate(traced):
    neighbors = sorted(y for _, y in traced[max(0, i - 2):min(len(traced), i + 3)])
    y = neighbors[len(neighbors) // 2]
    slit.append((x, y, *pixel(x, y)))

records = []
for y in range(crop_y0, crop_y1):
    for x in range(crop_x0, crop_x1):
        r, g, b = pixel(x, y)
        luminance = luma((r, g, b))
        chroma = max(r, g, b) - min(r, g, b)
        if not (luminance >= 4.0 or (luminance >= 2.0 and chroma >= 2.0)):
            continue
        density = max(1, min(255, round(min(1.0, luminance / 90.0) * 255.0)))
        records.append((x, y, r, g, b, density))

field_path.parent.mkdir(parents=True, exist_ok=True)
with field_path.open("wb") as out:
    out.write(b"QIPX")
    out.write(struct.pack("<HHHHI", width, height, step, 0, len(records)))
    for record in records:
        out.write(struct.pack("<HHBBBB", *record))

with slit_path.open("w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(("x", "y", "r", "g", "b"))
    writer.writerows(slit)

print(f"QI_FHD_ADAPTIVE_FIELD width={width} height={height} particles={len(records)} slit={len(slit)}")
