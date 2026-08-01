from __future__ import annotations

import math
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "public/ring/all-is-one-orbit-v1.png"
OUTPUT = ROOT / "public/ring/all-is-one-ring-strip-original-v1.png"
TILED_OUTPUT = ROOT / "public/ring/all-is-one-ring-strip-original-v2.png"
ELLIPSE_OUTPUT = ROOT / "public/ring/all-is-one-ring-strip-original-v3.png"
SEAMLESS_OUTPUT = ROOT / "public/ring/all-is-one-ring-strip-original-v4.png"

WIDTH = 2048
HEIGHT = 512
CENTER_X = 719.5
CENTER_Y = 506.0
MAX_RADIUS = 760
ALPHA_THRESHOLD = 72

# The isolated source is a perspective ellipse. Sampling along rays from its
# image centre stretches the lattice at the left and right arcs. Follow the
# ellipse centreline and sample along its local normal instead.
ELLIPSE_A = 600.0
ELLIPSE_B = 252.0
ELLIPSE_ROTATION = -0.18
NORMAL_REACH = 150


def alpha_at(image: Image.Image, x: float, y: float) -> int:
    pixel_x = round(x)
    pixel_y = round(y)
    if pixel_x < 0 or pixel_y < 0 or pixel_x >= image.width or pixel_y >= image.height:
        return 0
    return image.getpixel((pixel_x, pixel_y))[3]


def find_band(image: Image.Image, angle: float) -> tuple[float, float] | None:
    cosine = math.cos(angle)
    sine = math.sin(angle)
    samples = [
        alpha_at(image, CENTER_X + radius * cosine, CENTER_Y + radius * sine)
        for radius in range(MAX_RADIUS)
    ]
    start = None
    for radius in range(2, MAX_RADIUS - 4):
        if all(samples[radius + offset] >= ALPHA_THRESHOLD for offset in range(3)):
            start = radius
            break
    if start is None:
        return None
    end = start
    gap = 0
    for radius in range(start, MAX_RADIUS):
        if samples[radius] >= ALPHA_THRESHOLD:
            end = radius
            gap = 0
        else:
            gap += 1
            if gap >= 8:
                break
    return float(start), float(end)


def sample_rgba(image: Image.Image, x: float, y: float) -> tuple[int, int, int, int]:
    if x < 0 or y < 0 or x >= image.width - 1 or y >= image.height - 1:
        return 0, 0, 0, 0
    x0 = int(math.floor(x))
    y0 = int(math.floor(y))
    fx = x - x0
    fy = y - y0
    pixels = image.load()
    result: list[int] = []
    for channel in range(4):
        top = pixels[x0, y0][channel] * (1 - fx) + pixels[x0 + 1, y0][channel] * fx
        bottom = pixels[x0, y0 + 1][channel] * (1 - fx) + pixels[x0 + 1, y0 + 1][channel] * fx
        result.append(round(top * (1 - fy) + bottom * fy))
    return result[0], result[1], result[2], result[3]


def ellipse_point_and_normal(angle: float) -> tuple[float, float, float, float]:
    cosine = math.cos(angle)
    sine = math.sin(angle)
    cos_rotation = math.cos(ELLIPSE_ROTATION)
    sin_rotation = math.sin(ELLIPSE_ROTATION)
    x = CENTER_X + ELLIPSE_A * cosine * cos_rotation - ELLIPSE_B * sine * sin_rotation
    y = CENTER_Y + ELLIPSE_A * cosine * sin_rotation + ELLIPSE_B * sine * cos_rotation
    dx = -ELLIPSE_A * sine * cos_rotation - ELLIPSE_B * cosine * sin_rotation
    dy = -ELLIPSE_A * sine * sin_rotation + ELLIPSE_B * cosine * cos_rotation
    length = math.hypot(dx, dy)
    return x, y, -dy / length, dx / length


def find_normal_band(
    image: Image.Image, center_x: float, center_y: float, normal_x: float, normal_y: float
) -> tuple[float, float] | None:
    values = []
    for offset in range(-NORMAL_REACH, NORMAL_REACH + 1):
        alpha = alpha_at(image, center_x + normal_x * offset, center_y + normal_y * offset)
        values.append(alpha)

    runs: list[tuple[int, int]] = []
    start: int | None = None
    for index, alpha in enumerate(values):
        if alpha >= ALPHA_THRESHOLD and start is None:
            start = index
        if start is not None and (alpha < ALPHA_THRESHOLD or index == len(values) - 1):
            end = index if alpha >= ALPHA_THRESHOLD else index - 1
            if end - start >= 3:
                runs.append((start - NORMAL_REACH, end - NORMAL_REACH))
            start = None
    if not runs:
        return None
    return min(runs, key=lambda run: abs((run[0] + run[1]) * 0.5))


def make_ellipse_strip(source: Image.Image) -> None:
    bands: list[tuple[float, float] | None] = []
    frames: list[tuple[float, float, float, float]] = []
    for column in range(WIDTH):
        angle = (column / WIDTH) * math.tau
        frame = ellipse_point_and_normal(angle)
        frames.append(frame)
        bands.append(find_normal_band(source, *frame))

    valid = [index for index, band in enumerate(bands) if band is not None]
    if not valid:
        raise RuntimeError("No ellipse-normal ring pixels found in source image.")
    for index, band in enumerate(bands):
        if band is None:
            nearest = min(valid, key=lambda candidate: min(abs(candidate - index), WIDTH - abs(candidate - index)))
            bands[index] = bands[nearest]

    output = Image.new("RGB", (WIDTH, HEIGHT), (2, 1, 0))
    pixels = output.load()
    for column, band in enumerate(bands):
        assert band is not None
        start, end = band
        center_x, center_y, normal_x, normal_y = frames[column]
        # Trim the antialiased fringe and keep the original cross-band profile.
        start += 1.5
        end -= 1.5
        for row in range(HEIGHT):
            mix = row / (HEIGHT - 1)
            offset = start + (end - start) * mix
            red, green, blue, alpha = sample_rgba(
                source, center_x + normal_x * offset, center_y + normal_y * offset
            )
            alpha_mix = alpha / 255
            pixels[column, row] = (
                round(red * alpha_mix),
                round(green * alpha_mix),
                round(blue * alpha_mix),
            )
    output.save(ELLIPSE_OUTPUT, optimize=True)

    # Only the source's unobscured arc contains real pixels. Repeat that intact
    # icon-derived section instead of stretching the globe-occluded arc.
    intact = output.crop((20, 0, 900, HEIGHT)).resize((1024, HEIGHT), Image.Resampling.LANCZOS)
    seamless = Image.new("RGB", (WIDTH, HEIGHT))
    seamless.paste(intact, (0, 0))
    seamless.paste(intact, (1024, 0))
    seamless.save(SEAMLESS_OUTPUT, optimize=True)


def main() -> None:
    source = Image.open(SOURCE).convert("RGBA")
    bands: list[tuple[float, float] | None] = []
    for column in range(WIDTH):
        angle = (column / WIDTH) * math.tau
        bands.append(find_band(source, angle))

    valid = [index for index, band in enumerate(bands) if band is not None]
    if not valid:
        raise RuntimeError("No ring pixels found in source image.")

    for index, band in enumerate(bands):
        if band is not None:
            continue
        nearest = min(valid, key=lambda candidate: min(abs(candidate - index), WIDTH - abs(candidate - index)))
        bands[index] = bands[nearest]

    output = Image.new("RGB", (WIDTH, HEIGHT), (2, 1, 0))
    source_pixels = source.load()
    output_pixels = output.load()

    for column, band in enumerate(bands):
        assert band is not None
        inner, outer = band
        angle = (column / WIDTH) * math.tau
        cosine = math.cos(angle)
        sine = math.sin(angle)
        for row in range(HEIGHT):
            mix = row / (HEIGHT - 1)
            radius = inner + (outer - inner) * mix
            x = max(0, min(source.width - 1, round(CENTER_X + radius * cosine)))
            y = max(0, min(source.height - 1, round(CENTER_Y + radius * sine)))
            red, green, blue, alpha = source_pixels[x, y]
            alpha_mix = alpha / 255
            output_pixels[column, row] = (
                round(red * alpha_mix),
                round(green * alpha_mix),
                round(blue * alpha_mix),
            )

    output.save(OUTPUT, optimize=True)
    clean_section = output.crop((24, 0, 824, HEIGHT)).resize((1024, HEIGHT), Image.Resampling.LANCZOS)
    tiled = Image.new("RGB", (WIDTH, HEIGHT))
    tiled.paste(clean_section, (0, 0))
    tiled.paste(clean_section, (1024, 0))
    tiled.save(TILED_OUTPUT, optimize=True)
    make_ellipse_strip(source)
    print(OUTPUT)
    print(TILED_OUTPUT)
    print(ELLIPSE_OUTPUT)
    print(SEAMLESS_OUTPUT)


if __name__ == "__main__":
    main()
