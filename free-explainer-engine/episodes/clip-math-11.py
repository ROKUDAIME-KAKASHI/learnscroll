"""Bespoke animations for clip-math-11: Why Honeycombs Use Hexagons, Not Squares"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_RED, HEX_GREEN, HEX_BLUE = "#fbbf24", "#ef4444", "#34d399", "#38bdf8"


def _hex_pts(cx: float, cy: float, r: float) -> str:
    return " ".join(f"{cx + r * math.cos(math.radians(60 * i - 30)):.1f},{cy + r * math.sin(math.radians(60 * i - 30)):.1f}" for i in range(6))


def scene_1(p, d, a, sc):
    """0-4s HOOK: Glowing golden hexagon forms while wax-saved counter climbs to 18%."""
    s = Scene(p, d, a)
    pts = _hex_pts(540, 820, 210)
    s.add(f'<polygon id="{s.id("hx")}" points="{pts}" fill="rgba(251,191,36,0.18)" stroke="{HEX_YEL}" stroke-width="14" '
          'stroke-linejoin="round" stroke-dasharray="1260" stroke-dashoffset="1260"/>')
    s.counter("pct", 540, 1220, 18, at=0.4, dur=d * 0.6, suffix="% LESS WAX", size=64, color=GREEN)

    s.draw("hx", 1260, at=0.15, dur=d * 0.55)
    s.loop("hx", {"scale": 1.05, "svgOrigin": "540 820"}, 0.7, at=d * 0.7)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE: Seven circles pack together leaving red gaps between them."""
    s = Scene(p, d, a)
    cx, cy, r = 540, 860, 115
    centers = [(cx, cy)] + [(cx + 2 * r * math.cos(math.radians(60 * k)), cy + 2 * r * math.sin(math.radians(60 * k))) for k in range(6)]
    for k, (x, y) in enumerate(centers):
        s.add(f'<circle id="{s.id(f"c{k}")}" cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="6"/>')
        s.enter(f"c{k}", {"scale": 0.2, "svgOrigin": f"{x:.1f} {y:.1f}"}, at=0.15 + k * 0.14, dur=0.4, ease="back.out(2)")
    # Red gap markers in the interstices
    for k in range(6):
        ang = math.radians(60 * k + 30)
        gx, gy = cx + 1.15 * r * math.cos(ang), cy + 1.15 * r * math.sin(ang)
        s.add(f'<circle id="{s.id(f"g{k}")}" cx="{gx:.1f}" cy="{gy:.1f}" r="18" fill="{HEX_RED}"/>')
        s.enter(f"g{k}", {"scale": 0.1, "svgOrigin": f"{gx:.1f} {gy:.1f}"}, at=1.2 + k * 0.1, dur=0.3)
    s.text("gap", 540, 1290, "WASTED GAPS", 52, RED, 900)
    s.enter("gap", {"y": 20}, at=1.5, dur=0.4)
    s.loop("g0", {"scale": 1.4, "svgOrigin": f"{cx + 1.15 * r * math.cos(math.radians(30)):.1f} {cy + 1.15 * r * math.sin(math.radians(30)):.1f}"}, 0.6, at=2.0)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY: Triangle, square, and hexagon shown side by side."""
    s = Scene(p, d, a)
    # Triangle
    s.add(f'<polygon id="{s.id("tri")}" points="220,760 120,940 320,940" fill="rgba(56,189,248,0.2)" stroke="{HEX_BLUE}" stroke-width="8"/>')
    # Square
    s.add(f'<rect id="{s.id("sq")}" x="450" y="760" width="180" height="180" fill="rgba(56,189,248,0.2)" stroke="{HEX_BLUE}" stroke-width="8"/>')
    # Hexagon
    s.add(f'<polygon id="{s.id("hx")}" points="{_hex_pts(860, 850, 105)}" fill="rgba(251,191,36,0.28)" stroke="{HEX_YEL}" stroke-width="10"/>')
    s.text("qm", 540, 1180, "WHY HEXAGONS?", 56, YEL, 900)

    s.enter("tri", {"scale": 0.3, "svgOrigin": "220 860"}, at=0.15, dur=0.4, ease="back.out(2)")
    s.enter("sq", {"scale": 0.3, "svgOrigin": "540 850"}, at=0.45, dur=0.4, ease="back.out(2)")
    s.enter("hx", {"scale": 0.3, "svgOrigin": "860 850"}, at=0.75, dur=0.4, ease="back.out(2)")
    s.enter("qm", {"y": 30}, at=1.1, dur=0.4)
    s.loop("hx", {"scale": 1.12, "svgOrigin": "860 850"}, 0.7, at=1.4)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE: Three perimeter bars for equal area showing hexagon is shortest."""
    s = Scene(p, d, a)
    bars = [
        ("b1", "TRIANGLE", 620, 620, HEX_RED),
        ("b2", "SQUARE", 840, 540, HEX_BLUE),
        ("b3", "HEXAGON", 1060, 500, HEX_GREEN),
    ]
    for idx, (k, lbl, y, w, col) in enumerate(bars):
        s.text(k + "t", 200, y - 30, lbl, 38, WHITE, 800)
        s.add(f'<rect id="{s.id(k)}" x="200" y="{y}" width="{w}" height="64" rx="14" fill="{col}"/>')
        s.enter(k + "t", {"opacity": 0}, at=0.2 + idx * 0.4, dur=0.3)
        s.enter(k, {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.35 + idx * 0.45, dur=0.9, ease="power2.out")
    s.text("win", 540, 1260, "SHORTEST WALL", 52, GREEN, 900)
    s.enter("win", {"scale": 0.4, "svgOrigin": "540 1260"}, at=2.1, dur=0.4, ease="back.out(2)")
    s.loop("b3", {"opacity": 0.65}, 0.6, at=2.4)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s REVEAL: Hexagon grid snaps together with 18% less perimeter highlighted."""
    s = Scene(p, d, a)
    r = 95
    dx, dy = r * 1.732, r * 1.5
    centers = [(540, 820), (540 - dx, 820), (540 + dx, 820),
               (540 - dx / 2, 820 - dy), (540 + dx / 2, 820 - dy),
               (540 - dx / 2, 820 + dy), (540 + dx / 2, 820 + dy)]
    for k, (hx, hy) in enumerate(centers):
        s.add(f'<polygon id="{s.id(f"h{k}")}" points="{_hex_pts(hx, hy, r)}" fill="rgba(251,191,36,0.22)" stroke="{HEX_YEL}" stroke-width="6"/>')
        s.enter(f"h{k}", {"scale": 0.1, "svgOrigin": f"{hx:.1f} {hy:.1f}"}, at=0.1 + k * 0.16, dur=0.4, ease="back.out(2)")
    s.text("sav", 540, 1250, "18% LESS WAX", 58, GREEN, 900)
    s.enter("sav", {"scale": 0.3, "svgOrigin": "540 1250"}, at=1.3, dur=0.4, ease="back.out(3)")
    s.loop("h0", {"fill": "rgba(52,211,153,0.35)"}, 0.7, at=1.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s APPLICATION: Balance scale tips with 8 kg honey against 1 kg wax."""
    s = Scene(p, d, a)
    s.add('<polygon points="540,1040 490,1180 590,1180" fill="rgba(255,255,255,0.4)"/>')
    s.add(f'<g id="{s.id("beam")}">'
          '<line x1="220" y1="1020" x2="860" y2="1020" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
          f'<rect x="200" y="920" width="160" height="90" rx="16" fill="{HEX_YEL}"/>'
          f'<rect x="740" y="955" width="110" height="55" rx="12" fill="{HEX_BLUE}"/>'
          '</g>')
    s.text("h8", 280, 820, "8 KG HONEY", 44, YEL, 900)
    s.text("w1", 795, 860, "1 KG WAX", 44, BLUE, 900)

    s.enter("h8", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("w1", {"opacity": 0}, at=0.4, dur=0.4)
    s.to("beam", {"rotation": -10, "svgOrigin": "540 1020"}, at=0.4, dur=1.2, ease="power2.out")
    s.loop("beam", {"rotation": -7, "svgOrigin": "540 1020"}, 0.9, at=1.7)
    return s.build()
