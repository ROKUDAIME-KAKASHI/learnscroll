"""Narrator personas: each theme gets its own voice and delivery, so the feed doesn't sound like one
long video. The persona is chosen from the episode id (`clip-<theme>-<n>`).

speed  - multiplies the per-stage pace from delivery.py (>1 faster)
gap    - multiplies the held pauses between sentences
lead   - multiplies the breath before the reveal
fx     - extra FFmpeg audio filter on the voice only (applied before mastering), "" for none
"""
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Persona:
    name: str
    voice: str
    speed: float = 1.0
    gap: float = 1.0
    lead: float = 1.0
    fx: str = ""

    def key(self) -> str:
        return f"{self.name}|{self.voice}|{self.speed}|{self.gap}|{self.lead}"


COMMENTATOR = Persona("pit-lane commentator", "am_fenrir", speed=1.07, gap=0.75, lead=0.8)
# a blend of two voices (Kokoro averages them): calm, steady, unlike any other theme's narrator
MISSION_CONTROL = Persona("mission control", "am_michael,bm_george", speed=1.0, gap=1.2, lead=1.4)
STORYTELLER = Persona("storyteller", "bm_george", speed=0.98, gap=1.25, lead=1.8)
GALLERY = Persona("gallery guide", "bf_emma", speed=0.97, gap=1.2, lead=1.3)
ENGINEER = Persona("engineer", "am_michael", speed=1.03, gap=0.95, lead=1.0)
PUZZLE_HOST = Persona("puzzle host", "af_bella", speed=1.04, gap=1.15, lead=1.4)
COACH = Persona("coach", "af_heart", speed=1.05, gap=0.9, lead=1.0)
ANALYST = Persona("analyst", "am_puck", speed=1.02, gap=1.0, lead=1.1)

THEME_PERSONAS: dict[str, Persona] = {
    "cars": COMMENTATOR,
    "space": MISSION_CONTROL,
    "hist": STORYTELLER,
    "art": GALLERY, "design": GALLERY,
    "tech": ENGINEER, "code": ENGINEER, "ai": ENGINEER,
    "math": PUZZLE_HOST,
    "career": COACH, "prod": COACH, "psych": COACH, "writing": COACH, "comm": COACH, "health": COACH,
    "biz": ANALYST, "fin": ANALYST, "data": ANALYST,
}
DEFAULT = COACH


def theme_of(clip_id: str) -> str:
    m = re.match(r"clip-([a-z]+)-", clip_id or "")
    return m.group(1) if m else ""


def persona_for(clip_id: str) -> Persona:
    return THEME_PERSONAS.get(theme_of(clip_id), DEFAULT)
