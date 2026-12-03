"""Bespoke animations for clip-hist-13: Why Pocket Watches Had Chains"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_GREEN = "#fbbf24", "#38bdf8", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("jn")}" x="310" y="640" width="460" height="520" rx="36" fill="rgba(56,189,248,0.14)" stroke="#fff" stroke-width="8"/>')
    s.add('<rect x="380" y="720" width="220" height="190" rx="20" fill="rgba(251,191,36,0.22)" stroke="#fbbf24" stroke-width="8"/>')
    s.icon("clock", "wt", 490, 620, 120, YEL)
    s.enter("jn", {"scale": 0.6, "svgOrigin": "540 900"}, at=0.05, dur=0.4)
    s.to("wt", {"y": 195}, at=0.25, dur=0.9, ease="power2.out")
    s.loop("wt", {"scale": 1.06, "svgOrigin": "490 620"}, 0.7, at=1.2)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("pk")}" x="360" y="700" width="360" height="320" rx="28" fill="rgba(56,189,248,0.18)" stroke="#fff" stroke-width="8"/>')
    s.icon("search", "mag", 540, 860, 170, YEL)
    s.text("qm", 540, 1180, "WHY THIS POCKET?", 46, YEL, 900)
    s.enter("pk", {"scale": 0.5, "svgOrigin": "540 860"}, at=0.05, dur=0.4)
    s.enter("qm", {"y": 20}, at=0.3, dur=0.35)
    s.loop("mag", {"x": 25, "y": -15}, 0.7, at=0.3)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("btn")}" cx="540" cy="560" r="24" fill="#fff"/>')
    s.add(f'<g id="{s.id("sw")}">'
          f'<line x1="540" y1="560" x2="540" y2="920" stroke="{HEX_YEL}" stroke-width="10" stroke-dasharray="16 10"/>'
          '<circle cx="540" cy="990" r="78" fill="rgba(251,191,36,0.2)" stroke="#fbbf24" stroke-width="8"/>'
          '</g>')
    s.enter("btn", {"scale": 0.2, "svgOrigin": "540 560"}, at=0.05, dur=0.3)
    s.enter("sw", {"opacity": 0}, at=0.1, dur=0.3)
    s.loop("sw", {"rotation": 18, "svgOrigin": "540 560"}, 0.85, at=0.2)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("cs")}" cx="540" cy="880" r="220" fill="rgba(255,255,255,0.06)" stroke="#fbbf24" stroke-width="10"/>')
    s.icon("gear", "g1", 470, 850, 140, YEL)
    s.icon("gear", "g2", 610, 930, 110, BLUE)
    s.enter("cs", {"scale": 0.5, "svgOrigin": "540 880"}, at=0.05, dur=0.4)
    s.to("g1", {"rotation": 360, "svgOrigin": "470 850"}, at=0.1, dur=d - 0.2, ease="none")
    s.to("g2", {"rotation": -360, "svgOrigin": "610 930"}, at=0.1, dur=d - 0.2, ease="none")
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<circle cx="540" cy="560" r="20" fill="#fff"/>')
    s.add(f'<line id="{s.id("ch")}" x1="540" y1="560" x2="540" y2="860" stroke="{HEX_YEL}" stroke-width="10" stroke-dasharray="14 10"/>')
    s.icon("clock", "wt", 540, 860, 140, YEL)
    s.text("sf", 540, 1240, "SAVED BY CHAIN", 48, GREEN, 900)
    s.to("wt", {"y": 140}, at=0.2, dur=0.4, ease="power2.in")
    s.to("wt", {"y": 60}, at=0.6, dur=0.35, ease="back.out(3)")
    s.loop("wt", {"rotation": 6, "svgOrigin": "540 860"}, 0.6, at=1.0)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("pk")}" x="330" y="680" width="420" height="380" rx="28" fill="rgba(56,189,248,0.18)" stroke="#fff" stroke-width="8"/>')
    s.text("yr", 540, 580, "LEVI'S 1873", 56, BLUE, 900)
    s.icon("clock", "wt", 540, 870, 150, YEL)
    s.enter("pk", {"scale": 0.5, "svgOrigin": "540 870"}, at=0.05, dur=0.4)
    s.enter("yr", {"y": -20}, at=0.2, dur=0.35)
    s.loop("wt", {"scale": 1.08, "svgOrigin": "540 870"}, 0.7, at=0.3)
    return s.build()
