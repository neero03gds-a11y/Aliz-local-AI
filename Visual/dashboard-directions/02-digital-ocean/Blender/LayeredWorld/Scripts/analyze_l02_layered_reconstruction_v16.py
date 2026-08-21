"""Measure the v16 fixed-camera reconstruction against its accepted target."""

from pathlib import Path
import hashlib
import json
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
THEME_ROOT = ROOT.parent.parent
CONCEPT = (
    THEME_ROOT / "Blender" / "References"
    / "digital-ocean-v16-1plus7-target-pending-review.png"
)
CURRENT = ROOT / "Renders" / "digital-ocean-layered-l02-reconstruction-v16.png"
COMPARISON = ROOT / "Renders" / "digital-ocean-concept-v16-comparison.png"
METRICS = ROOT / "Renders" / "digital-ocean-layered-l02-reconstruction-v16-metrics.json"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not CONCEPT.is_file() or not CURRENT.is_file():
        raise FileNotFoundError("Missing v16 concept or render")

    concept = Image.open(CONCEPT).convert("RGB")
    current = Image.open(CURRENT).convert("RGB")
    if current.size != concept.size:
        current = current.resize(concept.size, Image.Resampling.LANCZOS)
    source = np.asarray(concept, dtype=np.float64)
    rendered = np.asarray(current, dtype=np.float64)
    delta = rendered - source
    absolute = np.abs(delta)
    mae = float(np.mean(absolute))
    rmse = float(np.sqrt(np.mean(delta ** 2)))
    psnr = float("inf") if rmse == 0 else 20.0 * math.log10(255.0 / rmse)
    metrics = {
        "status": "new_pending_personal_review",
        "gate": "v16_personally_accepted_1plus7_fixed_camera_reconstruction",
        "concept": str(CONCEPT),
        "current": str(CURRENT),
        "dimensions": list(concept.size),
        "mae_8bit": mae,
        "rmse_8bit": rmse,
        "psnr_db": "infinite" if math.isinf(psnr) else psnr,
        "channel_mae_rgb": [float(value) for value in np.mean(absolute, axis=(0, 1))],
        "exact_pixel_fraction": float(np.mean(np.all(source == rendered, axis=2))),
        "concept_sha256": sha256(CONCEPT),
        "current_sha256": sha256(CURRENT),
        "scope": "fixed-camera source-fidelity only; hidden geometry remains artistic reconstruction",
    }
    METRICS.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    header = 54
    canvas = Image.new("RGB", (concept.width * 2, concept.height + header), (0, 0, 0))
    canvas.paste(concept, (0, header))
    canvas.paste(current, (concept.width, header))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default(size=19)
    draw.text((20, 16), "V16 TARGET - personally accepted 1 Core + 7 islands", fill=(224, 231, 229), font=font)
    draw.text((concept.width + 20, 16), f"V16 MASTER RENDER | MAE {mae:.3f}", fill=(224, 231, 229), font=font)
    canvas.save(COMPARISON)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
