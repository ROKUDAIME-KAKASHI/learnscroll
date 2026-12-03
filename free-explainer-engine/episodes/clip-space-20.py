"""Bespoke animations for clip-space-20: How Solar Sails Surf Sunlight Without Fuel"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_GREEN = "#fbbf24", "#38bdf8", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<polygon id="{s.id("sail")}" points="540,620 740,860 540,1100 340,860" fill="rgba(251,191,36,0.22)" stroke="{HEX_YEL}" stroke-width="10"/>')
    s.arrow("r1", 160, 760, 400, 820, YEL, 10)
    s.arrow("r2", 160, 960, 400, 900, YEL, 10)
    s.text("zf", 540, 1250, "ZERO FUEL", 56, GREEN, 900)
    s.enter("sail", {"x": -40}, at=0.1, dur=0.5)
    s.loop("sail", {"x": 24}, 0.9, at=0.7)
    s.loop("r1", {"x": 30}, 0.6, at=0.2)
    s.loop("r2", {"x": 30}, 0.6, at=0.3)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("sun", "sun", 260, 640, 160, YEL)
    s.icon("person", "prs", 740, 1000, 180, WHITE)
    s.arrow("ray", 360, 720, 620, 900, YEL, 10)
    s.text("nf", 540, 1240, "0 N FELT", 52, BLUE, 900)
    s.enter("sun", {"scale": 0.4, "svgOrigin": "260 640"}, at=0.1, dur=0.4)
    s.enter("ray", {"scale": 0.2, "svgOrigin": "360 720"}, at=0.4, dur=0.5)
    s.loop("sun", {"rotation": 30, "svgOrigin": "260 640"}, 1.5, at=0.5)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("ph")}" cx="280" cy="860" r="36" fill="{HEX_YEL}" {s.glow}/>')
    s.text("mass", 280, 780, "0 KG", 44, YEL, 900)
    s.add('<line x1="720" y1="680" x2="720" y2="1040" stroke="#fff" stroke-width="14" stroke-linecap="round"/>')
    s.text("qm", 540, 1180, "HOW?", 96, BLUE, 900)
    s.enter("mass", {"y": -20}, at=0.1, dur=0.35)
    s.to("ph", {"x": 360}, at=0.2, dur=1.2, ease="power2.inOut")
    s.loop("qm", {"scale": 1.1, "svgOrigin": "540 1180"}, 0.6, at=0.6)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<line x1="700" y1="620" x2="700" y2="1120" stroke="#cbd5e1" stroke-width="18" stroke-linecap="round"/>')
    for k, y in enumerate((740, 870, 1000)):
        s.add(f'<circle id="{s.id(f"p{k}")}" cx="220" cy="{y}" r="22" fill="{HEX_YEL}"/>')
        s.to(f"p{k}", {"x": 450}, at=0.2 + k * 0.25, dur=0.7, ease="power2.in")
    s.text("mom", 540, 1240, "REAL MOMENTUM", 48, YEL, 900)
    s.loop("p1", {"x": 450}, 0.9, at=1.2)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<line x1="680" y1="620" x2="680" y2="1120" stroke="#fff" stroke-width="18" stroke-linecap="round"/>')
    s.add(f'<circle id="{s.id("ph")}" cx="240" cy="870" r="28" fill="{HEX_YEL}" {s.glow}/>')
    s.arrow("th", 720, 870, 920, 870, GREEN, 16)
    s.text("dbl", 540, 1240, "2X BOUNCE KICK", 52, GREEN, 900)
    s.to("ph", {"x": 410}, at=0.2, dur=0.6, ease="power2.in")
    s.to("ph", {"x": 0}, at=0.8, dur=0.7, ease="power2.out")
    s.enter("th", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.8, dur=0.4)
    s.loop("th", {"x": 18}, 0.5, at=1.3)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.counter("spd", 540, 740, 15000, at=0.2, dur=d * 0.7, suffix=" km/h", size=72, color=GREEN)
    s.add(f'<polygon id="{s.id("sail")}" points="540,900 660,1040 540,1180 420,1040" fill="rgba(52,211,153,0.25)" stroke="{HEX_GREEN}" stroke-width="8"/>')
    s.enter("sail", {"scale": 0.4, "svgOrigin": "540 1040"}, at=0.1, dur=0.35)
    s.to("sail", {"x": 140}, at=0.2, dur=d - 0.4, ease="power2.in")
    s.loop("sail", {"scale": 1.05, "svgOrigin": "540 1040"}, 0.7, at=1.0)
    return s.build()
