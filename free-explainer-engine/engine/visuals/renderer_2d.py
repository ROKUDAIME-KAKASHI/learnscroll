"""Procedural 2D scene renderer.

Each frame is built in layers:
  1. Background: gradient + soft accent light + dither (precomputed per scene).
  2. Content: the format-specific diagram, drawn at SUPERSAMPLE x resolution with
     real alpha blending, then camera-cropped and downscaled (= anti-aliasing).
  3. Bloom: content-only glow extracted against the background, blurred and added.
  4. UI: stage badge, heading and captions drawn at 1x with eased entrances.
Frames are streamed into FFmpeg as raw RGB (low RAM).
"""
import math
import os
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from engine.scene_planner.planner import ScenePlanItem
from engine.subtitles.generator import SubtitleCue
from engine.visuals.formats import (
    draw_art_gallery,
    draw_car_aero,
    draw_code_pointers,
    draw_finance_chart,
    draw_history_timeline,
    draw_math_paradox,
    draw_space_orbit,
    draw_stickmen_scene,
    draw_undersea_cables,
)


WIDTH = 1080
HEIGHT = 1920
FPS = 30
ASSETS_FONT_DIR = Path(__file__).resolve().parents[2] / "assets" / "fonts"

PALETTES = {
    "curiosity": ((11, 15, 29), (24, 38, 72), (56, 189, 248)),
    "scientific": ((8, 20, 26), (16, 78, 92), (52, 211, 153)),
    "ambient": ((15, 12, 28), (59, 28, 92), (167, 139, 250)),
    "educational": ((14, 18, 24), (20, 83, 45), (74, 222, 128)),
    "technology": ((10, 15, 28), (12, 74, 110), (34, 211, 238)),
    "documentary": ((28, 20, 13), (46, 32, 18), (245, 158, 11)),
}

VISUAL_BG_OVERRIDES = {
    "stickmen_dialogue": ((248, 250, 252), (226, 232, 240), (13, 148, 136)),
    "car_aero": ((17, 24, 39), (31, 41, 55), (239, 68, 68)),
    "space_orbit": ((3, 7, 18), (15, 23, 42), (96, 165, 250)),
    "undersea_cables": ((6, 24, 38), (12, 74, 110), (34, 211, 238)),
    "math_paradox": ((10, 25, 28), (19, 78, 74), (45, 212, 191)),
    "code_pointers": ((15, 23, 42), (30, 41, 59), (56, 189, 248)),
    "art_gallery": ((28, 25, 23), (68, 42, 34), (244, 114, 182)),
    "history_timeline": ((28, 20, 13), (58, 38, 18), (245, 158, 11)),
    "finance_chart": ((10, 24, 18), (6, 78, 59), (52, 211, 153)),
}


# --------------------------------------------------------------------------- easing

def ease_out_cubic(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1.0 - (1.0 - x) ** 3


def ease_in_out_sine(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


# --------------------------------------------------------------------------- fonts

@lru_cache(maxsize=64)
def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Prefer fonts dropped into assets/fonts (e.g. Inter-Bold.ttf), then Windows fonts."""
    local = sorted(ASSETS_FONT_DIR.glob("*Bold*.ttf" if bold else "*Regular*.ttf")) if ASSETS_FONT_DIR.exists() else []
    paths = [str(p) for p in local] + (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _wrap(draw, text: str, font: ImageFont.ImageFont, max_w: int) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        box = draw.textbbox((0, 0), test, font=font)
        if box[2] - box[0] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --------------------------------------------------------------------------- supersampled drawing

class ScaledDraw:
    """ImageDraw proxy: callers use 1080x1920 coordinates, drawing happens at s x scale.

    Geometry (first positional arg), `width`, `radius` and `font` are scaled; colours are
    untouched. `textbbox` answers in 1x units so layout code keeps working unchanged.
    """

    def __init__(self, draw: ImageDraw.ImageDraw, scale: int):
        self._d = draw
        self._s = scale
        self._fonts: dict[int, ImageFont.ImageFont] = {}

    def _xy(self, xy):
        if isinstance(xy, (int, float)):
            return xy * self._s
        return [self._xy(v) for v in xy]

    def _font(self, font):
        if self._s == 1 or not hasattr(font, "font_variant"):
            return font
        key = id(font)
        if key not in self._fonts:
            self._fonts[key] = font.font_variant(size=int(round(font.size * self._s)))
        return self._fonts[key]

    def _kw(self, kw: dict) -> dict:
        for k in ("width", "radius"):
            if k in kw and kw[k]:
                kw[k] = max(1, int(round(kw[k] * self._s)))
        if "font" in kw:
            kw["font"] = self._font(kw["font"])
        return kw

    def textbbox(self, xy, text, font=None, **kw):
        return self._d.textbbox(xy, text, font=font, **kw)

    def textlength(self, text, font=None, **kw):
        return self._d.textlength(text, font=font, **kw)

    def __getattr__(self, name):
        fn = getattr(self._d, name)

        def call(xy, *args, **kw):
            return fn(self._xy(xy), *args, **self._kw(kw))

        return call


# --------------------------------------------------------------------------- background

def _make_bg(top, bottom, accent, w: int, h: int, light: bool) -> Image.Image:
    """Vertical gradient + soft accent light from upper-centre + dither to kill banding."""
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
    t_arr = np.array(top, dtype=np.float32)[None, None, :]
    b_arr = np.array(bottom, dtype=np.float32)[None, None, :]
    arr = t_arr * (1.0 - ys) + b_arr * ys
    arr = np.broadcast_to(arr, (h, w, 3)).astype(np.float32)

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy, r = 0.5 * w, 0.40 * h, 0.75 * w
    d2 = ((xx - cx) ** 2 + ((yy - cy) * 0.75) ** 2) / (r * r)
    glow = np.exp(-d2)[..., None] * (0.06 if light else 0.16)
    arr = arr * (1.0 - glow) + np.array(accent, dtype=np.float32)[None, None, :] * glow

    rng = np.random.default_rng(7)
    arr += rng.uniform(-1.5, 1.5, size=(h, w, 1)).astype(np.float32)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")


# --------------------------------------------------------------------------- built-in visuals

def _draw_neural_network(draw, t_norm: float, accent: tuple[int, int, int]):
    nodes = [
        (240, 650), (540, 560), (840, 650),
        (200, 900), (540, 850), (880, 900),
        (340, 1120), (740, 1120),
    ]
    edges = [
        (0, 1), (1, 2), (0, 3), (0, 4), (1, 4), (2, 4), (2, 5),
        (3, 6), (4, 6), (4, 7), (5, 7), (6, 7),
    ]
    reveal = ease_out_cubic(t_norm * 3.0)
    for i, (a, b) in enumerate(edges):
        x1, y1 = nodes[a]
        x2, y2 = nodes[b]
        pulse = 0.4 + 0.6 * abs(math.sin(t_norm * math.pi * 2 + i * 0.5))
        alpha = int((60 + 140 * pulse) * reveal)
        draw.line([(x1, y1), (x2, y2)], fill=(*accent, alpha), width=4)
        p = (t_norm * 1.4 + i * 0.17) % 1.0
        px = x1 + (x2 - x1) * p
        py = y1 + (y2 - y1) * p
        draw.ellipse([px - 12, py - 12, px + 12, py + 12], fill=(*accent, int(70 * reveal)))
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 255, 255, int(235 * reveal)))

    for idx, (nx, ny) in enumerate(nodes):
        appear = ease_out_cubic(t_norm * 4.0 - idx * 0.12)
        if appear <= 0:
            continue
        r = (22 + 6 * math.sin(t_norm * math.pi * 4 + idx)) * appear
        draw.ellipse([nx - r - 18, ny - r - 18, nx + r + 18, ny + r + 18], fill=(*accent, 30))
        draw.ellipse([nx - r - 8, ny - r - 8, nx + r + 8, ny + r + 8], fill=(*accent, 55))
        draw.ellipse([nx - r, ny - r, nx + r, ny + r], fill=(*accent, 235), outline=(255, 255, 255, 210), width=3)
        draw.ellipse([nx - r * 0.45, ny - r * 0.55, nx - r * 0.05, ny - r * 0.15], fill=(255, 255, 255, 90))


def _draw_diagram_flow(draw, t_norm: float, accent: tuple[int, int, int], font: ImageFont.ImageFont, labels=None):
    labels = [l for l in (labels or []) if l][:4] or ["Step 1", "Step 2", "Step 3"]
    n = len(labels)
    y_positions = [580 + 160 * i for i in range(n)]
    progress = t_norm * n
    active = min(n - 1, int(progress))
    for i, (lbl, y) in enumerate(zip(labels, y_positions)):
        appear = ease_out_cubic((t_norm * n) - i * 0.35 + 0.35)
        if appear <= 0:
            continue
        dx = 60 * (1.0 - appear)
        is_act = i == active
        glow = ease_out_cubic((progress - i) * 3.0) if is_act else 0.0
        if is_act:
            draw.rounded_rectangle([228 + dx, y - 12, 852 + dx, y + 107], radius=32, fill=(*accent, int(40 * glow)))
        fill = (*accent, int(80 * appear)) if is_act else (255, 255, 255, int(22 * appear))
        outline = (*accent, int(240 * appear)) if is_act else (255, 255, 255, int(70 * appear))
        draw.rounded_rectangle([240 + dx, y, 840 + dx, y + 95], radius=24, fill=fill, outline=outline, width=3 if is_act else 2)
        box = draw.textbbox((0, 0), lbl, font=font)
        lw = box[2] - box[0]
        draw.text(((WIDTH - lw) // 2 + dx, y + 28), lbl, font=font, fill=(255, 255, 255, int((255 if is_act else 175) * appear)))
        if i < n - 1 and progress > i + 0.5:
            grow = ease_out_cubic((progress - i - 0.5) * 2.0)
            y0, y1 = y + 98, y_positions[i + 1] - 4
            draw.line([(540, y0), (540, y0 + (y1 - y0) * grow)], fill=(*accent, 200), width=5)


def _draw_timeline(draw, t_norm: float, accent: tuple[int, int, int], font: ImageFont.ImageFont, items=None):
    items = [x for x in (items or []) if x][:4] or ["Start", "Finish"]
    y_top, y_bot = 560, 1140
    draw.line([(300, y_top), (300, y_bot)], fill=(255, 255, 255, 60), width=5)
    fill_y = y_top + (y_bot - y_top) * ease_in_out_sine(t_norm * 1.15)
    draw.line([(300, y_top), (300, fill_y)], fill=(*accent, 240), width=7)
    gap = (1120 - 580) / max(1, len(items) - 1)
    milestones = [(f"{i + 1:02d}  {txt}", 580 + gap * i) for i, txt in enumerate(items)]
    for text, my in milestones:
        lit = ease_out_cubic((fill_y - my + 30) / 60.0)
        r = 12 + 6 * lit
        if lit > 0:
            draw.ellipse([300 - r - 14, my - r - 14, 300 + r + 14, my + r + 14], fill=(*accent, int(60 * lit)))
        draw.ellipse([300 - r, my - r, 300 + r, my + r], fill=(*accent, int(90 + 165 * lit)), outline=(255, 255, 255, 220), width=3)
        draw.text((345 + 12 * (1 - lit), my - 20), text, font=font, fill=(255, 255, 255, int(140 + 115 * lit)))


def _draw_particles(draw, t_norm: float, accent: tuple[int, int, int]):
    """Depth-layered bokeh: far particles are small/faint/slow, near ones big/soft/fast."""
    for i in range(46):
        depth = ((i * 37) % 100) / 100.0  # 0 = far, 1 = near
        speed = 40 + 160 * depth
        base_x = (90 + (i * 197) % 900)
        base_y = (420 + (i * 251) % 980)
        px = base_x + (18 + 30 * depth) * math.sin(t_norm * math.pi * 2 + i)
        py = base_y - speed * t_norm
        r = 3 + 26 * depth ** 2
        a = 60 + 120 * (1.0 - depth)
        col = accent if i % 4 else (255, 255, 255)
        if depth > 0.55:  # near: soft disc with halo
            draw.ellipse([px - r * 1.8, py - r * 1.8, px + r * 1.8, py + r * 1.8], fill=(*col, int(a * 0.18)))
            draw.ellipse([px - r, py - r, px + r, py + r], fill=(*col, int(a * 0.45)))
        else:
            draw.ellipse([px - r, py - r, px + r, py + r], fill=(*col, int(a)))


def _draw_kinetic_text(draw, t_norm: float, dur: float, accent: tuple[int, int, int], scene: ScenePlanItem):
    """Key-statement scene: counting stat (if any) + key phrase revealed word by word."""
    _draw_particles(draw, t_norm, tuple(int(c * 0.6) for c in accent))
    t = t_norm * dur
    phrase_top = 760
    if scene.stat_value:
        raw = scene.stat_value.replace(",", "")
        try:
            target = float(raw)
        except ValueError:
            target = 0.0
        decimals = len(raw.split(".")[1]) if "." in raw else 0
        v = target * ease_out_cubic((t - 0.35) / min(1.6, max(0.8, dur * 0.35)))
        txt = f"{v:,.{decimals}f}" if "," in scene.stat_value else f"{v:.{decimals}f}"
        if scene.stat_label == "%":
            txt += "%"
        appear = ease_out_cubic((t - 0.3) / 0.5)
        f_stat = _load_font(190, bold=True)
        w = draw.textlength(txt, font=f_stat)
        draw.text(((WIDTH - w) / 2, 560), txt, font=f_stat, fill=(*accent, int(255 * appear)))
        if scene.stat_label and scene.stat_label != "%":
            f_unit = _load_font(38, bold=True)
            lab = scene.stat_label.upper()
            lw = draw.textlength(lab, font=f_unit)
            draw.text(((WIDTH - lw) / 2, 800), lab, font=f_unit, fill=(255, 255, 255, int(230 * ease_out_cubic((t - 0.7) / 0.4))))
        phrase_top = 900
    size = 74 if len(scene.key_phrase) <= 40 else 62
    font = _load_font(size, bold=True)
    start = 1.0 if scene.stat_value else 0.45
    lines = _wrap(draw, scene.key_phrase, font, WIDTH - 220)[:4]
    space = draw.textlength(" ", font=font)
    wi = 0
    y = phrase_top
    for line in lines:
        words = line.split()
        lw = sum(draw.textlength(w, font=font) for w in words) + space * (len(words) - 1)
        x = (WIDTH - lw) / 2
        for w in words:
            e = ease_out_cubic((t - start - wi * 0.09) / 0.45)
            hot = len("".join(ch for ch in w if ch.isalnum())) >= 6 or any(ch.isdigit() for ch in w)
            col = accent if hot else (255, 255, 255)
            draw.text((x, y + 40 * (1 - e)), w, font=font, fill=(*col, int(255 * e)))
            x += draw.textlength(w, font=font) + space
            wi += 1
        y += int(size * 1.18)
    rule = ease_out_cubic((t - start - wi * 0.09) / 0.6)
    if rule > 0:
        half = 150 * rule
        draw.rounded_rectangle([540 - half, phrase_top - 40, 540 + half, phrase_top - 32], radius=4, fill=(*accent, 255))


# --------------------------------------------------------------------------- camera

def _camera_box(camera: str, t: float, w: int, h: int) -> tuple[float, float, float, float]:
    """Crop box (in w x h layer coords) for a camera move. Static still breathes slightly."""
    e = ease_in_out_sine(t)
    dx = dy = 0.0
    if camera == "slow_zoom_in":
        z = 1.0 + 0.08 * e
    elif camera == "slow_zoom_out":
        z = 1.08 - 0.08 * e
    elif camera == "pan_up":
        z, dy = 1.07, 0.03 * (1.0 - 2.0 * e)
    elif camera == "pan_right":
        z, dx = 1.07, -0.03 * (1.0 - 2.0 * e)
    else:
        z = 1.0 + 0.025 * e
    cw, ch = w / z, h / z
    x0 = (w - cw) / 2.0 + dx * w
    y0 = (h - ch) / 2.0 + dy * h
    x0 = min(max(0.0, x0), w - cw)
    y0 = min(max(0.0, y0), h - ch)
    return (x0, y0, x0 + cw, y0 + ch)


# --------------------------------------------------------------------------- UI panels

@lru_cache(maxsize=128)
def _panel_masks(w: int, h: int, radius: int, border: int) -> tuple[Image.Image, Image.Image]:
    """Anti-aliased (2x supersampled) fill and border masks for a rounded panel."""
    s = 2
    fill = Image.new("L", (w * s, h * s), 0)
    ImageDraw.Draw(fill).rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=radius * s, fill=255)
    ring = Image.new("L", (w * s, h * s), 0)
    if border > 0:
        ImageDraw.Draw(ring).rounded_rectangle(
            [0, 0, w * s - 1, h * s - 1], radius=radius * s, outline=255, width=border * s
        )
    return fill.reduce(s), ring.reduce(s)


def _paste_panel(frame: Image.Image, box, radius: int, fill_rgba, outline_rgba=None, border: int = 0, fade: float = 1.0):
    x0, y0, x1, y1 = (int(round(v)) for v in box)
    w, h = max(2, x1 - x0), max(2, y1 - y0)
    fill_m, ring_m = _panel_masks(w, h, radius, border)
    a = fill_rgba[3] / 255.0 * fade
    frame.paste(fill_rgba[:3], (x0, y0, x0 + w, y0 + h), fill_m.point(lambda v: int(v * a)))
    if outline_rgba and border > 0:
        ao = outline_rgba[3] / 255.0 * fade
        frame.paste(outline_rgba[:3], (x0, y0, x0 + w, y0 + h), ring_m.point(lambda v: int(v * ao)))


def _fit_heading(draw: ImageDraw.ImageDraw, text: str, max_w: int, max_lines: int = 3):
    for size in (64, 58, 52, 46):
        font = _load_font(size, bold=True)
        lines = _wrap(draw, text, font, max_w)
        if len(lines) <= max_lines:
            return font, lines, int(size * 1.2)
    font = _load_font(46, bold=True)
    return font, _wrap(draw, text, font, max_w)[:max_lines], 55


def _draw_karaoke_caption(frame, ui, cue, global_t: float, font, accent, is_light_bg: bool):
    """Word-timed caption: words appear as spoken, the current word sits on an accent pill."""
    e_cap = ease_out_cubic((global_t - cue.start_sec) / 0.18)
    space = ui.textlength(" ", font=font)
    max_w = WIDTH - 200
    lines: list[list[tuple[str, float, float, float]]] = [[]]  # (word, start, end, width)
    line_w = 0.0
    for word, ws, we in cue.words:
        w = ui.textlength(word, font=font)
        if lines[-1] and line_w + space + w > max_w:
            lines.append([])
            line_w = 0.0
        line_w += (space if lines[-1] else 0) + w
        lines[-1].append((word, ws, we, w))
    lines = lines[:3]

    line_h = 64
    cap_h = len(lines) * line_h + 44
    cap_y0 = HEIGHT - 360 - cap_h // 2 + int(18 * (1.0 - e_cap))
    panel_fill = (15, 23, 42, 215) if is_light_bg else (6, 10, 20, 170)
    _paste_panel(frame, (64, cap_y0, WIDTH - 64, cap_y0 + cap_h), 30, panel_fill, (*accent, 150), 2, fade=0.6 + 0.4 * e_cap)

    text_dark = sum(accent) / 3 > 150  # bright accents need dark text on the pill
    cy = cap_y0 + 22
    for line in lines:
        total = sum(x[3] for x in line) + space * (len(line) - 1)
        lx = (WIDTH - total) / 2
        for word, ws, we, w in line:
            spoken = global_t >= ws
            current = ws <= global_t < we + 0.08
            if current:
                pop = ease_out_cubic((global_t - ws) / 0.12)
                pad = 10
                _paste_panel(frame, (lx - pad, cy - 2, lx + w + pad, cy + line_h - 8), 14,
                             (*accent, 235), fade=pop)
            alpha = 255 if spoken else 110
            col = (10, 14, 24) if (current and text_dark) else (255, 255, 255)
            if not current:
                ui.text((lx + 2, cy + 3), word, font=font, fill=(0, 0, 0, int(130 * e_cap)))
            ui.text((lx, cy), word, font=font, fill=(*col, int(alpha * e_cap)))
            lx += w + space
        cy += line_h


# --------------------------------------------------------------------------- main

def render_scene_mp4(
    scene: ScenePlanItem,
    duration_sec: float,
    cues: list[SubtitleCue],
    scene_start_sec: float,
    out_mp4: Path,
    fps: int = FPS,
    tail_sec: float = 0.0,
    supersample: int = 2,
    bloom: bool = True,
    crf: int = 14,
    preset: str = "veryfast",
) -> Path:
    """Render one scene at 1080x1920 straight into an FFmpeg rawvideo pipe.

    `tail_sec` renders extra frames after the scene so the assembler can cross-fade
    into the next scene without shifting audio sync.
    """
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    if scene.visual_type in VISUAL_BG_OVERRIDES:
        top, bottom, accent = VISUAL_BG_OVERRIDES[scene.visual_type]
    else:
        top, bottom, accent = PALETTES.get(scene.music_mood, PALETTES["curiosity"])

    is_light_bg = scene.visual_type == "stickmen_dialogue"
    ss = max(1, int(supersample))
    bg_big = _make_bg(top, bottom, accent, WIDTH * ss, HEIGHT * ss, is_light_bg)
    low_size = (WIDTH // 4, HEIGHT // 4)
    bg_low = bg_big.resize(low_size, Image.BILINEAR)
    use_bloom = bloom and not is_light_bg

    font_stage = _load_font(30, bold=True)
    font_wb_heading = _load_font(42, bold=True)
    font_sub = _load_font(46, bold=True)
    font_diagram = _load_font(32, bold=True)

    # Frame counts come from absolute timestamps so rounding never drifts from the audio.
    scene_frames = max(1, int(round((scene_start_sec + duration_sec) * fps)) - int(round(scene_start_sec * fps)))
    tail_frames = int(round(tail_sec * fps))
    total_frames = scene_frames + tail_frames

    measure = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    head_font, head_lines, head_lh = _fit_heading(measure, scene.heading, WIDTH - 160)
    stage_label = scene.stage.replace("_", " ")[:28]
    sb = measure.textbbox((0, 0), stage_label, font=font_stage)
    badge_w = (sb[2] - sb[0]) + 64

    heading_col = (15, 23, 42) if is_light_bg else (255, 255, 255)
    badge_text_col = (15, 23, 42) if is_light_bg else (255, 255, 255)
    shadow_col = (255, 255, 255) if is_light_bg else (0, 0, 0)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-an",
        "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert proc.stdin is not None

    try:
        for f_idx in range(total_frames):
            t_norm = min(1.0, f_idx / float(max(1, scene_frames - 1)))
            t_cam = f_idx / float(max(1, total_frames - 1))
            local_sec = f_idx / float(fps)
            global_t = scene_start_sec + local_sec

            # ---- content layer (supersampled, real alpha blending)
            big = bg_big.copy()
            draw = ScaledDraw(ImageDraw.Draw(big, "RGBA"), ss)
            vt = scene.visual_type
            if vt == "stickmen_dialogue":
                speaker = "right" if (scene.id % 2 == 0) else "left"
                draw_stickmen_scene(draw, t_norm, scene.heading, scene.caption, speaker, font_wb_heading, font_diagram, _wrap)
            elif vt == "car_aero":
                draw_car_aero(draw, t_norm, accent, font_diagram)
            elif vt == "space_orbit":
                draw_space_orbit(draw, t_norm, accent, font_diagram)
            elif vt == "undersea_cables":
                draw_undersea_cables(draw, t_norm, accent, font_diagram)
            elif vt == "math_paradox":
                draw_math_paradox(draw, t_norm, accent, font_diagram)
            elif vt == "code_pointers":
                draw_code_pointers(draw, t_norm, accent, font_diagram)
            elif vt == "art_gallery":
                draw_art_gallery(draw, t_norm, accent, font_diagram)
            elif vt == "history_timeline":
                draw_history_timeline(draw, t_norm, accent, font_diagram)
            elif vt == "finance_chart":
                draw_finance_chart(draw, t_norm, accent, font_diagram)
            elif vt == "neural_network":
                _draw_neural_network(draw, t_norm, accent)
            elif vt == "diagram_flow":
                _draw_diagram_flow(draw, t_norm, accent, font_diagram, scene.points)
            elif vt == "timeline":
                _draw_timeline(draw, t_norm, accent, font_diagram, scene.points)
            else:  # kinetic_text and any unknown type: never an empty filler scene
                _draw_kinetic_text(draw, t_norm, duration_sec, accent, scene)

            # ---- camera move + downsample in one resize (anti-aliasing)
            box = _camera_box(scene.camera, t_cam, WIDTH * ss, HEIGHT * ss)
            frame = big.resize((WIDTH, HEIGHT), Image.BOX, box=box)

            # ---- bloom: glow only where content differs from the background
            if use_bloom:
                low = frame.resize(low_size, Image.BILINEAR)
                diff = ImageChops.subtract(low, bg_low).filter(ImageFilter.GaussianBlur(7))
                diff = diff.point(lambda v: min(255, int(v * 0.7)))
                frame = ImageChops.add(frame, diff.resize((WIDTH, HEIGHT), Image.BILINEAR))

            ui = ImageDraw.Draw(frame, "RGBA")

            # ---- stage badge + kinetic heading (ease-out slide & fade)
            e_head = ease_out_cubic(local_sec / 0.55)
            _paste_panel(frame, (80, 150, 80 + badge_w, 210), 30, (*accent, 70), (*accent, 200), 2, fade=e_head)
            ui.text((112, 160), stage_label, font=font_stage, fill=(*badge_text_col, int(245 * e_head)))

            hy = 250 + int(40 * (1.0 - e_head))
            for line in head_lines:
                ui.text((82, hy + 4), line, font=head_font, fill=(*shadow_col, int(110 * e_head)))
                ui.text((80, hy), line, font=head_font, fill=(*heading_col, int(255 * e_head)))
                hy += head_lh

            # ---- synchronized caption with pop-in per cue
            active_cue = None
            for c in cues:
                if c.start_sec <= global_t <= c.end_sec:
                    active_cue = c
                    break
            if active_cue is not None and active_cue.words:
                _draw_karaoke_caption(frame, ui, active_cue, global_t, font_sub, accent, is_light_bg)
            else:
                active_cap = active_cue.text if active_cue else scene.caption
                cue_start = active_cue.start_sec if active_cue else scene_start_sec
                e_cap = ease_out_cubic((global_t - cue_start) / 0.2)
                cap_lines = _wrap(ui, active_cap, font_sub, WIDTH - 200)[:3]
                if cap_lines:
                    cap_h = len(cap_lines) * 60 + 48
                    cap_y0 = HEIGHT - 360 - cap_h // 2 + int(18 * (1.0 - e_cap))
                    panel_fill = (15, 23, 42, 215) if is_light_bg else (6, 10, 20, 170)
                    _paste_panel(frame, (64, cap_y0, WIDTH - 64, cap_y0 + cap_h), 30, panel_fill, (*accent, 150), 2, fade=0.6 + 0.4 * e_cap)
                    cy = cap_y0 + 24
                    for line in cap_lines:
                        bb = ui.textbbox((0, 0), line, font=font_sub)
                        lx = (WIDTH - (bb[2] - bb[0])) // 2
                        ui.text((lx + 2, cy + 3), line, font=font_sub, fill=(0, 0, 0, int(140 * e_cap)))
                        ui.text((lx, cy), line, font=font_sub, fill=(255, 255, 255, int(120 + 135 * e_cap)))
                        cy += 60

            # ---- bottom progress bar
            ui.rectangle([0, HEIGHT - 10, int(WIDTH * t_norm), HEIGHT], fill=(*accent, 255))

            proc.stdin.write(frame.tobytes())
    finally:
        proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"FFmpeg scene render failed for scene {scene.id} (code {ret})")

    return out_mp4
