"""Bespoke animations for clip-art-12: Why Pointillism Uses Dots Instead of Mixing Paint"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_GREEN, HEX_RED = "#fbbf24", "#38bdf8", "#34d399", "#ef4444"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    for r in range(4):
        for c in range(4):
            x, y = 330 + c * 140, 620 + r * 140
            col = HEX_YEL if (r + c) % 2 == 0 else HEX_BLUE
            k = f"d{r}{c}"
            s.add(f'<circle id="{s.id(k)}" cx="{x}" cy="{y}" r="36" fill="{col}"/>')
            s.enter(k, {"scale": 0.1, "svgOrigin": f"{x} {y}"}, at=0.1 + (r + c) * 0.12, dur=0.35, ease="back.out(2)")
    s.text("gr", 540, 1220, "OPTICAL GREEN", 52, GREEN, 900)
    s.loop("d11", {"scale": 1.2, "svgOrigin": "470 760"}, 0.6, at=1.2)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("yl")}" cx="410" cy="840" r="120" fill="{HEX_YEL}" opacity="0.85"/>')
    s.add(f'<circle id="{s.id("bl")}" cx="670" cy="840" r="120" fill="{HEX_BLUE}" opacity="0.85"/>')
    s.add(f'<circle id="{s.id("md")}" cx="540" cy="840" r="130" fill="#3f6212" opacity="0"/>')
    s.text("mud", 540, 1140, "MUDDY MIX", 52, ORANGE, 900)
    s.to("yl", {"x": 110}, at=0.3, dur=0.9)
    s.to("bl", {"x": -110}, at=0.3, dur=0.9)
    s.to("md", {"opacity": 0.95}, at=1.0, dur=0.5)
    s.loop("md", {"scale": 1.04, "svgOrigin": "540 840"}, 0.8, at=1.6)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("eye", "eye", 540, 660, 160, WHITE)
    for k, (x, col) in enumerate(((420, HEX_YEL), (540, HEX_BLUE), (660, HEX_RED))):
        s.add(f'<circle id="{s.id(f"c{k}")}" cx="{x}" cy="960" r="32" fill="{col}"/>')
        s.loop(f"c{k}", {"scale": 1.2, "svgOrigin": f"{x} 960"}, 0.6, at=0.2 + k * 0.15)
    s.text("qm", 540, 1180, "BRIGHTER LIGHT?", 48, YEL, 900)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("b1")}" x="200" y="700" width="280" height="220" rx="20" fill="#fbbf24"/>')
    s.text("p1", 340, 650, "PURE: 100%", 40, YEL, 900)
    s.add(f'<rect id="{s.id("b2")}" x="600" y="700" width="280" height="220" rx="20" fill="#4d7c0f"/>')
    s.text("p2", 740, 650, "MIXED: 50%", 40, RED, 900)
    s.arrow("a1", 340, 950, 340, 1130, YEL, 14)
    s.arrow("a2", 740, 950, 740, 1050, RED, 8)
    s.enter("b1", {"scale": 0.5, "svgOrigin": "340 810"}, at=0.05, dur=0.4)
    s.enter("b2", {"scale": 0.5, "svgOrigin": "740 810"}, at=0.2, dur=0.4)
    s.loop("a1", {"y": 18}, 0.6, at=0.4)
    s.loop("a2", {"opacity": 0.4}, 0.6, at=0.4)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("dy")}" cx="440" cy="1000" r="46" fill="#fbbf24"/>')
    s.add(f'<circle id="{s.id("db")}" cx="640" cy="1000" r="46" fill="#38bdf8"/>')
    s.arrow("b1", 440, 930, 520, 690, YEL, 10)
    s.arrow("b2", 640, 930, 560, 690, BLUE, 10)
    s.icon("eye", "eye", 540, 600, 150, GREEN)
    s.enter("dy", {"scale": 0.3, "svgOrigin": "440 1000"}, at=0.1, dur=0.35)
    s.enter("db", {"scale": 0.3, "svgOrigin": "640 1000"}, at=0.25, dur=0.35)
    s.loop("eye", {"scale": 1.08, "svgOrigin": "540 600"}, 0.7, at=0.4)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="260" y="580" width="560" height="580" rx="32" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="8"/>')
    for k, (x, col) in enumerate(((390, HEX_RED), (540, HEX_GREEN), (690, HEX_BLUE))):
        s.add(f'<rect id="{s.id(f"px{k}")}" x="{x - 45}" y="700" width="90" height="340" rx="18" fill="{col}"/>')
        s.loop(f"px{k}", {"opacity": 0.5}, 0.55, at=0.2 + k * 0.15)
    s.text("rgb", 540, 1250, "RGB SCREEN PIXELS", 48, WHITE, 900)
    return s.build()
