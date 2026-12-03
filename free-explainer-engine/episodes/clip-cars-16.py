"""Bespoke animations for clip-cars-16: Why Seatbelts Lock When Yanked"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_GREEN, HEX_YEL, HEX_BLUE = "#ef4444", "#34d399", "#fbbf24", "#38bdf8"


def _ratchet_path(cx: float, cy: float, r: float, teeth: int = 12) -> str:
    pts = []
    for i in range(teeth):
        a0 = 2 * math.pi * i / teeth
        a1 = 2 * math.pi * (i + 0.55) / teeth
        a2 = 2 * math.pi * (i + 0.85) / teeth
        pts.append(f"{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f}")
        pts.append(f"{cx + (r + 24) * math.cos(a1):.1f},{cy + (r + 24) * math.sin(a1):.1f}")
        pts.append(f"{cx + r * math.cos(a2):.1f},{cy + r * math.sin(a2):.1f}")
    return "M" + " L".join(pts) + " Z"


def scene_1(p, d, a, sc):
    """0-4s HOOK: Seatbelt glides smoothly, then snaps taut and locks at 20 ms."""
    s = Scene(p, d, a)
    # Spool on left, anchor on right
    s.add('<circle cx="240" cy="860" r="110" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<g id="{s.id("spool")}"><circle cx="240" cy="860" r="46" fill="{HEX_BLUE}"/>'
          '<line x1="240" y1="770" x2="240" y2="950" stroke="#fff" stroke-width="6"/>'
          '<line x1="150" y1="860" x2="330" y2="860" stroke="#fff" stroke-width="6"/></g>')
    # Belt strap extending right
    s.add(f'<rect id="{s.id("belt")}" x="240" y="835" width="600" height="50" rx="12" style="fill:{HEX_BLUE}"/>')
    s.add(f'<rect id="{s.id("buckle")}" x="810" y="810" width="90" height="100" rx="16" fill="#e2e8f0"/>')
    # Lock flash ring and 20 ms badge
    s.add(f'<circle id="{s.id("ring")}" cx="240" cy="860" r="130" fill="none" stroke="{HEX_RED}" stroke-width="12" opacity="0"/>')
    s.counter("ms", 540, 620, 20, at=0.55 * d, dur=0.35, suffix=" ms", size=88, color=RED, start=0)
    s.text("lock", 540, 1120, "LOCKED", 64, RED, 900)
    s.set("lock", {"opacity": 0}, 0).set("ms", {"opacity": 0}, 0)

    # Smooth glide first
    s.from_to("belt", {"scaleX": 0.35, "transformOrigin": "0% 50%"}, {"scaleX": 0.9, "transformOrigin": "0% 50%"},
              at=0.1, dur=d * 0.45, ease="power1.out")
    s.from_to("buckle", {"x": -340}, {"x": -60}, at=0.1, dur=d * 0.45, ease="power1.out")
    s.to("spool", {"rotation": 220, "svgOrigin": "240 860"}, at=0.1, dur=d * 0.45, ease="power1.out")

    # Sudden lock at 0.55*d
    t_lock = d * 0.55
    s.to("belt", {"scaleX": 1.0, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=t_lock, dur=0.12, ease="power4.out")
    s.to("buckle", {"x": 0}, at=t_lock, dur=0.12, ease="power4.out")
    s.set("ms", {"opacity": 1}, t_lock).set("lock", {"opacity": 1}, t_lock + 0.1)
    s.from_to("ring", {"scale": 0.7, "opacity": 1, "svgOrigin": "240 860"}, {"scale": 1.7, "opacity": 0, "svgOrigin": "240 860"},
              at=t_lock, dur=0.5, ease="power2.out")
    s.loop("lock", {"scale": 1.06, "svgOrigin": "540 1120"}, 0.4, at=t_lock + 0.15)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE: Driver leans toward coffee cup while spool rotates slowly."""
    s = Scene(p, d, a)
    s.icon("person", "drv", 320, 960, 220, WHITE)
    s.icon("coffee", "cup", 780, 940, 140, YEL)
    # Diagonal shoulder belt
    s.add(f'<line id="{s.id("strap")}" x1="250" y1="810" x2="430" y2="1080" stroke="{HEX_GREEN}" stroke-width="24" stroke-linecap="round"/>')
    s.add(f'<circle cx="240" cy="790" r="55" fill="rgba(255,255,255,0.1)" stroke="{HEX_GREEN}" stroke-width="6"/>')
    s.icon("gear", "sp", 240, 790, 75, GREEN)
    s.text("ok", 540, 560, "NO RESISTANCE", 56, GREEN, 900)

    s.enter("drv", {"x": -40}, at=0.1, dur=0.4)
    s.enter("cup", {"scale": 0.4, "svgOrigin": "780 940"}, at=0.2, dur=0.4, ease="back.out(2)")
    s.enter("ok", {"y": -30}, at=0.3, dur=0.4)
    # Lean forward smoothly and back
    s.loop("drv", {"x": 85, "rotation": 10, "svgOrigin": "320 1060"}, cycle=1.6, at=0.6)
    s.loop("strap", {"x": 45}, cycle=1.6, at=0.6)
    s.to("sp", {"rotation": 180, "svgOrigin": "240 790"}, at=0.6, dur=d - 0.8, ease="none")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY: Gentle green pull vs sudden red impact wave + question mark."""
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="480" x2="540" y2="1360" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="12 12"/>')
    # Left: gentle pull
    s.text("gl", 270, 540, "GENTLE LEAN", 44, GREEN, 800)
    s.arrow("ga", 140, 820, 400, 820, GREEN, 14)
    s.icon("check", "chk", 270, 1020, 120, GREEN)
    # Right: crash impact
    s.text("cr", 810, 540, "SUDDEN CRASH", 44, RED, 800)
    s.arrow("ra", 680, 820, 940, 820, RED, 14)
    s.icon("warning", "wrn", 810, 1020, 120, RED)
    # Center question mark
    s.text("qm", 540, 1270, "?", 140, YEL, 900)

    s.enter("gl", {"y": -20}, at=0.1, dur=0.3)
    s.enter("ga", {"x": -80}, at=0.2, dur=0.7, ease="power1.out")
    s.enter("chk", {"scale": 0.2, "svgOrigin": "270 1020"}, at=0.5, dur=0.4, ease="back.out(2)")
    s.enter("cr", {"y": -20}, at=0.6, dur=0.3)
    s.enter("ra", {"x": -120}, at=0.8, dur=0.2, ease="power4.out")
    s.enter("wrn", {"scale": 0.2, "svgOrigin": "810 1020"}, at=0.9, dur=0.25, ease="back.out(3)")
    s.enter("qm", {"scale": 0.3, "svgOrigin": "540 1270"}, at=1.2, dur=0.5, ease="back.out(3)")
    s.loop("qm", {"scale": 1.12, "svgOrigin": "540 1270"}, 0.6, at=1.7)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE: Cutaway of ratchet wheel, spring spool, and weighted pendulum."""
    s = Scene(p, d, a)
    cx, cy = 540, 740
    # Housing
    s.add(f'<rect x="270" y="470" width="540" height="860" rx="48" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.35)" stroke-width="6"/>')
    # Ratchet wheel
    s.add(f'<path id="{s.id("ratchet")}" d="{_ratchet_path(cx, cy, 175, 14)}" fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="7"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="70" fill="#0f172a" stroke="#fff" stroke-width="6"/>')
    s.text("lbl1", 540, 520, "RATCHET WHEEL", 36, BLUE, 800)
    # Weighted pendulum below
    s.add(f'<g id="{s.id("pend")}">'
          '<line x1="540" y1="1010" x2="540" y2="1190" stroke="#e2e8f0" stroke-width="12" stroke-linecap="round"/>'
          f'<circle cx="540" cy="1210" r="52" fill="{HEX_YEL}" stroke="#fff" stroke-width="6"/>'
          '</g>')
    s.add('<circle cx="540" cy="1010" r="14" fill="#fff"/>')
    s.text("lbl2", 540, 1300, "INERTIA PENDULUM", 36, YEL, 800)

    s.enter("ratchet", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.2, dur=0.6, ease="back.out(2)")
    s.enter("lbl1", {"opacity": 0}, at=0.4, dur=0.4)
    s.enter("pend", {"y": 40}, at=0.8, dur=0.5)
    s.enter("lbl2", {"opacity": 0}, at=1.0, dur=0.4)
    s.to("ratchet", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.8, dur=d - 1.0, ease="none")
    s.loop("pend", {"rotation": 6, "svgOrigin": "540 1010"}, 0.9, at=1.2)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s REVEAL: Sudden stop swings pendulum forward, jamming metal pawl into teeth."""
    s = Scene(p, d, a)
    cx, cy = 540, 740
    s.add(f'<path id="{s.id("ratchet")}" d="{_ratchet_path(cx, cy, 175, 14)}" fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="7"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="65" fill="#0f172a" stroke="#fff" stroke-width="6"/>')
    # Metal pawl on pivot at (320, 950)
    s.add(f'<g id="{s.id("pawl")}">'
          f'<path d="M310 960 L440 870 L465 900 L330 990 Z" fill="{HEX_RED}" stroke="#fff" stroke-width="4"/>'
          '</g>')
    s.add('<circle cx="320" cy="975" r="14" fill="#fff"/>')
    # Pendulum
    s.add(f'<g id="{s.id("pend")}">'
          '<line x1="540" y1="1010" x2="540" y2="1190" stroke="#e2e8f0" stroke-width="12" stroke-linecap="round"/>'
          f'<circle cx="540" cy="1210" r="52" fill="{HEX_YEL}" stroke="#fff" stroke-width="6"/>'
          '</g>')
    s.add('<circle cx="540" cy="1010" r="14" fill="#fff"/>')
    s.text("jam", 540, 510, "PAWL JAMS TEETH", 48, RED, 900)
    s.set("jam", {"opacity": 0}, 0)

    # Spin then slam
    t_hit = d * 0.42
    s.to("ratchet", {"rotation": 140, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=t_hit, ease="none")
    s.to("pend", {"rotation": -32, "svgOrigin": "540 1010"}, at=t_hit - 0.15, dur=0.25, ease="power3.out")
    s.to("pawl", {"rotation": -28, "svgOrigin": "320 975"}, at=t_hit, dur=0.18, ease="power4.out")
    s.to("ratchet", {"stroke": HEX_RED, "fill": "rgba(239,68,68,0.28)"}, at=t_hit + 0.05, dur=0.2)
    s.set("jam", {"opacity": 1}, t_hit + 0.1)
    s.loop("jam", {"scale": 1.05, "svgOrigin": "540 510"}, 0.45, at=t_hit + 0.2)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s APPLICATION: Fast yank spins spool, flinging centrifugal clutch outward."""
    s = Scene(p, d, a)
    cx, cy = 540, 880
    # Outer fixed ring with teeth
    s.add(f'<circle cx="{cx}" cy="{cy}" r="260" fill="none" stroke="rgba(255,255,255,0.4)" stroke-width="14" stroke-dasharray="28 18"/>')
    # Inner spinning spool + centrifugal arm
    s.add(f'<g id="{s.id("rotor")}">'
          f'<circle cx="{cx}" cy="{cy}" r="140" fill="rgba(251,191,36,0.18)" stroke="{HEX_YEL}" stroke-width="8"/>'
          f'<rect id="{s.id("arm")}" x="{cx - 18}" y="{cy - 120}" width="36" height="110" rx="10" fill="{HEX_RED}"/>'
          '</g>')
    s.text("yank", 540, 540, "FAST YANK LOCKS", 52, YEL, 900)

    s.enter("yank", {"y": -20}, at=0.1, dur=0.35)
    t_snap = d * 0.45
    s.to("rotor", {"rotation": 340, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=t_snap, ease="power2.in")
    # Centrifugal arm flings outward to catch outer ring
    s.to("arm", {"y": -115, "fill": HEX_GREEN}, at=t_snap, dur=0.2, ease="back.out(3)")
    s.loop("rotor", {"rotation": "+=6", "svgOrigin": f"{cx} {cy}"}, 0.25, at=t_snap + 0.25)
    return s.build()
