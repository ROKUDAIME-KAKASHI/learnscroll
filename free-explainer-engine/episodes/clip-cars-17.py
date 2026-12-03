"""Bespoke animations for clip-cars-17: Why Car Wheels Spin Backwards on Camera"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_BLUE, HEX_YEL, HEX_GREEN = "#ef4444", "#38bdf8", "#fbbf24", "#34d399"


def _wheel_svg(cx: float, cy: float, r: float, spokes: int = 5) -> str:
    lines = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="14"/>',
             f'<circle cx="{cx}" cy="{cy}" r="36" fill="{HEX_BLUE}"/>']
    for i in range(spokes):
        a = 2 * math.pi * i / spokes - math.pi / 2
        col = HEX_YEL if i == 0 else "#cbd5e1"
        lines.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 12) * math.cos(a):.1f}" y2="{cy + (r - 12) * math.sin(a):.1f}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>')
    return "".join(lines)


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<g id="{s.id("whl")}">{_wheel_svg(540, 880, 210, 5)}</g>')
    s.arrow("fwd", 320, 580, 760, 580, GREEN, 12)
    s.counter("spd", 540, 510, 100, at=0.1, dur=1.2, suffix=" km/h", size=64, color=GREEN)
    s.text("rev", 540, 1180, "APPEARS BACKWARD", 48, RED, 900)
    s.enter("fwd", {"x": -60}, at=0.1, dur=0.4)
    s.to("whl", {"rotation": -180, "svgOrigin": "540 880"}, at=0.15, dur=d - 0.25, ease="none")
    s.enter("rev", {"y": 20}, at=0.8, dur=0.4)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="210" y="540" width="660" height="720" rx="44" fill="rgba(15,23,42,0.85)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<g id="{s.id("whl")}">{_wheel_svg(540, 880, 165, 5)}</g>')
    s.add(f'<path id="{s.id("arc")}" d="M740 880 A200 200 0 0 0 540 680" fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round"/>')
    s.enter("whl", {"scale": 0.4, "svgOrigin": "540 880"}, at=0.05, dur=0.35)
    s.to("whl", {"rotation": -140, "svgOrigin": "540 880"}, at=0.1, dur=d - 0.2, ease="none")
    s.loop("arc", {"opacity": 0.35}, 0.5, at=0.3)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.arrow("cw", 220, 760, 440, 760, GREEN, 12)
    s.text("t1", 330, 690, "TRUE SPIN", 40, GREEN, 800)
    s.arrow("ccw", 860, 760, 640, 760, RED, 12)
    s.text("t2", 750, 690, "SCREEN SPIN", 40, RED, 800)
    s.text("qm", 540, 1080, "?", 140, YEL, 900)
    s.enter("cw", {"x": -40}, at=0.1, dur=0.4)
    s.enter("ccw", {"x": 40}, at=0.3, dur=0.4)
    s.enter("qm", {"scale": 0.3, "svgOrigin": "540 1080"}, at=0.6, dur=0.4, ease="back.out(3)")
    s.loop("qm", {"scale": 1.12, "svgOrigin": "540 1080"}, 0.6, at=1.1)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("camera", "cam", 540, 560, 130, BLUE)
    s.counter("fps", 540, 690, 30, at=0.2, dur=1.0, suffix=" FPS", size=60, color=BLUE)
    s.add(f'<g id="{s.id("whl")}">{_wheel_svg(540, 990, 190, 5)}</g>')
    s.add(f'<rect id="{s.id("fl")}" x="240" y="760" width="600" height="460" rx="30" fill="#fff" opacity="0"/>')
    s.enter("cam", {"scale": 0.4, "svgOrigin": "540 560"}, at=0.1, dur=0.4)
    for k in range(5):
        t = 0.5 + k * 0.9
        s.to("whl", {"rotation": (k + 1) * 65, "svgOrigin": "540 990"}, at=t, dur=0.05)
        s.from_to("fl", {"opacity": 0.35}, {"opacity": 0}, at=t, dur=0.25)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    cx, cy, r = 540, 880, 210
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="8"/>')
    s.add(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="{HEX_YEL}" stroke-width="10" stroke-linecap="round"/>')
    s.add(f'<line id="{s.id("sp")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="{HEX_RED}" stroke-width="12" stroke-linecap="round"/>')
    s.text("lbl", 540, 1210, "LANDS JUST BEHIND", 46, RED, 900)
    s.set("lbl", {"opacity": 0}, 0)
    s.to("sp", {"rotation": 330, "svgOrigin": f"{cx} {cy}"}, at=0.3, dur=d * 0.55, ease="power2.out")
    s.set("lbl", {"opacity": 1}, d * 0.6)
    s.loop("sp", {"opacity": 0.5}, 0.5, at=d * 0.65)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("brain", "br", 540, 620, 150, BLUE)
    cx, cy, r = 540, 980, 180
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="6"/>')
    s.add(f'<circle cx="{cx}" cy="{cy - r}" r="20" fill="{HEX_YEL}"/>')
    s.add(f'<circle cx="{cx - 90}" cy="{cy - r + 24}" r="20" fill="{HEX_RED}"/>')
    s.add(f'<path id="{s.id("link")}" d="M{cx} {cy - r} Q{cx - 45} {cy - r - 35} {cx - 90} {cy - r + 24}" fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-dasharray="140" stroke-dashoffset="140"/>')
    s.text("bk", 540, 1270, "SHORTEST PATH", 48, RED, 900)
    s.enter("br", {"scale": 0.4, "svgOrigin": "540 620"}, at=0.1, dur=0.4)
    s.draw("link", 140, at=0.5, dur=0.9)
    s.enter("bk", {"y": 20}, at=1.1, dur=0.4)
    s.loop("link", {"opacity": 0.4}, 0.5, at=1.5)
    return s.build()
