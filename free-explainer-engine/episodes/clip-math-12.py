"""Bespoke animations for clip-math-12: Why Manhole Covers Are Round"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_RED, HEX_GREEN = "#fbbf24", "#38bdf8", "#ef4444", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<circle cx="540" cy="860" r="220" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="14"/>')
    s.add(f'<g id="{s.id("lid")}">'
          '<circle cx="540" cy="860" r="200" fill="rgba(56,189,248,0.22)" stroke="#38bdf8" stroke-width="10"/>'
          '<line x1="380" y1="860" x2="700" y2="860" stroke="#fff" stroke-width="6"/>'
          '</g>')
    s.counter("kg", 540, 560, 50, at=0.15, dur=1.0, suffix=" KG", size=72, color=YEL)
    s.enter("lid", {"scale": 0.4, "svgOrigin": "540 860"}, at=0.05, dur=0.4)
    s.to("lid", {"rotation": 180, "svgOrigin": "540 860"}, at=0.2, dur=d - 0.4, ease="none")
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    for k, (x, y) in enumerate(((300, 740), (540, 900), (780, 1060))):
        s.add(f'<circle id="{s.id(f"m{k}")}" cx="{x}" cy="{y}" r="85" fill="rgba(251,191,36,0.22)" stroke="{HEX_YEL}" stroke-width="8"/>')
        s.enter(f"m{k}", {"scale": 0.2, "svgOrigin": f"{x} {y}"}, at=0.2 + k * 0.3, dur=0.4, ease="back.out(2)")
    s.loop("m1", {"scale": 1.08, "svgOrigin": "540 900"}, 0.7, at=1.2)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("ci")}" cx="330" cy="840" r="130" fill="rgba(52,211,153,0.2)" stroke="{HEX_GREEN}" stroke-width="10"/>')
    s.add(f'<rect id="{s.id("sq")}" x="620" y="710" width="260" height="260" fill="rgba(239,68,68,0.2)" stroke="{HEX_RED}" stroke-width="10"/>')
    s.text("qm", 540, 1180, "WHY ROUND?", 56, YEL, 900)
    s.enter("qm", {"y": 20}, at=0.1, dur=0.4)
    s.loop("ci", {"scale": 1.06, "svgOrigin": "330 840"}, 0.7, at=0.3)
    s.loop("sq", {"scale": 1.06, "svgOrigin": "750 840"}, 0.7, at=0.6)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="340" y="640" width="400" height="400" fill="rgba(56,189,248,0.14)" stroke="#38bdf8" stroke-width="10"/>')
    s.text("sd", 540, 590, "SIDE: 1.00 M", 44, BLUE, 900)
    s.add(f'<line id="{s.id("dg")}" x1="340" y1="640" x2="740" y2="1040" stroke="{HEX_RED}" stroke-width="12" stroke-dasharray="580" stroke-dashoffset="580"/>')
    s.counter("dval", 540, 1160, 1.41, at=0.5, dur=1.2, prefix="DIAGONAL: ", suffix=" M", size=48, color=RED, decimals=2, start=1.0)
    s.draw("dg", 580, at=0.4, dur=1.0)
    s.loop("dg", {"opacity": 0.45}, 0.6, at=1.6)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<line x1="260" y1="880" x2="820" y2="880" stroke="#fff" stroke-width="10" stroke-dasharray="20 16"/>')
    s.add(f'<rect id="{s.id("sq")}" x="410" y="540" width="260" height="260" fill="rgba(239,68,68,0.28)" stroke="{HEX_RED}" stroke-width="10"/>')
    s.text("drp", 540, 1260, "FALLS THROUGH", 52, RED, 900)
    s.to("sq", {"rotation": 45, "svgOrigin": "540 670"}, at=0.2, dur=0.5)
    s.to("sq", {"y": 420, "opacity": 0.25}, at=0.8, dur=0.9, ease="power2.in")
    s.loop("drp", {"scale": 1.06, "svgOrigin": "540 1260"}, 0.5, at=1.5)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<ellipse cx="540" cy="940" rx="240" ry="60" fill="none" stroke="#fff" stroke-width="10"/>')
    s.add(f'<ellipse id="{s.id("lid")}" cx="540" cy="840" rx="235" ry="58" fill="rgba(52,211,153,0.28)" stroke="{HEX_GREEN}" stroke-width="10"/>')
    s.text("sf", 540, 1180, "CONSTANT WIDTH", 52, GREEN, 900)
    s.enter("lid", {"y": -40}, at=0.05, dur=0.4)
    s.enter("sf", {"y": 20}, at=0.25, dur=0.4)
    s.loop("lid", {"rotation": 18, "svgOrigin": "540 840"}, 0.7, at=0.3)
    return s.build()
