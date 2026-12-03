"""Bespoke animations for clip-tech-11: How Touchscreens Know Where Your Finger Is"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_RED, HEX_YEL, HEX_GREEN = "#38bdf8", "#ef4444", "#fbbf24", "#34d399"


def scene_1(p, d, a, sc):
    """0-4s HOOK: Phone glass lights up with 10 fingertip rings snapping to coordinates."""
    s = Scene(p, d, a)
    s.add('<rect x="260" y="490" width="560" height="880" rx="48" fill="rgba(15,23,42,0.85)" stroke="#fff" stroke-width="8"/>')
    pts = [(360, 620), (500, 580), (650, 610), (740, 720), (410, 790),
           (570, 840), (700, 930), (390, 1020), (540, 1120), (690, 1210)]
    for i, (px, py) in enumerate(pts):
        s.add(f'<circle id="{s.id(f"t{i}")}" cx="{px}" cy="{py}" r="36" fill="rgba(56,189,248,0.25)" stroke="{HEX_BLUE}" stroke-width="5"/>')
        s.enter(f"t{i}", {"scale": 0.1, "svgOrigin": f"{px} {py}"}, at=0.15 + i * 0.14, dur=0.35, ease="back.out(3)")
    s.counter("cnt", 540, 1440, 10, at=0.2, dur=1.6, suffix=" FINGERTIPS", size=52, color=YEL)
    s.loop("t4", {"scale": 1.25, "svgOrigin": "410 790"}, 0.5, at=1.8)
    s.loop("t8", {"scale": 1.25, "svgOrigin": "540 1120"}, 0.5, at=1.9)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE: Pencil tap gives red X; fingertip tap gives blue ripple."""
    s = Scene(p, d, a)
    s.add('<rect x="180" y="950" width="720" height="60" rx="16" fill="rgba(56,189,248,0.2)" stroke="#fff" stroke-width="6"/>')
    # Left: pencil / non-conductive
    s.add(f'<g id="{s.id("pen")}">'
          '<rect x="290" y="590" width="36" height="220" rx="8" fill="#fbbf24"/>'
          '<polygon points="290,810 326,810 308,860" fill="#e2e8f0"/>'
          '</g>')
    s.text("no", 308, 1140, "X NO RESPONSE", 40, RED, 900)
    s.set("no", {"opacity": 0}, 0)
    # Right: finger / conductive
    s.add(f'<g id="{s.id("fin")}">'
          '<rect x="720" y="610" width="72" height="230" rx="36" fill="#fed7aa" stroke="#fff" stroke-width="4"/>'
          '</g>')
    s.add(f'<circle id="{s.id("rip")}" cx="756" cy="950" r="40" fill="none" stroke="{HEX_BLUE}" stroke-width="8" opacity="0"/>')
    s.text("yes", 756, 1140, "DETECTED", 40, GREEN, 900)
    s.set("yes", {"opacity": 0}, 0)

    s.to("pen", {"y": 90}, at=0.3, dur=0.4, ease="power2.in")
    s.to("pen", {"y": 0}, at=0.7, dur=0.3)
    s.set("no", {"opacity": 1}, 0.7)
    s.to("fin", {"y": 110}, at=1.3, dur=0.45, ease="power2.in")
    s.from_to("rip", {"scale": 0.4, "opacity": 1, "svgOrigin": "756 950"}, {"scale": 2.6, "opacity": 0, "svgOrigin": "756 950"},
              at=1.75, dur=0.7, ease="power2.out")
    s.set("yes", {"opacity": 1}, 1.8)
    s.loop("rip", {"scale": 2.4, "opacity": 0, "svgOrigin": "756 950"}, 0.9, at=2.5)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY: Rigid glass slab with zero bend while electric arc shimmers below."""
    s = Scene(p, d, a)
    s.add('<rect x="140" y="760" width="800" height="90" rx="14" fill="rgba(226,232,240,0.22)" stroke="#fff" stroke-width="6"/>')
    s.text("rigid", 540, 680, "ZERO BEND", 56, WHITE, 900)
    s.add(f'<path id="{s.id("arc")}" d="M200 940 Q370 880 540 940 T880 940" fill="none" stroke="{HEX_BLUE}" stroke-width="8" '
          'stroke-dasharray="760" stroke-dashoffset="760"/>')
    s.text("qm", 540, 1160, "HOW?", 96, YEL, 900)

    s.enter("rigid", {"y": -20}, at=0.1, dur=0.4)
    s.draw("arc", 760, at=0.4, dur=1.2)
    s.loop("arc", {"opacity": 0.35}, 0.5, at=1.7)
    s.enter("qm", {"scale": 0.3, "svgOrigin": "540 1160"}, at=1.0, dur=0.5, ease="back.out(3)")
    s.loop("qm", {"scale": 1.08, "svgOrigin": "540 1160"}, 0.6, at=1.6)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE: Transparent diamond grid of rows and columns pulsing with cyan field lines."""
    s = Scene(p, d, a)
    for idx, y in enumerate((560, 720, 880, 1040, 1200)):
        s.add(f'<line id="{s.id(f"r{idx}")}" x1="200" y1="{y}" x2="880" y2="{y}" stroke="{HEX_BLUE}" stroke-width="6" opacity="0.7"/>')
        s.enter(f"r{idx}", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.2 + idx * 0.18, dur=0.45)
    for idx, x in enumerate((260, 400, 540, 680, 820)):
        s.add(f'<line id="{s.id(f"c{idx}")}" x1="{x}" y1="500" x2="{x}" y2="1260" stroke="{HEX_YEL}" stroke-width="6" opacity="0.7"/>')
        s.enter(f"c{idx}", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=1.1 + idx * 0.18, dur=0.45)
    s.add(f'<circle id="{s.id("node")}" cx="540" cy="880" r="24" fill="{HEX_GREEN}" {s.glow}/>')
    s.enter("node", {"scale": 0.1, "svgOrigin": "540 880"}, at=2.1, dur=0.4, ease="back.out(3)")
    s.loop("node", {"scale": 1.4, "svgOrigin": "540 880"}, 0.7, at=2.6)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s REVEAL: Finger approaches grid node, stealing charge and flashing yellow."""
    s = Scene(p, d, a)
    s.add(f'<line x1="200" y1="920" x2="880" y2="920" stroke="{HEX_BLUE}" stroke-width="8"/>')
    s.add(f'<line x1="540" y1="620" x2="540" y2="1240" stroke="{HEX_BLUE}" stroke-width="8"/>')
    s.add(f'<circle id="{s.id("node")}" cx="540" cy="920" r="34" fill="{HEX_BLUE}" {s.glow}/>')
    s.add(f'<g id="{s.id("fin")}">'
          '<rect x="495" y="480" width="90" height="260" rx="45" fill="#fed7aa" stroke="#fff" stroke-width="5"/>'
          '</g>')
    s.text("drop", 540, 1320, "VOLTAGE SHIFT", 52, YEL, 900)
    s.set("drop", {"opacity": 0}, 0)

    t_touch = d * 0.4
    s.to("fin", {"y": 170}, at=0.2, dur=t_touch, ease="power2.inOut")
    s.to("node", {"fill": HEX_YEL, "scale": 1.6, "svgOrigin": "540 920"}, at=t_touch + 0.15, dur=0.25)
    s.set("drop", {"opacity": 1}, t_touch + 0.2)
    s.loop("node", {"scale": 1.25, "svgOrigin": "540 920"}, 0.45, at=t_touch + 0.5)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s APPLICATION: Scanner beam sweeps grid at 120 Hz, locking onto (X, Y)."""
    s = Scene(p, d, a)
    s.add('<rect x="220" y="540" width="640" height="640" rx="24" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("scan")}" x="220" y="540" width="640" height="22" fill="{HEX_GREEN}" opacity="0.7"/>')
    s.icon("target", "tgt", 640, 820, 140, YEL)
    s.counter("hz", 540, 1300, 120, at=0.2, dur=1.2, suffix=" Hz", size=80, color=GREEN)

    s.loop("scan", {"y": 618}, 0.85, at=0.1)
    s.enter("tgt", {"scale": 0.2, "svgOrigin": "640 820"}, at=0.7, dur=0.4, ease="back.out(3)")
    s.loop("tgt", {"scale": 1.15, "svgOrigin": "640 820"}, 0.5, at=1.2)
    return s.build()
