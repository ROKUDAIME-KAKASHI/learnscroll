"""Authoring kit for bespoke, per-episode scene animations (HyperFrames engine).

Every episode gets its own animation file, `episodes/<clip-id>.py`, with one function per scene:

    from engine.visuals.kit import Scene, YEL, BLUE

    def scene_3(p, d, a, sc):
        \"\"\"0:09-0:14  Green sweet-spot zone highlighted between 20% and 80%.\"\"\"
        s = Scene(p, d, a)
        s.add(f'<rect id="{s.id("zone")}" x="300" y="700" width="480" height="300" fill="{s.rgba(GREEN, .3)}"/>')
        s.enter("zone", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.2, dur=0.8)
        s.counter("pct", 540, 1150, 80, at=0.4, dur=1.2, suffix="%")
        return s.build()

Canvas: 1080 x 1920. Keep the action between y=420 and y=1450 (the badge sits above, the
subtitles below ~1480). `d` is the scene length in seconds (the narration line's real duration),
`a` the palette accent (r, g, b), `sc` the planned scene (sc.narration, sc.params["numbers"]...).

Rules (checked by `render_script_episodes.py --check`):
  * show the scene's own idea with motion; no sentences on screen (<= 4 words per text element)
  * deterministic: no Math.random / Date; loops are computed from `d`
  * every element animated through the GSAP timeline `tl` (the engine seeks it frame by frame)
"""
from __future__ import annotations

import json
import math
import re

from engine.visuals import hf_icons_extra  # noqa: F401  (registers the extra icons: car, battery, moon...)
from engine.visuals.hf_archetypes import H, W, _svg, icon as _icon
from engine.visuals.hf_generic import BLUE, GREEN, ORANGE, RED, YEL, _counter, _rgb, _rgba, _tag

__all__ = ["Scene", "YEL", "RED", "BLUE", "GREEN", "ORANGE", "WHITE", "W", "H", "math"]

WHITE = (255, 255, 255)


def _js(obj) -> str:
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)


class Scene:
    def __init__(self, p: str, d: float, accent):
        self.p, self.d, self.a = p, float(d), tuple(accent)
        self.parts: list[str] = []
        self.defs: list[str] = []
        self.js: list[str] = []
        self.css: list[str] = []
        self.glow = f'filter="url(#{p}-glow)"'

    # ---------------------------------------------------------------- markup
    def id(self, key: str) -> str:
        return f"{self.p}-{key}"

    @staticmethod
    def rgb(c) -> str:
        return _rgb(c)

    @staticmethod
    def rgba(c, alpha: float) -> str:
        return _rgba(c, alpha)

    def add(self, svg: str) -> "Scene":
        """Raw SVG. Give animated elements ids made with s.id('name')."""
        self.parts.append(svg)
        return self

    def define(self, svg: str) -> "Scene":
        """Gradients, markers, clipPaths (ids should use s.id(...))."""
        self.defs.append(svg)
        return self

    def group(self, key: str, inner: str, x: float = 0, y: float = 0) -> "Scene":
        self.parts.append(f'<g id="{self.id(key)}" transform="translate({x:.1f},{y:.1f})">{inner}</g>')
        return self

    def icon(self, name: str, key: str, x: float, y: float, size: float = 140, color=None) -> "Scene":
        """One of the line icons in hf_archetypes.ICONS, wrapped in a <g id> so it can be animated."""
        self.parts.append(f'<g id="{self.id(key)}">' + _icon(name, self.id(key + "-i"), x, y, size, color or self.a) + "</g>")
        return self

    def text(self, key: str, x: float, y: float, s: str, size: int = 44, color=None, weight: int = 800) -> "Scene":
        words = len(str(s).split())
        if words > 4:
            raise ValueError(f"on-screen text '{s}' has {words} words; subtitles carry the narration (max 4)")
        col = color if isinstance(color, str) else _rgb(color or WHITE)
        self.parts.append(_tag(self.id(key), x, y, s, size, col, weight))
        return self

    def counter(self, key: str, x: float, y: float, value: float, at: float, dur: float = 1.2,
                prefix: str = "", suffix: str = "", size: int = 72, color=None, decimals: int = 0,
                start: float = 0.0) -> "Scene":
        """A number that counts from `start` (default 0) to `value`."""
        self.text(key, x, y, f"{prefix}{start:.{decimals}f}{suffix}", size, color, 900)
        if start == 0:
            self.js.append(_counter(self.id(key), value, at, dur, prefix=prefix, suffix=suffix, decimals=decimals))
        else:
            self.js.append(
                f'(function(){{var el=document.querySelector("#{self.id(key)}"),o={{v:{start}}};'
                f'tl.fromTo(o,{{v:{start}}},{{v:{value},duration:{dur:.2f},ease:"power2.out",onUpdate:function(){{'
                f'el.textContent={_js(prefix)}+o.v.toFixed({decimals})+{_js(suffix)};}}}},{at:.2f});}})();')
        return self

    def arrow(self, key: str, x1, y1, x2, y2, color=None, width: int = 9) -> "Scene":
        c = _rgb(color or YEL)
        ang = math.atan2(y2 - y1, x2 - x1)
        hx1, hy1 = x2 - 30 * math.cos(ang - 0.45), y2 - 30 * math.sin(ang - 0.45)
        hx2, hy2 = x2 - 30 * math.cos(ang + 0.45), y2 - 30 * math.sin(ang + 0.45)
        self.parts.append(
            f'<g id="{self.id(key)}"><path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} M{hx1:.1f} {hy1:.1f} L{x2:.1f} {y2:.1f} '
            f'L{hx2:.1f} {hy2:.1f}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round"/></g>')
        return self

    # ---------------------------------------------------------------- motion (GSAP timeline `tl`)
    def enter(self, key: str, frm: dict, at: float = 0.0, dur: float = 0.6, ease: str = "power3.out") -> "Scene":
        """Animate FROM `frm` to the element's natural state (also fades in)."""
        to = {k: v for k, v in _natural(frm).items()}
        to.update({"opacity": 1, "duration": dur, "ease": ease})
        f = {"opacity": 0, **frm}
        self.js.append(f'tl.fromTo("#{self.id(key)}",{_js(f)},{_js(to)},{at:.3f});')
        return self

    def to(self, key: str, props: dict, at: float, dur: float = 0.8, ease: str = "power2.inOut") -> "Scene":
        self.js.append(f'tl.to("#{self.id(key)}",{_js({**props, "duration": dur, "ease": ease})},{at:.3f});')
        return self

    def set(self, key: str, props: dict, at: float = 0.0) -> "Scene":
        self.js.append(f'tl.set("#{self.id(key)}",{_js(props)},{at:.3f});')
        return self

    def from_to(self, key: str, frm: dict, to: dict, at: float, dur: float = 0.8, ease: str = "power2.inOut") -> "Scene":
        self.js.append(f'tl.fromTo("#{self.id(key)}",{_js(frm)},{_js({**to, "duration": dur, "ease": ease})},{at:.3f});')
        return self

    def loop(self, key: str, props: dict, cycle: float, at: float = 0.0, until: float | None = None,
             ease: str = "sine.inOut") -> "Scene":
        """Back-and-forth motion repeated until the scene ends (yoyo)."""
        span = max(cycle, (until if until is not None else self.d) - at)
        reps = max(1, int(span // cycle) - 1) | 1
        self.js.append(f'tl.to("#{self.id(key)}",{_js({**props, "duration": cycle, "ease": ease, "yoyo": True, "repeat": reps})},{at:.3f});')
        return self

    def draw(self, key: str, length: float, at: float, dur: float = 0.9, ease: str = "power2.out") -> "Scene":
        """Reveal a stroked path drawn by s.add(... stroke-dasharray=L stroke-dashoffset=L ...)."""
        self.js.append(f'tl.fromTo("#{self.id(key)}",{{"attr":{{"stroke-dashoffset":{length:.1f}}}}},'
                       f'{{"attr":{{"stroke-dashoffset":0}},"duration":{dur},"ease":"{ease}"}},{at:.3f});')
        return self

    def raw_js(self, code: str) -> "Scene":
        self.js.append(code)
        return self

    def build(self):
        js = "\n".join(self.js)
        if re.search(r"Math\.random|Date\.now|new Date", js):
            raise ValueError("bespoke scenes must be deterministic (no Math.random / Date)")
        return _svg(self.p, "".join(self.parts), "".join(self.defs)), "\n".join(self.css), js


def _natural(frm: dict) -> dict:
    """The resting value for each property animated in from `frm`."""
    rest = {"x": 0, "y": 0, "scale": 1, "scaleX": 1, "scaleY": 1, "rotation": 0}
    out = {}
    for k, v in frm.items():
        if k in rest:
            out[k] = rest[k]
        elif k in ("svgOrigin", "transformOrigin"):
            out[k] = v
    return out
