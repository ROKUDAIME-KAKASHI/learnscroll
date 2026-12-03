"""Bespoke animations for clip-space-19: Why Jupiter Protects Earth From Asteroids"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_ORANGE, HEX_RED, HEX_GREEN = "#38bdf8", "#f97316", "#ef4444", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("planet", "earth", 240, 1100, 130, BLUE)
    s.add(f'<circle id="{s.id("jup")}" cx="620" cy="860" r="150" fill="rgba(249,115,22,0.28)" stroke="{HEX_ORANGE}" stroke-width="10"/>')
    s.add(f'<path id="{s.id("path")}" d="M900 540 Q640 720 420 520" fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-dasharray="700" stroke-dashoffset="700"/>')
    s.text("sh", 540, 1300, "GRAVITY SHIELD", 52, ORANGE, 900)
    s.enter("jup", {"scale": 0.4, "svgOrigin": "620 860"}, at=0.1, dur=0.4)
    s.draw("path", 700, at=0.35, dur=1.2)
    s.enter("sh", {"y": 20}, at=1.1, dur=0.4)
    s.loop("jup", {"scale": 1.04, "svgOrigin": "620 860"}, 0.8, at=1.5)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("planet", "earth", 540, 900, 200, BLUE)
    s.counter("spd", 540, 560, 70, at=0.2, dur=1.2, suffix=" km/s", size=64, color=RED)
    for k, (x, y) in enumerate(((200, 660), (880, 720), (240, 1180), (840, 1140))):
        s.add(f'<circle id="{s.id(f"a{k}")}" cx="{x}" cy="{y}" r="16" fill="{HEX_RED}"/>')
        s.loop(f"a{k}", {"x": 40 if x < 540 else -40, "y": 25}, 0.8, at=0.2 + k * 0.15)
    s.loop("earth", {"rotation": 25, "svgOrigin": "540 900"}, 1.5, at=0.3)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("jup")}" cx="540" cy="860" r="140" fill="rgba(249,115,22,0.22)" stroke="{HEX_ORANGE}" stroke-width="8"/>')
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="860" r="240" fill="none" stroke="{HEX_BLUE}" stroke-width="6" stroke-dasharray="20 14"/>')
    s.text("qm", 540, 1220, "HOW?", 96, YEL, 900)
    s.enter("jup", {"scale": 0.3, "svgOrigin": "540 860"}, at=0.05, dur=0.4)
    s.to("ring", {"rotation": 360, "svgOrigin": "540 860"}, at=0.1, dur=d - 0.2, ease="none")
    s.loop("qm", {"scale": 1.1, "svgOrigin": "540 1220"}, 0.6, at=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("jup")}" cx="360" cy="860" r="180" fill="rgba(249,115,22,0.28)" stroke="{HEX_ORANGE}" stroke-width="10"/>')
    s.add(f'<circle id="{s.id("ear")}" cx="820" cy="960" r="34" fill="{HEX_BLUE}"/>')
    s.counter("mass", 540, 560, 318, at=0.2, dur=1.6, suffix="X EARTH MASS", size=58, color=ORANGE)
    s.enter("jup", {"scale": 0.3, "svgOrigin": "360 860"}, at=0.15, dur=0.5, ease="back.out(2)")
    s.enter("ear", {"scale": 0.2, "svgOrigin": "820 960"}, at=0.6, dur=0.4)
    s.loop("jup", {"scale": 1.04, "svgOrigin": "360 860"}, 0.9, at=1.0)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle cx="540" cy="880" r="145" fill="rgba(249,115,22,0.25)" stroke="{HEX_ORANGE}" stroke-width="10"/>')
    s.add(f'<path id="{s.id("sl")}" d="M880 540 Q520 680 200 1260" fill="none" stroke="{HEX_GREEN}" stroke-width="12" stroke-dasharray="920" stroke-dashoffset="920"/>')
    s.text("def", 540, 1300, "SLINGSHOT DEFLECTION", 46, GREEN, 900)
    s.draw("sl", 920, at=0.2, dur=1.4)
    s.enter("def", {"y": 20}, at=1.1, dur=0.4)
    s.loop("sl", {"opacity": 0.45}, 0.6, at=1.7)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle cx="540" cy="880" r="180" fill="rgba(249,115,22,0.28)" stroke="{HEX_ORANGE}" stroke-width="10"/>')
    s.text("yr", 540, 560, "1994 IMPACT", 56, YEL, 900)
    for k, (x, y) in enumerate(((460, 840), (540, 880), (620, 920))):
        s.add(f'<circle id="{s.id(f"im{k}")}" cx="{x}" cy="{y}" r="24" fill="{HEX_RED}" opacity="0"/>')
        s.from_to(f"im{k}", {"scale": 0.2, "opacity": 1, "svgOrigin": f"{x} {y}"}, {"scale": 2.0, "opacity": 0.2, "svgOrigin": f"{x} {y}"},
                  at=0.4 + k * 0.4, dur=0.7)
    s.loop("im1", {"opacity": 0.8}, 0.5, at=1.8)
    return s.build()
