"""Bespoke animations for clip-custom-smx8z3wd9: Flask vs Django

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

PY_BLUE = "#3776ab"
PY_YEL = "#ffd43b"
FLASK_CYAN = "#38bdf8"
DJANGO_GREEN = "#10b981"
HEX_RED = "#ef4444"
HEX_SLATE = "#1e293b"


def _gear_svg(cx: float, cy: float, r_outer: float, r_inner: float, teeth: int, fill: str, stroke: str = "#fff") -> str:
    """Build a crisp SVG gear path centered at (cx, cy)."""
    pts = []
    step = 2 * math.pi / (teeth * 2)
    for i in range(teeth * 2):
        ang = i * step
        r = r_outer if i % 2 == 0 else r_inner
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    poly = " ".join(pts)
    hole_r = r_inner * 0.42
    return (
        f'<polygon points="{poly}" fill="{fill}" stroke="{stroke}" stroke-width="4" stroke-linejoin="round"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{hole_r:.1f}" fill="#0f172a" stroke="{stroke}" stroke-width="4"/>'
    )


def _db_cylinder(cx: float, cy: float, w: float, h: float, fill: str, stroke: str = "#fff") -> str:
    """Build a database cylinder SVG centered at (cx, cy)."""
    x = cx - w / 2
    y = cy - h / 2
    rx = w / 2
    ry = 18
    return (
        f'<path d="M{x:.1f} {y + ry:.1f} v{h - 2 * ry:.1f} a{rx:.1f} {ry:.1f} 0 0 0 {w:.1f} 0 v-{h - 2 * ry:.1f} z" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
        f'<ellipse cx="{cx:.1f}" cy="{y + ry:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Flask and Django share Python—yet one ships zero database tools.
    Direction: Two Python-colored gears spin side by side, then a database cylinder drops out of Flask's side leaving an empty slot (`0` built-in ORM).
    """
    s = Scene(p, d, a)
    # Labels
    s.text("lbl-fl", 300, 520, "Flask", 54, BLUE, 900)
    s.text("lbl-dj", 780, 520, "Django", 54, GREEN, 900)
    s.enter("lbl-fl", {"y": -30}, at=0.05, dur=0.35)
    s.enter("lbl-dj", {"y": -30}, at=0.05, dur=0.35)

    # Two Python-colored gears side by side
    s.group("gear-fl", _gear_svg(300, 740, 125, 98, 10, PY_BLUE, PY_YEL))
    s.group("gear-dj", _gear_svg(780, 740, 125, 98, 10, PY_YEL, PY_BLUE))
    s.enter("gear-fl", {"scale": 0.4, "svgOrigin": "300 740"}, at=0.1, dur=0.45, ease="back.out(1.8)")
    s.enter("gear-dj", {"scale": 0.4, "svgOrigin": "780 740"}, at=0.1, dur=0.45, ease="back.out(1.8)")

    # Continuous spin
    s.to("gear-fl", {"rotation": 360, "svgOrigin": "300 740"}, at=0.2, dur=max(1.5, d - 0.2), ease="none")
    s.to("gear-dj", {"rotation": -360, "svgOrigin": "780 740"}, at=0.2, dur=max(1.5, d - 0.2), ease="none")

    # Empty slot under Flask + locked DB slot under Django
    s.add(f'<rect id="{s.id("slot-fl")}" x="200" y="960" width="200" height="170" rx="20" '
          f'fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.45)" stroke-width="5" stroke-dasharray="14 10"/>')
    s.add(f'<rect id="{s.id("slot-dj")}" x="680" y="960" width="200" height="170" rx="20" '
          f'fill="rgba(16,185,129,0.14)" stroke="{DJANGO_GREEN}" stroke-width="5"/>')

    # Database cylinders
    s.group("db-fl", _db_cylinder(300, 1045, 104, 120, PY_BLUE, "#e2e8f0"))
    s.group("db-dj", _db_cylinder(780, 1045, 104, 120, DJANGO_GREEN, "#e2e8f0"))
    s.enter("db-fl", {"scale": 0.6, "svgOrigin": "300 1045"}, at=0.25, dur=0.35)
    s.enter("db-dj", {"scale": 0.6, "svgOrigin": "780 1045"}, at=0.25, dur=0.35)

    # Database drops out of Flask's side, leaving 0 built-in ORM
    drop_t = d * 0.48
    s.to("db-fl", {"y": 360, "rotation": -25, "opacity": 0, "svgOrigin": "300 1045"}, at=drop_t, dur=0.75, ease="power2.in")
    s.text("zero-orm", 300, 1060, "0 ORM", 38, RED, 900)
    s.set("zero-orm", {"opacity": 0}, 0)
    s.enter("zero-orm", {"scale": 0.4, "svgOrigin": "300 1065"}, at=drop_t + 0.35, dur=0.4, ease="back.out(2.2)")
    s.loop("db-dj", {"y": -8}, cycle=0.7, at=0.7)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: When you build a web app, choosing the wrong one slows you down.
    Direction: A browser window splits into two tracks—one stalls on mismatched gears while the other snaps smoothly into place.
    """
    s = Scene(p, d, a)
    # Browser window frame
    s.add(f'<g id="{s.id("win")}">'
          f'<rect x="100" y="480" width="880" height="860" rx="28" fill="rgba(15,23,42,0.88)" stroke="rgba(255,255,255,0.75)" stroke-width="6"/>'
          f'<rect x="100" y="480" width="880" height="68" rx="28" fill="rgba(255,255,255,0.1)"/>'
          f'<circle cx="152" cy="514" r="11" fill="#ef4444"/><circle cx="188" cy="514" r="11" fill="#f59e0b"/><circle cx="224" cy="514" r="11" fill="#10b981"/>'
          f'<line x1="540" y1="548" x2="540" y2="1340" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 10"/>'
          f'</g>')
    s.enter("win", {"y": 40, "scale": 0.94, "svgOrigin": "540 910"}, at=0.05, dur=0.45)

    # Left track: mismatched gears stalling
    s.text("trk-l", 320, 620, "Wrong Fit", 42, RED, 800)
    s.enter("trk-l", {"opacity": 0}, at=0.25, dur=0.3)
    s.group("mgear1", _gear_svg(265, 810, 86, 66, 9, HEX_RED, "#fca5a5"))
    s.group("mgear2", _gear_svg(395, 845, 68, 52, 7, "#f97316", "#fed7aa"))
    s.enter("mgear1", {"scale": 0.4, "svgOrigin": "265 810"}, at=0.3, dur=0.4)
    s.enter("mgear2", {"scale": 0.4, "svgOrigin": "395 845"}, at=0.35, dur=0.4)
    # Jitter/stall motion
    s.loop("mgear1", {"rotation": 18, "svgOrigin": "265 810"}, cycle=0.22, at=0.8)
    s.loop("mgear2", {"rotation": -14, "svgOrigin": "395 845"}, cycle=0.22, at=0.8)

    # Left stalled progress bar
    s.add('<rect x="160" y="1060" width="320" height="34" rx="17" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("bar-l")}" x="160" y="1060" width="320" height="34" rx="17" fill="{HEX_RED}"/>')
    s.set("bar-l", {"scaleX": 0.05, "transformOrigin": "0% 50%"}, 0)
    s.to("bar-l", {"scaleX": 0.34, "transformOrigin": "0% 50%"}, at=0.6, dur=1.2, ease="power2.out")
    s.loop("bar-l", {"opacity": 0.45}, cycle=0.4, at=1.9)
    s.text("stall-lbl", 320, 1155, "Stalled", 36, ORANGE, 800)
    s.enter("stall-lbl", {"opacity": 0}, at=1.7, dur=0.3)

    # Right track: smooth snap into place
    s.text("trk-r", 760, 620, "Right Fit", 42, GREEN, 800)
    s.enter("trk-r", {"opacity": 0}, at=0.25, dur=0.3)
    s.add(f'<rect id="{s.id("slot-r")}" x="660" y="750" width="200" height="140" rx="20" '
          f'fill="rgba(16,185,129,0.12)" stroke="{DJANGO_GREEN}" stroke-width="5" stroke-dasharray="12 10"/>')
    s.add(f'<rect id="{s.id("blk-r")}" x="676" y="766" width="168" height="108" rx="16" fill="{DJANGO_GREEN}" stroke="#fff" stroke-width="4"/>')
    s.enter("blk-r", {"x": 140, "y": -120, "opacity": 0}, at=0.75, dur=0.65, ease="back.out(1.7)")

    # Right progress bar races to 100%
    s.add('<rect x="600" y="1060" width="320" height="34" rx="17" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("bar-r")}" x="600" y="1060" width="320" height="34" rx="17" fill="{DJANGO_GREEN}"/>')
    s.set("bar-r", {"scaleX": 0.05, "transformOrigin": "0% 50%"}, 0)
    s.to("bar-r", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=1.2, dur=max(1.2, d * 0.45), ease="power2.out")
    s.text("ship-lbl", 760, 1155, "Ready", 36, GREEN, 800)
    s.enter("ship-lbl", {"scale": 0.5, "svgOrigin": "760 1155"}, at=d * 0.55, dur=0.35, ease="back.out(2)")
    s.loop("blk-r", {"scale": 1.04, "svgOrigin": "760 820"}, cycle=0.8, at=1.6)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if both build real web apps, why pick one over the other?
    Direction: A glowing balance scale weighs a heavy Django crate against a sleek Flask capsule.
    """
    s = Scene(p, d, a)
    # Central glowing pillar & base
    s.add(f'<g id="{s.id("stand")}">'
          f'<rect x="360" y="1280" width="360" height="36" rx="18" fill="rgba(255,255,255,0.22)" stroke="#fff" stroke-width="4"/>'
          f'<rect x="524" y="720" width="32" height="560" rx="12" fill="rgba(255,255,255,0.2)" stroke="#fff" stroke-width="4"/>'
          f'<circle cx="540" cy="720" r="28" fill="{PY_YEL}" stroke="#fff" stroke-width="5" {s.glow}/>'
          f'</g>')
    s.enter("stand", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.05, dur=0.5)

    # Balance beam + hanging pans + crate (left) + capsule (right)
    beam_inner = (
        f'<line x1="220" y1="720" x2="860" y2="720" stroke="#e2e8f0" stroke-width="14" stroke-linecap="round"/>'
        # Left chains + pan + heavy Django crate
        f'<line x1="220" y1="720" x2="170" y2="900" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'<line x1="220" y1="720" x2="270" y2="900" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'<path d="M130 900 Q220 935 310 900" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="140" y="775" width="160" height="125" rx="14" fill="{DJANGO_GREEN}" stroke="#fff" stroke-width="5"/>'
        f'<line x1="140" y1="818" x2="300" y2="818" stroke="rgba(255,255,255,0.45)" stroke-width="4"/>'
        f'<line x1="140" y1="858" x2="300" y2="858" stroke="rgba(255,255,255,0.45)" stroke-width="4"/>'
        # Right chains + pan + sleek Flask capsule
        f'<line x1="860" y1="720" x2="810" y2="900" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'<line x1="860" y1="720" x2="910" y2="900" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'<path d="M770 900 Q860 935 950 900" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="795" y="810" width="130" height="72" rx="36" fill="{FLASK_CYAN}" stroke="#fff" stroke-width="5" {s.glow}/>'
    )
    s.group("beam", beam_inner)
    s.enter("beam", {"opacity": 0, "scale": 0.85, "svgOrigin": "540 720"}, at=0.35, dur=0.5)

    # Heavy Django crate tips the scale down-left
    s.to("beam", {"rotation": -11, "svgOrigin": "540 720"}, at=0.85, dur=0.9, ease="back.out(1.4)")
    s.loop("beam", {"rotation": -7, "svgOrigin": "540 720"}, cycle=1.1, at=1.8)

    s.text("dj-tag", 220, 1080, "Django", 48, GREEN, 900)
    s.text("fl-tag", 860, 1080, "Flask", 48, BLUE, 900)
    s.enter("dj-tag", {"y": 20}, at=0.9, dur=0.4)
    s.enter("fl-tag", {"y": 20}, at=1.0, dur=0.4)

    s.text("qmark", 540, 560, "Why Choose?", 58, YEL, 900)
    s.enter("qmark", {"scale": 0.4, "svgOrigin": "540 560"}, at=1.3, dur=0.45, ease="back.out(2)")
    s.loop("qmark", {"y": -10}, cycle=0.9, at=1.9)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Django, released in 2005, is batteries-included. It ships with login, an admin panel, and a database ORM. Flask, from 2010, stays minimal: just routing and templates.
    Direction: Django's crate (`2005`) unfolds into three locked modules—login, admin, and ORM—while Flask's capsule (`2010`) reveals just a router and template engine.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 10"/>')

    # Left: Django 2005
    s.text("dj-yr", 280, 510, "Django 2005", 46, GREEN, 900)
    s.enter("dj-yr", {"y": -25}, at=0.1, dur=0.4)
    s.add(f'<rect id="{s.id("dj-crate")}" x="130" y="560" width="300" height="120" rx="20" fill="{DJANGO_GREEN}" stroke="#fff" stroke-width="5"/>')
    s.text("dj-bat", 280, 635, "Batteries Included", 30, WHITE, 800)
    s.enter("dj-crate", {"scale": 0.7, "svgOrigin": "280 620"}, at=0.2, dur=0.45)
    s.enter("dj-bat", {"opacity": 0}, at=0.35, dur=0.35)

    dj_mods = [
        ("mod-login", 730, "Login", "lock", d * 0.22),
        ("mod-admin", 920, "Admin Panel", "layers", d * 0.36),
        ("mod-orm", 1110, "DB ORM", "server", d * 0.50),
    ]
    for key, yy, label, ic, t_at in dj_mods:
        s.add(f'<rect id="{s.id(key)}" x="115" y="{yy}" width="330" height="135" rx="22" '
              f'fill="rgba(16,185,129,0.18)" stroke="{DJANGO_GREEN}" stroke-width="5"/>')
        s.icon(ic, key + "-ic", 162, yy + 68, 56, GREEN)
        s.text(key + "-tx", 328, yy + 78, label, 32, WHITE, 800)
        s.enter(key, {"y": -60, "scaleY": 0.3, "transformOrigin": "50% 0%"}, at=t_at, dur=0.45, ease="back.out(1.4)")
        s.enter(key + "-ic", {"scale": 0.2, "svgOrigin": f"162 {yy + 68}"}, at=t_at + 0.1, dur=0.35)
        s.enter(key + "-tx", {"x": -20}, at=t_at + 0.12, dur=0.35)

    # Right: Flask 2010
    t_fl = d * 0.58
    s.text("fl-yr", 800, 510, "Flask 2010", 46, BLUE, 900)
    s.enter("fl-yr", {"y": -25}, at=t_fl, dur=0.4)
    s.add(f'<rect id="{s.id("fl-cap")}" x="665" y="560" width="270" height="100" rx="50" fill="{FLASK_CYAN}" stroke="#fff" stroke-width="5" {s.glow}/>')
    s.text("fl-min", 800, 622, "Minimal Core", 30, "#0f172a", 900)
    s.enter("fl-cap", {"scale": 0.7, "svgOrigin": "800 610"}, at=t_fl + 0.1, dur=0.45)
    s.enter("fl-min", {"opacity": 0}, at=t_fl + 0.2, dur=0.3)

    fl_mods = [
        ("mod-route", 740, "Routing", "compass", t_fl + 0.5),
        ("mod-tmpl", 930, "Templates", "code", t_fl + 1.0),
    ]
    for key, yy, label, ic, t_at in fl_mods:
        s.add(f'<rect id="{s.id(key)}" x="635" y="{yy}" width="330" height="135" rx="22" '
              f'fill="rgba(56,189,248,0.16)" stroke="{FLASK_CYAN}" stroke-width="5"/>')
        s.icon(ic, key + "-ic", 695, yy + 68, 64, BLUE)
        s.text(key + "-tx", 840, yy + 80, label, 36, WHITE, 800)
        s.enter(key, {"y": -50, "scaleY": 0.3, "transformOrigin": "50% 0%"}, at=t_at, dur=0.45, ease="back.out(1.4)")
        s.enter(key + "-ic", {"scale": 0.2, "svgOrigin": f"695 {yy + 68}"}, at=t_at + 0.1, dur=0.35)
        s.enter(key + "-tx", {"x": 20}, at=t_at + 0.12, dur=0.35)

    # Empty dashed slot showing nothing else forced
    s.add(f'<rect id="{s.id("fl-empty")}" x="635" y="1110" width="330" height="135" rx="22" '
          f'fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.28)" stroke-width="4" stroke-dasharray="14 10"/>')
    s.enter("fl-empty", {"opacity": 0}, at=t_fl + 1.4, dur=0.4)
    s.loop("fl-cap", {"scale": 1.04, "svgOrigin": "800 610"}, cycle=0.9, at=t_fl + 1.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: Flask isn't weaker. Its clean core lets you pick every tool yourself.
    Direction: Flask's small core pulses and snaps onto three interchangeable plug-in modules sliding in on demand.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 880
    # Connector tracks from core to 3 plug-in spots
    spots = [
        ("p1", 250, 620, "Auth", "lock", d * 0.26, -180, -80),
        ("p2", 830, 620, "Database", "server", d * 0.45, 180, -80),
        ("p3", 540, 1250, "Cache", "zap", d * 0.64, 0, 180),
    ]
    for key, px, py, lbl, ic, t_at, dx, dy in spots:
        s.add(f'<line id="{s.id(key + "-ln")}" x1="{cx}" y1="{cy}" x2="{px}" y2="{py}" '
              f'stroke="{FLASK_CYAN}" stroke-width="8" stroke-dasharray="16 12" opacity="0.6"/>')
        s.enter(key + "-ln", {"opacity": 0}, at=t_at - 0.1, dur=0.3)

    # Flask's pulsing clean core
    s.add(f'<circle id="{s.id("core-ring")}" cx="{cx}" cy="{cy}" r="148" fill="none" stroke="{FLASK_CYAN}" stroke-width="5" opacity="0.45"/>')
    s.add(f'<circle id="{s.id("core")}" cx="{cx}" cy="{cy}" r="118" fill="{FLASK_CYAN}" stroke="#fff" stroke-width="6" {s.glow}/>')
    s.text("core-tx", cx, cy + 16, "Flask Core", 38, "#0f172a", 900)
    s.enter("core", {"scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5, ease="back.out(1.8)")
    s.enter("core-ring", {"scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=0.5)
    s.enter("core-tx", {"opacity": 0}, at=0.25, dur=0.3)
    s.loop("core-ring", {"scale": 1.18, "opacity": 0.15, "svgOrigin": f"{cx} {cy}"}, cycle=0.9, at=0.7)

    # Three interchangeable plug-in modules sliding in on demand
    for key, px, py, lbl, ic, t_at, dx, dy in spots:
        s.add(f'<rect id="{s.id(key)}" x="{px - 140}" y="{py - 64}" width="280" height="128" rx="26" '
              f'fill="rgba(15,23,42,0.94)" stroke="{PY_YEL}" stroke-width="6"/>')
        s.icon(ic, key + "-ic", px - 78, py, 52, YEL)
        s.text(key + "-tx", px + 34, py + 12, lbl, 34, WHITE, 800)
        s.enter(key, {"x": dx, "y": dy, "opacity": 0}, at=t_at, dur=0.55, ease="back.out(1.6)")
        s.enter(key + "-ic", {"x": dx, "y": dy, "opacity": 0}, at=t_at, dur=0.55, ease="back.out(1.6)")
        s.enter(key + "-tx", {"x": dx, "y": dy, "opacity": 0}, at=t_at, dur=0.55, ease="back.out(1.6)")
        s.loop(key, {"y": -8}, cycle=1.0, at=t_at + 0.7)
        s.loop(key + "-ic", {"y": -8}, cycle=1.0, at=t_at + 0.7)
        s.loop(key + "-tx", {"y": -8}, cycle=1.0, at=t_at + 0.7)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Use Django for full sites with accounts. Use Flask for lean APIs and microservices.
    Direction: A multi-page web portal lights up under Django on the left while a fast API data stream rockets through Flask on the right.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 10"/>')

    # Left: Django multi-page web portal
    s.text("dj-h", 300, 505, "Django Portal", 44, GREEN, 900)
    s.enter("dj-h", {"y": -20}, at=0.05, dur=0.35)
    s.add(f'<rect id="{s.id("portal")}" x="85" y="555" width="415" height="720" rx="26" '
          f'fill="rgba(16,185,129,0.08)" stroke="{DJANGO_GREEN}" stroke-width="5"/>')
    s.enter("portal", {"scale": 0.9, "svgOrigin": "292 915"}, at=0.15, dur=0.45)

    # Portal blocks lighting up sequentially (nav, user account, dashboard cards)
    blocks = [
        ("nav", 110, 580, 365, 64, "rgba(16,185,129,0.5)", 0.35),
        ("acct", 110, 670, 165, 180, "rgba(16,185,129,0.35)", 0.55),
        ("feed", 295, 670, 180, 180, "rgba(16,185,129,0.35)", 0.75),
        ("adm", 110, 875, 365, 365, "rgba(16,185,129,0.25)", 0.95),
    ]
    for key, bx, by, bw, bh, col, t_at in blocks:
        s.add(f'<rect id="{s.id(key)}" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="{col}" stroke="{DJANGO_GREEN}" stroke-width="3"/>')
        s.enter(key, {"opacity": 0, "scale": 0.9, "svgOrigin": f"{bx + bw / 2} {by + bh / 2}"}, at=t_at, dur=0.35)
    s.icon("person", "usr", 192, 760, 86, WHITE)
    s.enter("usr", {"scale": 0.3, "svgOrigin": "192 760"}, at=0.65, dur=0.35, ease="back.out(2)")
    s.loop("acct", {"opacity": 0.6}, cycle=0.8, at=1.2)

    # Right: Flask fast API data stream
    t_fl = d * 0.45
    s.text("fl-h", 785, 505, "Flask API", 44, BLUE, 900)
    s.enter("fl-h", {"y": -20}, at=t_fl, dur=0.35)
    s.add(f'<rect id="{s.id("api-node")}" x="680" y="790" width="210" height="210" rx="44" '
          f'fill="rgba(56,189,248,0.18)" stroke="{FLASK_CYAN}" stroke-width="6" {s.glow}/>')
    s.text("api-tx", 785, 910, "{ API }", 44, WHITE, 900)
    s.enter("api-node", {"scale": 0.4, "svgOrigin": "785 895"}, at=t_fl + 0.1, dur=0.45, ease="back.out(1.7)")
    s.enter("api-tx", {"opacity": 0}, at=t_fl + 0.2, dur=0.3)

    # Fast data packets rocketing through the API node
    for k, py in enumerate((680, 895, 1110)):
        s.add(f'<line id="{s.id(f"pipe-{k}")}" x1="585" y1="{py}" x2="985" y2="{py}" stroke="rgba(56,189,248,0.28)" stroke-width="6" stroke-dasharray="10 10"/>')
        s.enter(f"pipe-{k}", {"opacity": 0}, at=t_fl + 0.15, dur=0.3)
        s.add(f'<rect id="{s.id(f"pkt-{k}")}" x="580" y="{py - 16}" width="64" height="32" rx="16" fill="{PY_YEL}" {s.glow}/>')
        s.set(f"pkt-{k}", {"opacity": 0}, 0)
        s.to(f"pkt-{k}", {"opacity": 1}, at=t_fl + 0.25 + k * 0.15, dur=0.1)
        s.loop(f"pkt-{k}", {"x": 340}, cycle=0.55 + k * 0.08, at=t_fl + 0.3 + k * 0.15, ease="power1.inOut")

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Django gives you the whole toolbox; Flask gives you one sharp wrench.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Visual metaphor: Toolbox (Django) vs Sharp Wrench (Flask) + Next-episode teaser card
    s.add(f'<g id="{s.id("toolbox")}">'
          f'<rect x="190" y="610" width="240" height="170" rx="22" fill="{DJANGO_GREEN}" stroke="#fff" stroke-width="5"/>'
          f'<path d="M260 610 v-36 h100 v36" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
          f'<rect x="190" y="670" width="240" height="16" fill="rgba(255,255,255,0.4)"/>'
          f'</g>')
    s.text("tb-lbl", 310, 845, "Toolbox", 38, GREEN, 800)
    s.enter("toolbox", {"y": 30, "scale": 0.7, "svgOrigin": "310 695"}, at=0.1, dur=0.45, ease="back.out(1.6)")
    s.enter("tb-lbl", {"opacity": 0}, at=0.25, dur=0.3)

    # Crisp SVG wrench for Flask
    s.add(f'<g id="{s.id("wrench")}">'
          f'<path d="M720 755 L805 670 A42 42 0 1 1 835 700 L750 785 A22 22 0 1 1 720 755 Z" '
          f'fill="{FLASK_CYAN}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
          f'<circle cx="818" cy="656" r="18" fill="#0f172a"/>'
          f'</g>')
    s.text("wr-lbl", 770, 845, "Sharp Wrench", 38, BLUE, 800)
    s.enter("wrench", {"scale": 0.4, "rotation": -45, "svgOrigin": "770 695"}, at=0.35, dur=0.5, ease="back.out(1.8)")
    s.enter("wr-lbl", {"opacity": 0}, at=0.45, dur=0.3)
    s.loop("wrench", {"rotation": 14, "svgOrigin": "770 695"}, cycle=1.1, at=0.9)

    # Next-episode card
    s.add(f'<g id="{s.id("next-card")}">'
          f'<rect x="140" y="990" width="800" height="230" rx="30" fill="rgba(15,23,42,0.9)" stroke="{FLASK_CYAN}" stroke-width="5" {s.glow}/>'
          f'</g>')
    s.text("nxt-tag", 540, 1065, "NEXT EPISODE", 30, YEL, 900)
    s.text("nxt-title", 540, 1145, "REST vs GraphQL", 52, WHITE, 900)
    s.enter("next-card", {"y": 60, "scale": 0.9, "svgOrigin": "540 1105"}, at=0.7, dur=0.5, ease="power3.out")
    s.enter("nxt-tag", {"opacity": 0}, at=0.9, dur=0.3)
    s.enter("nxt-title", {"y": 20}, at=1.0, dur=0.4)
    s.loop("next-card", {"y": -8}, cycle=1.2, at=1.5)
    return s.build()
