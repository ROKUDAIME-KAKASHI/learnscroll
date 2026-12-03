import re
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ScenePlanItem:
    id: int
    stage: str
    heading: str
    narration: str
    visual_type: str
    animation: str
    camera: str
    caption: str
    music_mood: str
    engine: str  # "pillow_2d" | "manim" | "blender"
    is_hook: bool
    # Topic-specific labels for step visuals (diagram_flow / timeline). Never generic.
    points: list[str] = field(default_factory=list)
    # Big number for the key-statement visual, e.g. ("28,000", "km per hour").
    stat_value: str = ""
    stat_label: str = ""
    # Short line shown big by the key-statement visual.
    key_phrase: str = ""
    # Parameters from the visual director (script-driven episodes): direction, icons, numbers...
    params: dict = field(default_factory=dict)


def select_visual_engine(visual_type: str) -> str:
    if visual_type in {"manim_equation", "manim_graph"}:
        return "manim"
    if visual_type in {"blender_3d"}:
        return "blender"
    return "pillow_2d"


_UNIT_WORDS = (
    "percent", "%", "kilometers", "kilometres", "km", "miles", "mph", "years", "days", "hours", "minutes",
    "seconds", "people", "pairs", "times", "meters", "dollars", "bce", "ce", "months", "x",
)


_TENS = {"ten": 10, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}


def _words_to_digits(text: str) -> str:
    """'nearly ninety percent' -> 'nearly 90 percent' so spoken-style numbers become stats."""
    return re.sub(r"\b(" + "|".join(_TENS) + r")(?=\s+percent\b)", lambda m: str(_TENS[m.group(1).lower()]), text, flags=re.I)


def extract_stat(text: str) -> tuple[str, str]:
    """First meaningful number in the narration plus the unit words after it."""
    text = _words_to_digits(text)
    for m in re.finditer(r"(\d(?:[\d,]*\d)?(?:\.\d+)?)\s*(%|[A-Za-z]+(?:\s+(?:per|a|an)\s+[A-Za-z]+)?)?", text):
        value, unit = m.group(1), (m.group(2) or "").strip()
        if value in {"1", "2"} and not unit.lower().startswith(_UNIT_WORDS):
            continue  # "Formula 1", "2-minute" style names are not stats
        if unit and not unit.lower().startswith(_UNIT_WORDS):
            unit = ""
        if unit.lower() == "percent":
            unit = "%"
        return value, unit
    return "", ""


_STOP_TAIL = {"as", "the", "a", "an", "on", "of", "to", "and", "or", "but", "in", "at", "by", "for", "with", "is", "are", "than"}


def _trim(words: list[str], max_words: int) -> str:
    words = words[:max_words]
    while len(words) > 3 and words[-1].lower().strip(",.") in _STOP_TAIL:
        words = words[:-1]
    return " ".join(words).strip(" ,;:")


def derive_key_phrase(caption: str, narration: str, stat_value: str = "", max_words: int = 9) -> str:
    """Short punchy line for the key-statement visual.

    With a stat: the clause that contains the number. Otherwise: the caption if short,
    else the first real clause of the narration. Trimmed on a whole word, no dangling "the".
    """
    clauses = [c.strip(" .") for c in re.split(r"[.,;:!?—]", narration) if c.strip(" .")]

    def grown(i: int) -> str:
        """Clause i, joined with the following clause(s) while it is too short to say anything."""
        words = clauses[i].split()
        j = i + 1
        while len(words) < 6 and j < len(clauses):
            words += clauses[j].split()
            j += 1
        return _trim(words, max_words + 1)

    if stat_value:
        for i, c in enumerate(clauses):
            if stat_value in c or stat_value in _words_to_digits(c):
                return grown(i)
    cap = caption.strip()
    if 0 < len(cap.split()) <= max_words:
        return cap
    return grown(0) if clauses else _trim(narration.split(), max_words)


def derive_points(narration: str, n: int = 4) -> list[str]:
    """Fallback step labels taken from this scene's own narration (so always on-topic)."""
    parts = [p.strip(" .,") for p in re.split(r"[.,;:!?—]", narration) if len(p.split()) >= 2]
    out = []
    for p in parts:
        words = p.split()
        out.append(" ".join(words[:4]) + ("…" if len(words) > 4 else ""))
        if len(out) == n:
            break
    return out or [narration[:24]]


def plan_scenes(project: dict[str, Any]) -> list[ScenePlanItem]:
    planned: list[ScenePlanItem] = []
    for raw in project["scenes"]:
        vtype = raw.get("visual_type", "kinetic_text")
        if vtype == "particles":  # legacy filler: always upgrade to a content-bearing visual
            vtype = "kinetic_text"
        narration = raw["narration"]
        caption = raw["caption"]
        stat_v, stat_l = (raw.get("stat") or [None, None])[:2] if raw.get("stat") else extract_stat(narration)
        planned.append(
            ScenePlanItem(
                id=int(raw["id"]),
                stage=raw.get("stage", "CORE"),
                heading=raw["heading"],
                narration=narration,
                visual_type=vtype,
                animation=raw.get("animation", "drift_pulse"),
                camera=raw.get("camera", "static"),
                caption=caption,
                music_mood=raw.get("music_mood", "curiosity"),
                engine=select_visual_engine(vtype),
                is_hook=bool(raw.get("hook", False)),
                points=list(raw.get("points") or derive_points(narration)),
                stat_value=stat_v or "",
                stat_label=stat_l or "",
                key_phrase=raw.get("key_phrase") or derive_key_phrase(caption, narration, stat_v or ""),
                params=dict(raw.get("params") or {}),
            )
        )
    return planned
