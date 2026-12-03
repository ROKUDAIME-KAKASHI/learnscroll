"""Bespoke animations for clip-tech-12: How Shazam Recognizes Any Song in Seconds"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_GREEN, HEX_RED = "#fbbf24", "#38bdf8", "#34d399", "#ef4444"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<circle cx="540" cy="820" r="210" fill="rgba(56,189,248,0.14)" stroke="#38bdf8" stroke-width="10"/>')
    s.counter("sec", 540, 845, 3, at=0.1, dur=1.2, suffix=" SEC", size=84, color=YEL)
    s.icon("check", "ok", 540, 1180, 120, GREEN)
    s.enter("ok", {"scale": 0.2, "svgOrigin": "540 1180"}, at=1.3, dur=0.4, ease="back.out(3)")
    s.loop("ok", {"scale": 1.12, "svgOrigin": "540 1180"}, 0.6, at=1.8)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    for k in range(8):
        x = 220 + k * 90
        h = 120 + (k % 3) * 90
        col = HEX_YEL if k in (2, 5) else "rgba(255,255,255,0.3)"
        s.add(f'<rect id="{s.id(f"b{k}")}" x="{x}" y="{960 - h // 2}" width="44" height="{h}" rx="12" fill="{col}"/>')
        s.loop(f"b{k}", {"scaleY": 0.55, "transformOrigin": "50% 50%"}, 0.45, at=0.1 + k * 0.08)
    s.text("ns", 540, 1240, "NOISY ROOM", 48, WHITE, 900)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("search", "sc", 540, 820, 200, BLUE)
    s.text("qm", 540, 1140, "MILLIONS OF SONGS", 44, YEL, 900)
    s.enter("sc", {"scale": 0.4, "svgOrigin": "540 820"}, at=0.05, dur=0.35)
    s.enter("qm", {"y": 20}, at=0.3, dur=0.35)
    s.loop("sc", {"x": 35, "y": -20}, 0.7, at=0.2)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    pts = [(280, 980), (410, 740), (540, 880), (670, 680), (800, 840)]
    for k, (x, y) in enumerate(pts):
        s.add(f'<circle id="{s.id(f"p{k}")}" cx="{x}" cy="{y}" r="24" fill="{HEX_YEL}" {s.glow}/>')
        s.enter(f"p{k}", {"scale": 0.1, "svgOrigin": f"{x} {y}"}, at=0.2 + k * 0.25, dur=0.4, ease="back.out(3)")
    s.text("pk", 540, 1220, "PEAK FREQUENCIES", 46, YEL, 900)
    s.loop("p1", {"scale": 1.3, "svgOrigin": "410 740"}, 0.6, at=1.5)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<path id="{s.id("ln")}" d="M280 980 L410 740 L540 880 L670 680 L800 840" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-dasharray="1000" stroke-dashoffset="1000"/>')
    for x, y in ((280, 980), (410, 740), (540, 880), (670, 680), (800, 840)):
        s.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{HEX_YEL}"/>')
    s.text("co", 540, 1220, "AUDIO CONSTELLATION", 44, BLUE, 900)
    s.draw("ln", 1000, at=0.2, dur=1.2)
    s.enter("co", {"y": 20}, at=0.6, dur=0.4)
    s.loop("ln", {"opacity": 0.5}, 0.6, at=1.5)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("bx")}" x="200" y="760" width="680" height="160" rx="24" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="8"/>')
    s.text("mt", 540, 860, "TRACK MATCHED", 52, GREEN, 900)
    s.icon("check", "ck", 540, 1140, 130, GREEN)
    s.enter("bx", {"scaleX": 0.3, "transformOrigin": "50% 50%"}, at=0.1, dur=0.4)
    s.enter("ck", {"scale": 0.2, "svgOrigin": "540 1140"}, at=0.5, dur=0.4, ease="back.out(3)")
    s.loop("ck", {"scale": 1.1, "svgOrigin": "540 1140"}, 0.6, at=1.0)
    return s.build()
