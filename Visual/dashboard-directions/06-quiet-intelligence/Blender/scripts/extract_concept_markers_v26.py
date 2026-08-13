import bpy
import json
import struct
import sys
from pathlib import Path

args = sys.argv[sys.argv.index("--") + 1:]
if len(args) != 2:
    raise SystemExit("usage: extractor.py dashboard-static-v2.png output-directory")

source = Path(args[0])
output = Path(args[1])
output.mkdir(parents=True, exist_ok=True)
image = bpy.data.images.load(str(source), check_existing=False)
width, height = image.size
pixels = list(image.pixels[:])

# Canonical dashboard coordinates use a top-left UI origin. Each crop contains
# a light marker from the approved static-v2 concept, not a hand-authored form.
ROIS = {
    "side_vertical": (14, 368, 43, 582),
    "bottom_write": (442, 856, 512, 886),
    "bottom_dictate": (548, 856, 622, 886),
    "bottom_conversation": (686, 856, 758, 886),
    "top_widget": (1035, 42, 1222, 112),
}

def sample_top(x, top_y):
    y = height - 1 - top_y
    i = (y * width + x) * 4
    return tuple(max(0, min(255, round(pixels[i + c] * 255))) for c in range(3))

def luminance(rgb):
    r, g, b = rgb
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

manifest = {
    "source": source.name,
    "source_width": width,
    "source_height": height,
    "target_width": 1920,
    "target_height": 1080,
    "method": "direct_concept_pixel_extraction",
    "markers": {},
}

for name, (x0, y0, x1, y1) in ROIS.items():
    records = []
    for top_y in range(y0, y1):
        for x in range(x0, x1):
            rgb = sample_top(x, top_y)
            l = luminance(rgb)
            chroma = max(rgb) - min(rgb)
            # Retain the faint refraction halo, but discard black background.
            if not (l >= 3.0 or (l >= 1.8 and chroma >= 2)):
                continue
            density = max(1, min(255, round(min(1.0, l / 75.0) * 255)))
            records.append((x - x0, top_y - y0, *rgb, density))

    target = output / f"{name}_fhd_v26.bin"
    with target.open("wb") as handle:
        handle.write(b"QIMK")
        handle.write(struct.pack("<HHHHI", x1 - x0, y1 - y0, x0, y0, len(records)))
        for record in records:
            handle.write(struct.pack("<HHBBBB", *record))
    manifest["markers"][name] = {
        "source_roi_top_left": [x0, y0, x1, y1],
        "records": len(records),
        "asset": target.name,
    }

(output / "concept_marker_manifest_v26.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print("QI_CONCEPT_MARKERS_V26=" + json.dumps({k: v["records"] for k, v in manifest["markers"].items()}))
