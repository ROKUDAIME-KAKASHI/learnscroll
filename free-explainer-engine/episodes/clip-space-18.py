"""Bespoke animations for clip-space-18: Why the Moon Always Shows One Face"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_YEL, HEX_GRAY, HEX_ORANGE = "#38bdf8", "#fbbf24", "#cbd5e1", "#f97316"


def scene_1(p, d, a, sc):
    """0-4s HOOK: Moon orbits Earth with glowing near-face marker locked toward Earth."""
    s = Scene(p, d, a)
    cx, cy, r = 540, 920, 290
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')
    s.icon("planet", "earth", cx, cy, 170, BLUE)
    # Moon group rotates around Earth center so its inner marker always points to Earth
    s.add(f'<g id="{s.id("orbit")}">'
          f'<circle cx="{cx + r}" cy="{cy}" r="58" fill="{HEX_GRAY}" stroke="#fff" stroke-width="5"/>'
          f'<circle cx="{cx + r - 38}" cy="{cy}" r="14" fill="{HEX_YEL}" {s.glow}/>'
          '</g>')
    s.counter("days", 540, 520, 27, at=0.2, dur=d * 0.7, suffix=" DAYS", size=72, color=YEL)

    s.enter("earth", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.4, ease="back.out(2)")
    s.to("orbit", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=d - 0.25, ease="none")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE: Person on Earth looks up at identical Moon craters across night ticks."""
    s = Scene(p, d, a)
    # Big Moon top
    s.add(f'<g id="{s.id("moon")}">'
          f'<circle cx="540" cy="700" r="190" fill="{HEX_GRAY}" stroke="#fff" stroke-width="6"/>'
          '<circle cx="480" cy="650" r="34" fill="rgba(15,23,42,0.25)"/>'
          '<circle cx="600" cy="730" r="48" fill="rgba(15,23,42,0.22)"/>'
          '<circle cx="510" cy="780" r="26" fill="rgba(15,23,42,0.25)"/>'
          '</g>')
    s.icon("person", "obs", 540, 1250, 160, WHITE)
    s.arrow("sight", 540, 1130, 540, 920, YEL, 8)
    s.text("same", 730, 1020, "SAME FACE", 44, YEL, 900)

    s.enter("moon", {"scale": 0.5, "svgOrigin": "540 700"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("obs", {"y": 40}, at=0.2, dur=0.4)
    s.enter("sight", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.5, dur=0.5)
    s.loop("moon", {"scale": 1.03, "svgOrigin": "540 700"}, 1.2, at=0.8)
    s.loop("same", {"opacity": 0.45}, 0.8, at=1.0)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY: Spin arrow vs orbit ring asking why both match."""
    s = Scene(p, d, a)
    cx, cy = 540, 880
    s.add(f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="260" fill="none" stroke="{HEX_BLUE}" stroke-width="10" stroke-dasharray="40 24"/>')
    s.add(f'<g id="{s.id("moon")}">'
          f'<circle cx="{cx}" cy="{cy}" r="110" fill="{HEX_GRAY}" stroke="#fff" stroke-width="6"/>'
          f'<line x1="{cx}" y1="{cy - 110}" x2="{cx}" y2="{cy + 110}" stroke="{HEX_YEL}" stroke-width="8"/>'
          '</g>')
    s.text("qm", 540, 520, "SPIN = ORBIT?", 60, YEL, 900)

    s.enter("qm", {"scale": 0.4, "svgOrigin": "540 520"}, at=0.2, dur=0.4, ease="back.out(3)")
    s.to("ring", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=d - 0.2, ease="none")
    s.to("moon", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=d - 0.2, ease="none")
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE: Fast-spinning young Moon slows as Earth pulls an oval tidal bulge."""
    s = Scene(p, d, a)
    s.icon("planet", "earth", 240, 900, 200, BLUE)
    s.add(f'<g id="{s.id("bulge")}">'
          f'<ellipse cx="700" cy="900" rx="165" ry="125" fill="{HEX_GRAY}" stroke="{HEX_YEL}" stroke-width="8"/>'
          '<line x1="535" y1="900" x2="865" y2="900" stroke="rgba(251,191,36,0.5)" stroke-width="6" stroke-dasharray="10 10"/>'
          '</g>')
    s.arrow("pull", 470, 900, 370, 900, YEL, 12)
    s.text("lbl", 700, 680, "TIDAL BULGE", 44, YEL, 900)

    s.enter("earth", {"scale": 0.5, "svgOrigin": "240 900"}, at=0.1, dur=0.4)
    # Fast initial spin that decelerates and locks
    s.to("bulge", {"rotation": 720, "svgOrigin": "700 900"}, at=0.2, dur=d * 0.65, ease="power3.out")
    s.enter("pull", {"x": 50}, at=0.8, dur=0.6)
    s.loop("pull", {"x": -18}, 0.7, at=1.5)
    s.enter("lbl", {"y": -20}, at=1.2, dur=0.4)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s REVEAL: Twin counters for Spin and Orbit converge onto 27.3 days."""
    s = Scene(p, d, a)
    s.text("s_lbl", 540, 620, "SPIN PERIOD", 40, BLUE, 800)
    s.counter("spin", 540, 720, 27.3, at=0.3, dur=d * 0.55, suffix=" d", size=88, color=BLUE, decimals=1, start=10.0)
    s.text("o_lbl", 540, 960, "ORBIT PERIOD", 40, YEL, 800)
    s.counter("orb", 540, 1060, 27.3, at=0.3, dur=d * 0.55, suffix=" d", size=88, color=YEL, decimals=1, start=27.3)
    s.text("locked", 540, 1260, "TIDALLY LOCKED", 52, GREEN, 900)
    s.set("locked", {"opacity": 0}, 0)

    t_lock = 0.3 + d * 0.55
    s.set("locked", {"opacity": 1}, t_lock)
    s.from_to("locked", {"scale": 0.4, "svgOrigin": "540 1260"}, {"scale": 1.0, "svgOrigin": "540 1260"},
              at=t_lock, dur=0.4, ease="back.out(3)")
    s.loop("locked", {"scale": 1.05, "svgOrigin": "540 1260"}, 0.5, at=t_lock + 0.45)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s APPLICATION: 4 orbital steps around Earth showing Moon bulge pointing inward."""
    s = Scene(p, d, a)
    cx, cy, r = 540, 900, 280
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="4"/>')
    s.icon("planet", "earth", cx, cy, 150, BLUE)
    for k, ang in enumerate((0, 90, 180, 270)):
        rad = math.radians(ang)
        mx, my = cx + r * math.cos(rad), cy + r * math.sin(rad)
        s.add(f'<g id="{s.id(f"m{k}")}" transform="rotate({ang},{mx:.1f},{my:.1f})">'
              f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="48" ry="34" fill="{HEX_GRAY}" stroke="#fff" stroke-width="4"/>'
              f'<circle cx="{mx - 30:.1f}" cy="{my:.1f}" r="10" fill="{HEX_YEL}"/>'
              '</g>')
        s.enter(f"m{k}", {"scale": 0.2, "svgOrigin": f"{mx:.1f} {my:.1f}"}, at=0.2 + k * 0.55, dur=0.4, ease="back.out(2)")
    s.loop("earth", {"scale": 1.04, "svgOrigin": f"{cx} {cy}"}, 1.1, at=0.4)
    return s.build()
