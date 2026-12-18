"""Visual looks for new videos: background, colours, fonts and line feel, picked per video from its script.

Each look is a flat 2D treatment (cheap to render on any PC, no GPU needed), inspired by film styles such as
Lemo-Opuscar's (https://github.com/lemomo-ai/lemo-opuscar, adapted for our vertical lessons, not copied).

How it works
  * `choose_look()` scores every look against the script (its words and topic), subtracts a penalty for
    looks used by recent videos, and adds a small per-video jitter, so the look follows the content and
    never settles into a pattern ("always chalkboard for maths").
  * The choice is stored in `episodes/looks.json` ({clip id: {look, at}}); videos without an entry
    (all older ones) keep the original dark look, so re-rendering them changes nothing.
  * At render time `recolor()` maps every colour a scene uses onto the look by its role: light neutrals
    become the look's ink, dark neutrals its panel colour, and each hue (yellow, red, blue...) the look's
    own version of it. So an episode drawn with the kit colours fits any look without being rewritten.
  * `note` is the short style brief the animating agent reads (written into the episode file header).
"""
from __future__ import annotations

import colorsys
import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from engine.config_loader import ROOT_DIR

REGISTRY = ROOT_DIR / "episodes" / "looks.json"
RGB = tuple[int, int, int]

# static paper grain (rendered once by the browser, not per frame)
_GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'>"
          "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/>"
          "<feColorMatrix values='0 0 0 0 0.2  0 0 0 0 0.16  0 0 0 0 0.1  0 0 0 0.10 0'/></filter>"
          "<rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")

HUES = ("red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink")


@dataclass(frozen=True)
class Look:
    id: str
    name: str
    light: bool
    background: str          # CSS background for every scene
    base: RGB                # page colour behind everything
    ink: RGB                 # replaces light neutrals (white text and lines on the dark look)
    panel: RGB               # replaces dark neutrals (panels, text on accent pills)
    mid: RGB                 # replaces mid greys
    hues: dict               # role -> RGB, for each name in HUES
    accent: RGB
    font: str                # CSS font-family for labels and headings (fonts shipped with Windows)
    note: str                # style brief for the animating agent
    keywords: tuple = ()
    topics: dict = field(default_factory=dict)  # clip-id theme prefix -> prior weight 0..1
    glow: bool = False
    rough: float = 0.0       # hand-drawn wobble on lines (SVG displacement), 0 = clean
    caption_panel: str = "rgba(6,10,20,0.66)"
    caption_text: RGB = (255, 255, 255)
    base_fit: float = 0.0    # general-purpose looks get a little fit for any script


LOOKS: dict[str, Look] = {}


def _add(look: Look) -> None:
    LOOKS[look.id] = look


_add(Look(
    id="midnight", name="Midnight", light=False, background="", base=(5, 7, 13),
    ink=(255, 255, 255), panel=(10, 14, 24), mid=(148, 163, 184),
    hues={"red": (239, 68, 68), "orange": (249, 115, 22), "yellow": (250, 204, 21), "green": (52, 211, 153),
          "cyan": (34, 211, 238), "blue": (96, 165, 250), "purple": (167, 139, 250), "pink": (244, 114, 182)},
    accent=(56, 189, 248), font="Inter, 'Segoe UI', sans-serif", glow=True, base_fit=0.55,
    note="Midnight: the classic dark studio look. Glowing kit colours on deep navy; clean vector shapes.",
    keywords=("space", "universe", "planet", "star", "galaxy", "black hole", "white hole", "orbit", "future", "quantum",
              "zodiac", "moon", "sun", "telescope", "cosmic"),
    topics={"space": 0.6, "ai": 0.3, "tech": 0.2},
))
_add(Look(
    id="chalkboard", name="Chalkboard", light=False,
    background=("radial-gradient(ellipse 70% 40% at 30% 30%, rgba(255,255,255,0.05), transparent 70%), "
                "radial-gradient(ellipse 60% 35% at 75% 72%, rgba(255,255,255,0.04), transparent 70%), "
                "radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.45) 100%), "
                "linear-gradient(180deg, #1f3d2f, #132a1f)"),
    base=(19, 42, 31), ink=(240, 238, 228), panel=(16, 34, 26), mid=(150, 172, 158),
    hues={"red": (242, 140, 140), "orange": (246, 180, 110), "yellow": (247, 226, 120), "green": (170, 230, 160),
          "cyan": (140, 225, 225), "blue": (150, 200, 245), "purple": (195, 175, 240), "pink": (240, 165, 205)},
    accent=(247, 226, 120), font="'Ink Free', 'Segoe Print', cursive", rough=3.0,
    caption_panel="rgba(10,26,18,0.78)", caption_text=(240, 238, 228),
    note=("Chalkboard: a teacher working it out on a green board. Draw with simple chalk lines (stroke, little "
          "fill), hand-written labels, numbers and equations built step by step; underline and circle key bits."),
    keywords=("equation", "formula", "math", "number", "prove", "proof", "calculate", "percent", "probability",
              "geometry", "angle", "fraction", "algebra", "triangle", "sum", "multiply", "divide", "pattern",
              "logic", "puzzle", "theorem", "statistics"),
    topics={"math": 0.8, "data": 0.3, "hist": 0.1, "fin": 0.2},
))
_add(Look(
    id="blueprint", name="Blueprint", light=False,
    background=("repeating-linear-gradient(0deg, rgba(255,255,255,0.12) 0 2px, transparent 2px 180px), "
                "repeating-linear-gradient(90deg, rgba(255,255,255,0.12) 0 2px, transparent 2px 180px), "
                "repeating-linear-gradient(0deg, rgba(255,255,255,0.05) 0 1px, transparent 1px 36px), "
                "repeating-linear-gradient(90deg, rgba(255,255,255,0.05) 0 1px, transparent 1px 36px), "
                "radial-gradient(ellipse at center, transparent 50%, rgba(0,0,20,0.35) 100%), "
                "linear-gradient(180deg, #11478c, #0a3166)"),
    base=(10, 49, 102), ink=(235, 244, 255), panel=(8, 36, 80), mid=(150, 185, 225),
    hues={"red": (255, 135, 125), "orange": (255, 175, 95), "yellow": (255, 226, 120), "green": (150, 240, 190),
          "cyan": (150, 240, 255), "blue": (160, 215, 255), "purple": (195, 185, 255), "pink": (255, 165, 215)},
    accent=(255, 226, 120), font="Bahnschrift, 'Segoe UI', sans-serif",
    caption_panel="rgba(6,30,70,0.78)", caption_text=(235, 244, 255),
    note=("Blueprint: an engineer's drawing. Thin white technical lines, dimension arrows and measurements, "
          "cut-away views of parts, labelled callouts; things assemble or move like a mechanism."),
    keywords=("engine", "machine", "build", "built", "design", "structure", "bridge", "gear", "mechanism",
              "device", "invent", "engineer", "architecture", "car", "aircraft", "plane", "rocket", "motor",
              "pressure", "force", "battery", "circuit", "satellite", "tower", "dam", "wheel",
              "jet", "drone", "fuel", "friction", "stealth", "radar"),
    topics={"tech": 0.5, "cars": 0.7, "space": 0.3, "hist": 0.1},
))
_add(Look(
    id="pencil", name="Coloured pencil", light=True,
    background=(f"{_GRAIN}, radial-gradient(ellipse at center, transparent 60%, rgba(120,100,60,0.18) 100%), "
                "linear-gradient(180deg, #f8f4e8, #efe7d3)"),
    base=(246, 241, 228), ink=(55, 60, 70), panel=(234, 226, 208), mid=(150, 145, 135),
    hues={"red": (190, 70, 60), "orange": (214, 110, 50), "yellow": (205, 150, 30), "green": (70, 140, 80),
          "cyan": (40, 140, 150), "blue": (60, 110, 170), "purple": (120, 90, 170), "pink": (200, 90, 130)},
    accent=(40, 140, 150), font="'Segoe Print', 'Ink Free', cursive", rough=2.4,
    caption_panel="rgba(255,252,243,0.92)", caption_text=(45, 50, 60),
    note=("Coloured pencil: a science-notebook illustration on paper. Graphite outlines with soft coloured "
          "fills, labelled parts with leader lines, cross-sections and close-ups; calm, careful motion."),
    keywords=("cell", "body", "plant", "animal", "blood", "heart", "brain", "virus", "bacteria", "nature",
              "ocean", "species", "evolution", "organ", "immune", "health", "food", "sleep", "muscle", "bone",
              "gene", "dna", "insect", "tree", "flower", "weather", "rain", "earth", "volcano", "vaccine",
              "tsunami", "earthquake", "cloud", "continent", "plate", "magma", "research"),
    topics={"health": 0.8, "psych": 0.3, "space": 0.1},
))
_add(Look(
    id="woodcut", name="Woodcut print", light=True,
    background=(f"{_GRAIN}, radial-gradient(ellipse at center, transparent 55%, rgba(90,60,20,0.25) 100%), "
                "linear-gradient(180deg, #f1e7cf, #e4d4b0)"),
    base=(238, 228, 204), ink=(28, 24, 20), panel=(222, 208, 178), mid=(120, 105, 85),
    hues={"red": (160, 40, 35), "orange": (190, 95, 35), "yellow": (190, 135, 25), "green": (60, 95, 55),
          "cyan": (40, 95, 100), "blue": (40, 70, 110), "purple": (90, 60, 110), "pink": (160, 60, 80)},
    accent=(160, 40, 35), font="Rockwell, Georgia, serif", rough=1.4,
    caption_panel="rgba(246,238,218,0.94)", caption_text=(28, 24, 20),
    note=("Woodcut print: bold black shapes cut from a block, cream paper, one deep red. Strong silhouettes, "
          "thick outlines, few colours; scenes feel like printed plates in an old book."),
    keywords=("king", "queen", "empire", "war", "ancient", "century", "revolution", "history", "medieval",
              "battle", "dynasty", "myth", "legend", "treaty", "pharaoh", "rome", "roman", "castle", "ship",
              "explorer", "plague", "invention", "printing", "religion", "temple", "sword"),
    topics={"hist": 0.8, "art": 0.4, "writing": 0.3},
))
_add(Look(
    id="risograph", name="Risograph", light=True,
    background=(f"{_GRAIN}, radial-gradient(circle at 90% 7%, rgba(255,72,176,0.20) 0 230px, transparent 231px), "
                "radial-gradient(rgba(0,120,191,0.10) 2px, transparent 2.6px) 0 0 / 22px 22px, "
                "linear-gradient(180deg, #f8f4eb, #f1ebde)"),
    base=(247, 243, 234), ink=(35, 40, 80), panel=(236, 230, 218), mid=(150, 150, 170),
    hues={"red": (255, 72, 100), "orange": (255, 108, 47), "yellow": (240, 185, 0), "green": (0, 169, 92),
          "cyan": (0, 169, 180), "blue": (0, 120, 191), "purple": (120, 90, 200), "pink": (255, 72, 176)},
    accent=(255, 72, 176), font="Rockwell, Bahnschrift, sans-serif",
    caption_panel="rgba(255,255,255,0.92)", caption_text=(35, 40, 80),
    note=("Risograph print: two or three bright inks (pink, blue, yellow) on off-white paper, flat shapes "
          "slightly out of register, chunky numbers and simple charts. Playful and bold."),
    keywords=("money", "price", "market", "business", "brand", "startup", "invest", "sales", "economy",
              "career", "job", "interest", "profit", "customer", "social", "trend", "advert", "shop",
              "budget", "salary", "habit", "team", "growth", "subscription"),
    topics={"biz": 0.6, "fin": 0.6, "career": 0.6, "prod": 0.4, "design": 0.4, "comm": 0.4},
))
_add(Look(
    id="terminal", name="Retro terminal", light=False,
    background=("repeating-linear-gradient(0deg, rgba(0,0,0,0.25) 0 2px, transparent 2px 5px), "
                "radial-gradient(ellipse at center, rgba(40,255,120,0.07), transparent 65%), "
                "radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.7) 100%), #030a06"),
    base=(3, 10, 6), ink=(150, 255, 170), panel=(6, 22, 12), mid=(70, 150, 90),
    hues={"red": (255, 95, 85), "orange": (255, 160, 70), "yellow": (255, 205, 90), "green": (120, 255, 150),
          "cyan": (90, 255, 230), "blue": (110, 200, 255), "purple": (190, 150, 255), "pink": (255, 120, 200)},
    accent=(120, 255, 150), font="Consolas, 'Lucida Console', monospace", glow=True,
    caption_panel="rgba(0,12,5,0.82)", caption_text=(170, 255, 185),
    note=("Retro terminal: a glowing green screen. Monospace labels, boxes and lines like a diagram drawn "
          "in characters, data streaming, values ticking; keep shapes rectangular and crisp."),
    keywords=("code", "program", "algorithm", "computer", "data", "ai", "model", "network", "internet",
              "software", "hack", "bit", "binary", "password", "server", "encrypt", "robot", "chip", "memory",
              "database", "cyber", "app", "machine learning", "signal"),
    topics={"code": 0.8, "ai": 0.6, "tech": 0.4, "data": 0.4},
))
_add(Look(
    id="whiteboard", name="Whiteboard", light=True,
    background=("linear-gradient(115deg, rgba(255,255,255,0) 40%, rgba(255,255,255,0.7) 50%, rgba(255,255,255,0) 60%), "
                "radial-gradient(ellipse at center, transparent 60%, rgba(100,116,139,0.14) 100%), "
                "linear-gradient(180deg, #fcfdfe, #edf1f5)"),
    base=(250, 251, 252), ink=(30, 41, 59), panel=(236, 240, 244), mid=(140, 150, 165),
    hues={"red": (220, 40, 50), "orange": (240, 120, 20), "yellow": (225, 160, 0), "green": (20, 150, 70),
          "cyan": (0, 140, 170), "blue": (30, 90, 210), "purple": (110, 70, 200), "pink": (215, 60, 140)},
    accent=(30, 90, 210), font="'Ink Free', 'Segoe Print', cursive", rough=1.2,
    caption_panel="rgba(255,255,255,0.94)", caption_text=(30, 41, 59),
    note=("Whiteboard: marker sketches explained live. Dark outlines in 2-3 marker colours, arrows and boxes "
          "drawn on, quick doodles of people and objects, ticks and crosses; draw strokes on with s.draw."),
    keywords=("idea", "step", "steps", "plan", "how to", "learn", "explain", "process", "compare", "why",
              "mistake", "tip", "focus", "memory", "study", "decision", "problem", "solve", "write", "speak"),
    topics={"prod": 0.6, "psych": 0.5, "comm": 0.5, "writing": 0.5, "career": 0.3},
    base_fit=0.35,
))
_add(Look(
    id="neon", name="Neon", light=False,
    background=("radial-gradient(ellipse 80% 45% at 50% 40%, rgba(255,60,200,0.12), transparent 70%), "
                "radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,0.6) 100%), "
                "linear-gradient(180deg, #160a33, #07030f)"),
    base=(10, 5, 22), ink=(245, 240, 255), panel=(22, 10, 44), mid=(150, 130, 190),
    hues={"red": (255, 70, 110), "orange": (255, 150, 60), "yellow": (255, 240, 90), "green": (90, 255, 160),
          "cyan": (40, 245, 255), "blue": (80, 170, 255), "purple": (180, 110, 255), "pink": (255, 60, 200)},
    accent=(255, 60, 200), font="Bahnschrift, 'Segoe UI', sans-serif", glow=True,
    caption_panel="rgba(14,6,30,0.78)", caption_text=(250, 245, 255),
    note=("Neon: glowing tube-light lines on a dark night wall. Outline shapes only (no fills), two or three "
          "neon colours, things flicker on and pulse; signs, arrows and icons drawn as tubes."),
    keywords=("neon", "music", "night", "city", "electric", "game", "gaming", "party", "laser", "photon",
              "reels", "social media", "video", "streaming", "esports", "glow"),
    topics={"ai": 0.3, "psych": 0.3, "tech": 0.3, "design": 0.3},
    base_fit=0.1,
))
_add(Look(
    id="swiss", name="Swiss poster", light=True,
    background=("linear-gradient(180deg, #e30613 0 16px, transparent 16px), "
                "linear-gradient(90deg, transparent 0 119px, rgba(0,0,0,0.06) 119px 121px, transparent 121px 959px, "
                "rgba(0,0,0,0.06) 959px 961px, transparent 961px), linear-gradient(180deg, #f4f0e7, #ebe5d8)"),
    base=(243, 239, 230), ink=(17, 17, 17), panel=(228, 222, 210), mid=(130, 130, 130),
    hues={"red": (227, 6, 19), "orange": (240, 100, 20), "yellow": (245, 180, 0), "green": (0, 140, 80),
          "cyan": (0, 130, 160), "blue": (0, 80, 180), "purple": (90, 60, 160), "pink": (230, 50, 120)},
    accent=(227, 6, 19), font="Bahnschrift, 'Arial Narrow', sans-serif",
    caption_panel="rgba(255,255,255,0.95)", caption_text=(17, 17, 17),
    note=("Swiss poster: clean grid, black and one red, huge numbers and short words, bars and circles that "
          "snap into place. Flat geometry, no outlines-for-decoration, strong alignment."),
    keywords=("percent", "statistic", "number", "fact", "chart", "rule", "design", "poster", "typography",
              "survey", "rate", "average", "million", "billion", "ratio", "compare", "ranking"),
    topics={"design": 0.6, "data": 0.5, "biz": 0.3, "fin": 0.3, "art": 0.3},
    base_fit=0.2,
))
_add(Look(
    id="popart", name="Pop art", light=True,
    background=("radial-gradient(rgba(230,30,45,0.16) 3px, transparent 3.6px) 0 0 / 18px 18px, "
                "radial-gradient(ellipse at center, rgba(255,255,255,0.35), transparent 60%), "
                "linear-gradient(180deg, #ffe970, #ffd84a)"),
    base=(255, 228, 90), ink=(20, 20, 20), panel=(255, 250, 225), mid=(110, 100, 90),
    hues={"red": (230, 30, 45), "orange": (240, 90, 20), "yellow": (245, 120, 0), "green": (20, 150, 75),
          "cyan": (0, 160, 205), "blue": (20, 85, 215), "purple": (110, 50, 170), "pink": (235, 55, 150)},
    accent=(230, 30, 45), font="Impact, Bahnschrift, sans-serif",
    caption_panel="rgba(255,255,255,0.96)", caption_text=(20, 20, 20),
    note=("Pop art: comic-book energy. Thick black outlines, flat bright fills, halftone dots, burst shapes "
          "and big punchy numbers; objects pop in with bounce."),
    keywords=("fun", "food", "candy", "sugar", "celebrity", "culture", "pop", "brand", "viral", "surprising",
              "weird", "coffee", "chocolate", "pizza", "toy", "comic", "superhero", "movie", "fashion"),
    topics={"art": 0.3, "biz": 0.2, "psych": 0.2},
    base_fit=0.15,
))


# ------------------------------------------------------------------ choosing

def _theme(clip_id: str) -> str:
    m = re.match(r"clip-([a-z]+)-", clip_id)
    return m.group(1) if m else ""


def _jitter(clip_id: str, look_id: str) -> float:
    return int(hashlib.sha1(f"{clip_id}:{look_id}".encode()).hexdigest()[:6], 16) / 0xFFFFFF


def score_looks(clip_id: str, text: str, history: list[str]) -> dict[str, float]:
    """Fit to the script + topic prior + jitter - recency penalty. `history` = looks of recent videos, newest first."""
    low = " " + re.sub(r"[^a-z0-9 ]+", " ", text.lower()) + " "
    theme = _theme(clip_id)
    recent_pen = [6.0, 1.8, 1.2, 0.7, 0.6, 0.5, 0.3, 0.3, 0.2, 0.2]
    scores = {}
    for lid, lk in LOOKS.items():
        hits = sum(1 for k in lk.keywords if f" {k}" in low)
        fit = 3.4 * min(hits, 5) / 5 + 1.3 * lk.topics.get(theme, 0.0) + lk.base_fit
        pen = sum(recent_pen[i] for i, h in enumerate(history[:len(recent_pen)]) if h == lid)
        scores[lid] = round(fit + 0.9 * _jitter(clip_id, lid) - pen, 3)
    return scores


def load_registry(path: Path = REGISTRY) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def recent_history(registry: dict, exclude: str = "") -> list[str]:
    rows = sorted(((v.get("at", ""), v.get("look", "")) for k, v in registry.items() if k != exclude), reverse=True)
    return [lk for _, lk in rows]


def choose_look(clip_id: str, text: str, registry: dict) -> str:
    if clip_id in registry and registry[clip_id].get("look") in LOOKS:
        return registry[clip_id]["look"]
    scores = score_looks(clip_id, text, recent_history(registry, clip_id))
    return max(scores, key=lambda k: (scores[k], k))


def assign_look(clip_id: str, text: str, path: Path = REGISTRY, look_id: str | None = None) -> Look:
    """Choose (or set) and store the look for a new video. The caller holds a lock if jobs run in parallel."""
    reg = load_registry(path)
    lid = look_id if look_id in LOOKS else choose_look(clip_id, text, reg)
    if reg.get(clip_id, {}).get("look") != lid:
        reg[clip_id] = {"look": lid, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(reg, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return LOOKS[lid]


def look_for(clip_id: str, path: Path = REGISTRY) -> Look | None:
    """The stored look of a video, or None (older videos: render exactly as before)."""
    import os
    forced = os.environ.get("LS_LOOK", "")
    if forced in LOOKS:
        return LOOKS[forced]
    entry = load_registry(path).get(clip_id)
    return LOOKS.get(entry["look"]) if entry else None


# ------------------------------------------------------------------ recolouring

_RGB_RE = re.compile(r"rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*(?:,\s*([0-9.]+)\s*)?\)")
_HEX_RE = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z_-])")
_NAMED_RE = re.compile(r"""((?:fill|stroke|color|stop-color|backgroundColor|background)\s*[=:]\s*["']?)(white|black)\b""")


def role_of(rgb: RGB) -> str:
    r, g, b = (c / 255 for c in rgb)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    chroma = max(r, g, b) - min(r, g, b)
    if chroma < 0.16 or (s < 0.18 and chroma < 0.2):
        return "ink" if l > 0.75 else "panel" if l < 0.3 else "mid"
    if l < 0.12:
        return "panel"
    deg = h * 360
    for limit, name in ((12, "red"), (38, "orange"), (70, "yellow"), (165, "green"), (200, "cyan"),
                        (255, "blue"), (290, "purple"), (345, "pink")):
        if deg < limit:
            return name
    return "red"


def map_color(rgb: RGB, look: Look) -> RGB:
    role = role_of(rgb)
    if role == "ink":
        return look.ink
    if role == "panel":
        return look.panel
    if role == "mid":
        return look.mid
    return look.hues.get(role, look.accent)


def recolor(text: str, look: Look | None) -> str:
    """Map every colour in scene markup/CSS/JS onto the look (identity for the classic look)."""
    if look is None or look.id == "midnight" or not text:
        return text

    def rgb_sub(m: re.Match) -> str:
        r, g, b = map_color((int(m.group(1)), int(m.group(2)), int(m.group(3))), look)
        return f"rgba({r},{g},{b},{m.group(4)})" if m.group(4) is not None else f"rgb({r},{g},{b})"

    def hex_sub(m: re.Match) -> str:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        r, g, b = map_color((int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), look)
        return f"#{r:02x}{g:02x}{b:02x}"

    def named_sub(m: re.Match) -> str:
        r, g, b = look.ink if m.group(2) == "white" else look.panel
        return f"{m.group(1)}rgb({r},{g},{b})"

    text = _RGB_RE.sub(rgb_sub, text)
    text = _HEX_RE.sub(hex_sub, text)
    return _NAMED_RE.sub(named_sub, text)


def scene_css(p: str, look: Look) -> str:
    """Extra CSS for one scene: fonts, line feel."""
    css = [f"#{p} svg text {{ font-family: {look.font} !important; }}",
           f"#{p} .head, #{p} .badge {{ font-family: {look.font} !important; }}"]
    if look.light:
        css.append(f"#{p} .head {{ text-shadow: none !important; }}")
    if look.rough:
        css.append(f"#{p} svg.viz {{ filter: url(#{p}-rough); }}")
    return "\n    ".join(css)


def scene_defs(p: str, look: Look) -> str:
    """Hidden SVG with the look's filters (hand-drawn wobble)."""
    if not look.rough:
        return ""
    return (f'<svg width="0" height="0" style="position:absolute"><filter id="{p}-rough" x="-5%" y="-5%" '
            f'width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" '
            f'seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{look.rough}" '
            f'xChannelSelector="R" yChannelSelector="G"/></filter></svg>')


def flatten_glow(markup: str, p: str) -> str:
    """Looks without glow: the kit's glow filter becomes a no-op."""
    return re.sub(rf'<filter id="{re.escape(p)}-glow"[^>]*>.*?</filter>',
                  f'<filter id="{p}-glow"><feMerge><feMergeNode in="SourceGraphic"/></feMerge></filter>',
                  markup, count=1, flags=re.S)


def brief_line(look: Look) -> str:
    return (f"LOOK: {look.name} ({look.id}). {look.note} Use the kit colours (WHITE, YEL, BLUE, GREEN, RED, ORANGE): "
            f"the renderer turns them into this look's own ink and colours, so don't hard-code other palettes.")
