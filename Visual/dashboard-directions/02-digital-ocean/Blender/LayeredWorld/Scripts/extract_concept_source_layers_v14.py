"""Extract source-faithful Digital Ocean concept layers without repainting.

Every RGBA layer keeps the accepted concept's original RGB pixels. Only the
alpha weights are analytically derived. The six weight masks are normalized to
sum to exactly one at every pixel, so an additive premultiplied recomposition
reconstructs the source image within floating-point precision.

This is a technical path proof, not a claim that a single concept image reveals
hidden geometry or physically separate ground-truth layers.
"""

from pathlib import Path
import json
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = ROOT.parent / "References" / "digital-ocean-v1-textured-target-v1.png"
OUTPUT = ROOT / "SourceTextures" / "v14" / "concept-layers"
METRICS = OUTPUT / "source-layer-metrics.json"

LAYER_ORDER = (
    "bathymetry_cliff",
    "island_terrain",
    "water_waterfall",
    "fog_depth_veil",
    "energy_data_network",
    "emissive_points_shore",
)


def clamp01(value):
    return np.clip(value, 0.0, 1.0)


def smoothstep(edge0, edge1, value):
    t = clamp01((value - edge0) / (edge1 - edge0))
    return t * t * (3.0 - 2.0 * t)


def ellipse_score(xx, yy, cx, cy, rx, ry, feather=0.20):
    distance = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    return 1.0 - smoothstep(1.0 - feather, 1.0 + feather, distance)


def pil_gray(array):
    return Image.fromarray(np.round(clamp01(array) * 255.0).astype(np.uint8), "L")


def blurred(array, radius):
    return np.asarray(
        pil_gray(array).filter(ImageFilter.GaussianBlur(radius=radius)),
        dtype=np.float32,
    ) / 255.0


def max_filtered(array, size):
    return np.asarray(
        pil_gray(array).filter(ImageFilter.MaxFilter(size=size)),
        dtype=np.float32,
    ) / 255.0


def save_mask(path, weight):
    pil_gray(weight).save(path)


def save_source_rgba(path, source_rgb, weight):
    rgba = np.concatenate(
        [
            np.round(clamp01(source_rgb) * 255.0).astype(np.uint8),
            np.round(clamp01(weight)[..., None] * 255.0).astype(np.uint8),
        ],
        axis=2,
    )
    Image.fromarray(rgba, "RGBA").save(path)


def premultiplied_preview(source_rgb, weight):
    return Image.fromarray(
        np.round(clamp01(source_rgb * weight[..., None]) * 255.0).astype(np.uint8),
        "RGB",
    )


def build_scores(source_image):
    rgb = np.asarray(source_image.convert("RGB"), dtype=np.float32) / 255.0
    height, width = rgb.shape[:2]
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)
    xn, yn = xx / (width - 1), yy / (height - 1)

    luma = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    broad = blurred(luma, 14.0)
    fine = blurred(luma, 2.0)
    high = np.maximum(0.0, luma - fine)
    grad_x = np.abs(np.roll(fine, -1, axis=1) - np.roll(fine, 1, axis=1))
    grad_y = np.abs(np.roll(fine, -1, axis=0) - np.roll(fine, 1, axis=0))
    gradient = clamp01((grad_x + grad_y) * 8.0)

    # Visual-target islands. Their masks define source texture regions only;
    # the canonical 1+7 composition remains the locked v12 geometry decision.
    island_regions = (
        (845, 410, 370, 205),  # warm Core
        (470, 285, 145, 80),
        (835, 260, 155, 82),
        (1220, 285, 175, 86),
        (292, 358, 145, 72),
        (1385, 398, 150, 76),
        (262, 470, 175, 86),
        (337, 585, 220, 116),
        (925, 645, 180, 100),
        (1370, 548, 190, 95),
    )
    island_spatial = np.zeros((height, width), dtype=np.float32)
    for region in island_regions:
        island_spatial = np.maximum(
            island_spatial, ellipse_score(xx, yy, *region, feather=0.23))
    # Preserve dark island mass as well as luminous contours.
    island_score = island_spatial * (0.52 + 1.25 * smoothstep(0.025, 0.30, broad))

    # Hand-measured foreground rim from the accepted target. This is a screen-
    # space mask boundary, not hidden-side geometry extraction.
    boundary_x = np.array([0, 130, 285, 455, 650, 835, 1015, 1210, 1415, 1687], dtype=np.float32)
    boundary_y = np.array([650, 642, 606, 670, 652, 704, 668, 692, 650, 690], dtype=np.float32)
    cliff_boundary = np.interp(xx[0], boundary_x, boundary_y)[None, :]
    cliff_spatial = smoothstep(-12.0, 42.0, yy - cliff_boundary)
    vertical_structure = clamp01(gradient * 1.6 + smoothstep(0.035, 0.19, broad))
    bathymetry_score = cliff_spatial * (0.72 + 0.85 * vertical_structure)

    # Rare source maxima become the point/shore layer. MaxFilter detects local
    # peaks; no point is invented or moved.
    local_max = max_filtered(luma, 7)
    rare_peak = (
        (luma >= local_max - (1.0 / 255.0))
        & (luma > 0.22)
    ).astype(np.float32)
    rare_peak = np.asarray(
        pil_gray(rare_peak).filter(ImageFilter.MaxFilter(size=3)),
        dtype=np.float32,
    ) / 255.0
    shoreline_band = island_spatial * (1.0 - ellipse_score(
        xx, yy, 845, 410, 325, 172, feather=0.34)) * smoothstep(0.035, 0.20, luma)
    emissive_score = 2.8 * rare_peak + 0.55 * shoreline_band

    # Thin high-contrast source structures outside island bodies form the
    # energy/data layer. Warm and cyan chroma both remain source-derived.
    chroma = np.max(rgb, axis=2) - np.min(rgb, axis=2)
    line_likelihood = clamp01(5.5 * high + 1.9 * gradient) * smoothstep(0.020, 0.26, luma)
    energy_score = line_likelihood * (0.45 + 1.1 * chroma) * (1.0 - 0.78 * island_spatial)
    energy_score *= (1.0 - 0.88 * cliff_spatial)

    # Fog/depth veil is a low-frequency source allocation, weighted toward the
    # distant half of the frame and the dim transition zones.
    distance_weight = 0.40 + 0.60 * (1.0 - yn)
    fog_score = (0.12 + 0.65 * broad) * distance_weight
    fog_score *= (1.0 - 0.72 * island_spatial) * (1.0 - 0.75 * cliff_spatial)

    # Water is the default continuous source medium. It receives the remaining
    # dark/cyan field, but not as a generated replacement texture.
    blue_teal = clamp01((rgb[..., 2] + 0.55 * rgb[..., 1]) - 0.45 * rgb[..., 0])
    water_score = 0.55 + 0.75 * blue_teal + 0.25 * smoothstep(0.01, 0.12, broad)
    water_score *= (1.0 - 0.78 * island_spatial) * (1.0 - 0.88 * cliff_spatial)

    scores = np.stack(
        [
            bathymetry_score + 1.0e-4,
            island_score + 1.0e-4,
            water_score + 1.0e-4,
            fog_score + 1.0e-4,
            energy_score + 1.0e-4,
            emissive_score + 1.0e-4,
        ],
        axis=0,
    )
    weights = scores / np.sum(scores, axis=0, keepdims=True)
    return rgb, weights


def make_contact_sheet(source, layer_previews, masks, reconstruction):
    thumb_w, thumb_h = 562, 311
    panel_w, panel_h = 562, 350
    canvas = Image.new("RGB", (panel_w * 3, panel_h * 3), (0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default(size=16)
    items = [("SOURCE", source), ("RECONSTRUCTION", reconstruction)]
    for name in LAYER_ORDER:
        items.append((name.upper(), layer_previews[name]))
    # Last panel visualizes the sum of masks; white means exact partition.
    mask_sum = np.sum(np.stack([masks[name] for name in LAYER_ORDER], axis=0), axis=0)
    items.append(("MASK SUM = 1", pil_gray(mask_sum)))
    for index, (label, image) in enumerate(items):
        x = (index % 3) * panel_w
        y = (index // 3) * panel_h
        fitted = image.convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        canvas.paste(fitted, (x, y + 30))
        draw.text((x + 12, y + 8), label, fill=(215, 228, 230), font=font)
    return canvas


def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    source = Image.open(SOURCE).convert("RGB")
    rgb, weights = build_scores(source)

    layer_previews = {}
    masks = {}
    for index, name in enumerate(LAYER_ORDER):
        weight = weights[index]
        masks[name] = weight
        save_mask(OUTPUT / f"{index + 1:02d}-{name}-mask.png", weight)
        save_source_rgba(
            OUTPUT / f"{index + 1:02d}-{name}-source-rgba.png", rgb, weight)
        preview = premultiplied_preview(rgb, weight)
        preview.save(OUTPUT / f"{index + 1:02d}-{name}-premult-preview.png")
        layer_previews[name] = preview

    reconstructed = np.sum(weights[..., None] * rgb[None, ...], axis=0)
    reconstruction_image = Image.fromarray(
        np.round(clamp01(reconstructed) * 255.0).astype(np.uint8), "RGB")
    reconstruction_image.save(OUTPUT / "concept-source-reconstruction.png")

    source_u8 = np.asarray(source, dtype=np.int16)
    reconstructed_u8 = np.asarray(reconstruction_image, dtype=np.int16)
    difference = np.abs(source_u8 - reconstructed_u8)
    mae = float(np.mean(difference))
    rmse = float(np.sqrt(np.mean(difference.astype(np.float64) ** 2)))
    psnr = float("inf") if rmse == 0.0 else 20.0 * math.log10(255.0 / rmse)
    mask_sum = np.sum(weights, axis=0)
    coverage = {
        name: float(np.mean(weights[index]))
        for index, name in enumerate(LAYER_ORDER)
    }
    metrics = {
        "status": "technical_source_mask_proof_pending_visual_review",
        "source": str(SOURCE),
        "dimensions": list(source.size),
        "source_rgb_policy": "unaltered accepted reference pixels",
        "substitute_texture_generated": False,
        "mask_sum_max_abs_error": float(np.max(np.abs(mask_sum - 1.0))),
        "reconstruction_mae_8bit": mae,
        "reconstruction_rmse_8bit": rmse,
        "reconstruction_psnr_db": "infinite" if math.isinf(psnr) else psnr,
        "mean_layer_weight": coverage,
        "limitations": [
            "Masks are semantic screen-space estimates, not hidden geometry truth.",
            "Layer RGB remains the original source; only alpha weights are derived.",
            "Canonical 1+7 island placement remains a separate locked composition decision.",
        ],
    }
    METRICS.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    contact = make_contact_sheet(source, layer_previews, masks, reconstruction_image)
    contact.save(OUTPUT / "concept-source-layer-contact-sheet.png")
    comparison = Image.new("RGB", (source.width * 2, source.height), (0, 0, 0))
    comparison.paste(source, (0, 0))
    comparison.paste(reconstruction_image, (source.width, 0))
    comparison.save(OUTPUT / "concept-vs-source-layer-reconstruction.png")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
