"""Bespoke animations for clip-art-13: Why Gothic Cathedrals Needed Flying Buttresses"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_RED, HEX_GREEN, HEX_BLUE = "#fbbf24", "#ef4444", "#34d399", "#38bdf8"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<polygon id="{s.id("rf")}" points="540,480 340,760 740,760" fill="rgba(251,191,36,0.22)" stroke="#fbbf24" stroke-width="8"/>')
    s.add('<rect x="360" y="760" width="360" height="460" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<circle id="{s.id("win")}" cx="540" cy="920" r="95" fill="rgba(56,189,248,0.35)" stroke="#38bdf8" stroke-width="8"/>')
    s.counter("ht", 540, 1300, 40, at=0.2, dur=1.2, suffix=" METERS", size=60, color=YEL)
    s.enter("rf", {"y": -30}, at=0.1, dur=0.4)
    s.loop("win", {"scale": 1.08, "svgOrigin": "540 920"}, 0.8, at=0.4)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="300" y="600" width="480" height="100" rx="12" fill="rgba(255,255,255,0.25)"/>')
    s.add(f'<line id="{s.id("wl")}" x1="340" y1="700" x2="340" y2="1180" stroke="{HEX_RED}" stroke-width="20" stroke-linecap="round"/>')
    s.add(f'<line id="{s.id("wr")}" x1="740" y1="700" x2="740" y2="1180" stroke="{HEX_RED}" stroke-width="20" stroke-linecap="round"/>')
    s.to("wl", {"rotation": 10, "svgOrigin": "340 1180"}, at=0.4, dur=1.0)
    s.to("wr", {"rotation": -10, "svgOrigin": "740 1180"}, at=0.4, dur=1.0)
    s.loop("wl", {"opacity": 0.55}, 0.5, at=1.5)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<path id="{s.id("ar")}" d="M300 940 Q540 540 780 940" fill="none" stroke="#fff" stroke-width="14"/>')
    s.arrow("al", 440, 740, 260, 740, RED, 12)
    s.arrow("ar2", 640, 740, 820, 740, RED, 12)
    s.text("qm", 540, 1120, "?", 120, YEL, 900)
    s.enter("ar", {"scaleY": 0.4, "transformOrigin": "50% 100%"}, at=0.1, dur=0.4)
    s.loop("al", {"x": -18}, 0.6, at=0.3)
    s.loop("ar2", {"x": 18}, 0.6, at=0.3)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("bx")}" x="380" y="640" width="320" height="540" fill="rgba(255,255,255,0.1)" stroke="#fff" stroke-width="6"/>')
    s.arrow("fl", 420, 760, 220, 760, RED, 14)
    s.arrow("fr", 660, 760, 860, 760, RED, 14)
    s.text("out", 540, 1280, "OUTWARD THRUST", 48, RED, 900)
    s.enter("bx", {"opacity": 0}, at=0.05, dur=0.35)
    s.loop("fl", {"x": -22}, 0.6, at=0.3)
    s.loop("fr", {"x": 22}, 0.6, at=0.3)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="380" y="640" width="320" height="540" fill="rgba(255,255,255,0.1)" stroke="#fff" stroke-width="6"/>')
    s.add(f'<path id="{s.id("bl")}" d="M380 740 Q230 820 200 1180" fill="none" stroke="{HEX_GREEN}" stroke-width="18" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/>')
    s.add(f'<path id="{s.id("br")}" d="M700 740 Q850 820 880 1180" fill="none" stroke="{HEX_GREEN}" stroke-width="18" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/>')
    s.text("fb", 540, 1290, "FLYING BUTTRESS", 48, GREEN, 900)
    s.draw("bl", 520, at=0.25, dur=0.9)
    s.draw("br", 520, at=0.25, dur=0.9)
    s.loop("fb", {"scale": 1.05, "svgOrigin": "540 1290"}, 0.7, at=1.2)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("rw")}" cx="540" cy="860" r="220" fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="12"/>')
    for k in range(6):
        ang = math.radians(k * 60)
        s.add(f'<line x1="540" y1="860" x2="{540 + 210 * math.cos(ang):.1f}" y2="{860 + 210 * math.sin(ang):.1f}" stroke="{HEX_YEL}" stroke-width="6"/>')
    s.text("gl", 540, 1200, "WALLS OF GLASS", 48, BLUE, 900)
    s.enter("rw", {"scale": 0.4, "svgOrigin": "540 860"}, at=0.1, dur=0.4)
    s.enter("gl", {"y": 20}, at=0.3, dur=0.4)
    s.to("rw", {"rotation": 60, "svgOrigin": "540 860"}, at=0.2, dur=d - 0.4, ease="none")
    return s.build()
